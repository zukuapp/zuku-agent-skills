#!/usr/bin/env python3
"""Verify the complete inventory offline. Use --refresh only when authoring."""
import ast
import json
import re
import sys
from urllib.parse import unquote

from catalog import ROOT, inventory, files_for, digest, select


def require(test, message):
    if not test:
        raise ValueError(message)


def metadata(name, files):
    body = files["SKILL.md"].decode("utf-8")
    match = re.match(r'^---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n', body)
    title = re.search(r'^# (.+)$', body, re.M)
    require(match and match[1] == name and title, name + " metadata")
    description = match[2]
    if description.startswith('"'):
        description = json.loads(description)
    require(20 < len(description) <= 1024 and not re.search(r"[<>]", description), name + " description")
    return {"title": title[1], "description": description, "sha256": digest(files)}


def pages(data):
    head = ["# 스킬 찾기 · Skill directory", "",
            "주제를 선택하면 각 스킬의 설명과 바로 써 볼 요청을 볼 수 있어요. [시작하기](../README.md)", "",
            "| 주제 | Topic | 개수 |", "| --- | --- | ---: |"]
    for key, topic in data["topics"].items():
        names = list(select(data, topic=key))
        require(names and re.fullmatch("[a-z]+", key), "Empty or invalid topic")
        head.append(f"| [{topic['ko']}](topics/{key}.md) | {topic['en']} | {len(names)} |")
        body = ["# " + topic["ko"], "", "[전체 목록](../index.md) · [설치 안내](../../README.md)", ""]
        for name in names:
            row = data["skills"][name]
            body += [f"## [{row['title']}](../../skills/{name}/SKILL.md)", "", row["description"],
                     "", "```text", "$" + name + " " + row["prompt"], "```", ""]
        yield ROOT / "docs" / "topics" / (key + ".md"), "\n".join(body)
    yield ROOT / "docs" / "index.md", "\n".join(head) + "\n"


def validate(refresh):
    data = inventory()
    skills = data["skills"]
    actual = {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()}
    required = {"zuku-public-api", "zuku-game-integration", "zuku-game-accessibility", "zuku-zwf", "zuku-cli"}
    require(required <= actual == set(skills), "Missing or unlisted skill")
    for key, group in data["sets"].items():
        require(group and len(group) == len(set(group)) and set(group) <= actual, key + " invalid set")
    prompts = set()
    for name, row in skills.items():
        require(row["prompt"] not in prompts and 12 < len(row["prompt"]) < 800 and
                "\n" not in row["prompt"] and "```" not in row["prompt"], name + " example")
        prompts.add(row["prompt"])
        details = metadata(name, files_for(name))
        if refresh:
            row.update(details)
        require({"topic", "prompt"} | set(details) == row.keys() and details.items() <= row.items(),
                name + " changed. Check and run --refresh to accept edits.")
    plan = dict(pages(data))
    plan[ROOT / "catalog.json"] = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    for p, body in plan.items():
        if refresh:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(body, encoding="utf-8", newline="\n")
        require(p.read_bytes() == body.encode(), p.name + " out of sync")
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or "__pycache__" in path.parts:
            continue
        require(not path.is_symlink(), "Unexpected symlink")
        if not path.is_file():
            continue
        raw = path.read_bytes()
        require(not re.search(rb"(?:ghp_|github_pat_|sk_live_)[A-Za-z0-9_]{16,}", raw), "Credential-like data")
        require(not re.search(rb"^-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----$", raw, re.M), "Key material")
        if path.suffix == ".py":
            ast.parse(raw.decode(), filename=str(path))
        if path.suffix == ".md":
            for target in re.findall(r'\]\(([^)\s]+)\)', raw.decode()):
                if target.startswith(("https://", "http://", "#", "mailto:")):
                    continue
                local = (path.parent / unquote(target.split("#")[0])).resolve()
                require(local.is_relative_to(ROOT) and local.is_file(), f"Missing local link {path.name} -> {target}")
    print(f"Verified {len(actual)} skills, {len(prompts)} examples, {len(data['topics'])} topics, "
          f"{len(data['sets'])} starter sets, references, Python syntax, digests and basic credential exclusions.")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--refresh"]), "Use validate.py [--refresh]")
    validate("--refresh" in sys.argv)
