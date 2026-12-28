#!/usr/bin/env python3
"""Find, preview and copy ZUKU skills. Standard library, Python 3.10+."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]


def fold(text):
    return unicodedata.normalize("NFC", text).casefold()


def safe_path(path):
    if ".." in path.parts:
        raise ValueError("Choose a path without parent traversal")
    for p in (path, *path.parents):
        if p.is_symlink() or getattr(p, "is_junction", lambda: False)():
            raise ValueError(f"Linked path refused: {p.name}")


def inventory():
    data = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    for name, item in data["skills"].items():
        if not re.fullmatch(r"zuku-[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
            raise ValueError("Invalid skill name")
        if item["topic"] not in data["topics"]:
            raise ValueError(f"Unknown topic for {name}")
    return data


def files_for(name):
    source = ROOT / "skills" / name
    safe_path(source)
    files = {}
    for path in sorted(source.rglob("*")):
        safe_path(path)
        if "__pycache__" in path.parts or path.suffix == ".pyc" or path.is_dir():
            continue
        if not path.is_file() or path.stat().st_nlink != 1:
            raise ValueError(f"Only regular unlinked files allowed in {name}")
        files[path.relative_to(source).as_posix()] = path.read_bytes()
    if "SKILL.md" not in files:
        raise ValueError(f"Missing SKILL.md in {name}")
    return files


def digest(files):
    h = hashlib.sha256()
    for name, content in sorted(files.items()):
        h.update(name.encode("utf-8") + b"\0" + hashlib.sha256(content).digest())
    return h.hexdigest()


def select(data, terms=(), topic=None):
    words = fold(" ".join(terms)).split()
    for name, item in data["skills"].items():
        if topic and item["topic"] != topic:
            continue
        title = data["topics"][item["topic"]]
        full = fold(" ".join([name, item["title"], item["description"], item["prompt"],
                              item["topic"], title["ko"], title["en"]]))
        if all(word in full for word in words):
            yield name


def install(data, names, dest):
    dest = dest.expanduser().absolute()
    safe_path(dest)
    if dest.is_relative_to(ROOT / "skills"):
        raise ValueError("Choose a folder outside the source skills")
    queue = {}
    for name in names:
        if name not in data["skills"]:
            raise ValueError("Unknown skill. See search or sets.")
        target = dest / name
        safe_path(target)
        if target.exists():
            raise ValueError(f"Already exists, no files copied: {name}")
        files = files_for(name)
        if data["skills"][name]["sha256"] != digest(files):
            raise ValueError(f"Changed files in {name}. Check the release.")
        queue[name] = files
    dest.mkdir(mode=0o700, exist_ok=True, parents=True)
    for name, files in queue.items():
        folder = dest / name
        safe_path(folder)
        folder.mkdir(mode=0o700, exist_ok=False)
        # Create the entry point last. Never replace an existing file.
        for rel in sorted(files, key=lambda x: x == "SKILL.md"):
            file = folder / rel
            safe_path(file)
            file.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            with file.open("xb") as out:
                out.write(files[rel])
        print(f"Installed {name}")


def main():
    data = inventory()
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="command", required=True)
    cmd.add_parser("sets", help="List starter sets and topics")
    find = cmd.add_parser("search", help="Match titles, names and examples")
    find.add_argument("words", nargs="*")
    find.add_argument("--topic", choices=list(data["topics"]))
    show = cmd.add_parser("show", help="Read a skill and its sample prompt")
    show.add_argument("name")
    copy = cmd.add_parser("install", help="Copy into a local folder without overwriting")
    copy.add_argument("names", nargs="*")
    copy.add_argument("--set", choices=list(data["sets"]))
    copy.add_argument("--dest", type=Path, required=True)
    args = parser.parse_args()
    if args.command == "sets":
        for key, names in data["sets"].items():
            print(f"{key:10} {' '.join(names)}")
        print("\nTopics")
        for key, topic in data["topics"].items():
            print(f"{key:12} {topic['ko']} · {topic['en']}")
    elif args.command == "search":
        names = list(select(data, args.words, args.topic))
        for name in names:
            row = data["skills"][name]
            print(f"{name}  [{row['topic']}]  {row['title']}")
        if not names:
            sys.exit("No matches. Try fewer words or see sets.")
    elif args.command == "show":
        if args.name not in data["skills"]:
            parser.error("Unknown skill. Try search first.")
        entry = data["skills"][args.name]
        files = files_for(args.name)
        if digest(files) != entry["sha256"]:
            raise ValueError("Changed files, please review before use")
        print(files["SKILL.md"].decode("utf-8").rstrip())
        print("\n$" + args.name + " " + entry["prompt"])
    else:
        names = data["sets"].get(args.set, []) + args.names
        if not names:
            parser.error("Choose a --set or a skill")
        install(data, names, args.dest)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError) as exc:
        sys.exit(str(exc))
