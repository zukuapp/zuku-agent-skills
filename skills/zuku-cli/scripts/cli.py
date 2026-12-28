#!/usr/bin/env python3
"""Run the official ZUKU CLI from a verified user-local cache. Python >=3.10."""
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

VERSION = "0.4.2"
URL = "https://git.zuku.kr/cli/0.4.2/zuku-cli-0.4.2.tgz"
ARCHIVE = ("ccf996ebd7e563e98a871acc9e7ba5b376846c63f0f3c427f90528e4591fc044"
           "3b6090bee8c29c629b8a09725e270f6e9fdcbe2129e8127317b9f46060cb89b9")
TREE = "4f0ddbeca1c990536754bded84d0ea891361075a98af0c0c1b8721b346b02227"
BASE = Path.home() / ".zuku-cli-skill"
COMMANDS = frozenset("""version help aist logout status diagnostics agent init chat test
run studio doctor provider model auth login deploy account completion create validate
package upload dev build start info analyze typegen telemetry upgrade""".split())


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def verify(path):
    require(path.is_dir() and not path.is_symlink(), "Run setup first. A linked cache is not supported.")
    digest = hashlib.sha256()
    count = size = 0
    for entry in sorted(path.rglob("*"), key=lambda p: p.as_posix()):
        require(not entry.is_symlink(), "Linked cache entry")
        if entry.is_dir():
            continue
        stat = entry.stat()
        count += 1
        size += stat.st_size
        require(entry.is_file() and stat.st_nlink == 1 and count <= 4293 and size <= 36353195,
                "Unexpected cache file or size")
        key = entry.relative_to(path).as_posix().encode()
        digest.update(key + b"\0" + hashlib.sha256(entry.read_bytes()).digest())
    require(count == 4293 and digest.hexdigest() == TREE,
            "CLI contents changed. Move the old cache aside and run setup again.")
    return path / "index.mjs"


def install(raw, root):
    require(hashlib.sha512(raw).hexdigest() == ARCHIVE, "Official CLI checksum mismatch")
    with tempfile.TemporaryDirectory(dir=root.parent) as scratch:
        folder = Path(scratch) / "unpacked"
        folder.mkdir(mode=0o700)
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tar:
            for item in tar:
                parts = PurePosixPath(item.name).parts
                require(item.isfile() and len(parts) > 1 and parts[0] == "package"
                        and ".." not in parts and "\\" not in item.name and ":" not in item.name,
                        "Unsafe CLI archive member")
                dest = folder.joinpath(*parts[1:])
                dest.parent.mkdir(parents=True, exist_ok=True)
                with tar.extractfile(item) as source, dest.open("xb") as out:
                    shutil.copyfileobj(source, out)
        verify(folder)
        folder.rename(root)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("Unexpected CLI download redirect")


def check_args(args):
    command = args[0] if args else "help"
    require(command in COMMANDS, "Use an explicit CLI command. Try help.")
    require(not any(a.split("=")[0] in {"--experimental", "--yolo", "--generate"} for a in args),
            "Unsupported switch. For a confirmed publication use publish-confirmed.")
    require(command != "login" or args[1:2] in (["zuku"], ["chatgpt"]), "Use login zuku for a ZUKU account.")
    if command in {"deploy", "upload"}:
        raise ValueError("For a confirmed request use publish-confirmed or draft-confirmed.")
    return args or ["help"]


def route(args):
    # Separate verbs prevent a draft or bare agent command from becoming a live release.
    if args[:1] in (["publish-confirmed"], ["draft-confirmed"]):
        publish = args[0] == "publish-confirmed"
        check_args(["help", *args[1:]])
        require(len(args) >= 2 and (not args[1].startswith("-") or
                (publish and args[1] == "--content" and len(args) >= 3 and
                 re.fullmatch(r"cnt_[a-zA-Z0-9_-]+", args[2]))), "Specify the approved target.")
        return ["deploy", *args[1:], "--yolo"] if publish else ["upload", *args[1:], "--verify"]
    return check_args(args)


def main(args):
    if args == ["--help"]:
        args = ["help"]
    setup = args == ["setup"]
    jump = args[:1] == ["jump-zwf"]
    if jump:
        require(len(args) == 4, "jump-zwf input.zip output.zwf title")
    forwarded = ["version", "--json"] if setup else ([] if jump else route(args))
    env = {k: v for k, v in os.environ.items() if k.upper() not in
           {"NODE_OPTIONS", "NODE_PATH", "NODE_EXTRA_CA_CERTS", "NODE_TLS_REJECT_UNAUTHORIZED"}}
    if forwarded and forwarded[0] in {"upload", "deploy"}:
        require(not any(name in env for name in ("ZUKU_ACCESS_TOKEN", "ZUKUJS_ACCESS_TOKEN",
                "ZUKU_CREDENTIALS_FILE", "ZUKUJS_CREDENTIALS_FILE")),
                "Remove legacy credential overrides and verify the connected account.")
    node = shutil.which("node")
    require(node and os.path.isabs(node), "Install Node.js 22.15+ from nodejs.org.")
    version = subprocess.check_output([node, "--version"], env=env, text=True, timeout=8)
    match = re.fullmatch(r"v(\d+)\.(\d+)\.(\d+)", version.strip())
    require(match and tuple(map(int, match.groups())) >= (22, 15, 0), "Node.js 22.15+ required")
    require(not BASE.is_symlink(), "Refusing a linked CLI cache")
    root = BASE / VERSION
    if setup and not os.path.lexists(root):
        BASE.mkdir(mode=0o700, exist_ok=True)
        with urllib.request.build_opener(NoRedirect).open(urllib.request.Request(URL, headers={"User-Agent": "ZUKU-CLI-Skill/1.3.0"}), timeout=40) as response:
            install(response.read(8 * 1024 * 1024), root)
    entry = verify(root)
    if jump:
        bridge = Path(__file__).resolve().with_name("jump.mjs")
        return subprocess.run([node, str(bridge), str(entry), *args[1:]], env=env, check=False).returncode
    # Do not pass game prompts through a command interpreter.
    return subprocess.run([node, str(entry), *forwarded], env=env, check=False).returncode


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError, tarfile.TarError, subprocess.SubprocessError) as exc:
        reason = str(exc) if isinstance(exc, ValueError) else type(exc).__name__
        print(json.dumps({"success": False, "error": reason}), file=sys.stderr)
        sys.exit(2)
