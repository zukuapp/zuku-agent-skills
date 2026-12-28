#!/usr/bin/env python3
"""Check a game locally before selecting it on the ZUKU upload page."""
import argparse
import json
from pathlib import Path
import re
import sys
import zipfile
import zlib
import struct

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from zwf import check_refs, decode, read_local, sha, MAX_PACKAGE, need

UPLOAD = "https://zuku.kr/w/upload"
DRAFT = "https://zuku.kr/g/studio/new"


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, "Check the arguments with --help.\n")


def package(args):
    need(args.file.suffix.lower() == ".zwf", "검사한 .zwf 파일을 사용하세요.")
    blob = read_local(args.file, MAX_PACKAGE)
    files, entry, sources, meta = decode(blob)
    warnings = check_refs(sources, set(files), entry)
    need("zuku:surface" not in sources[entry].lower(), "캔버스 전용 규격은 공식 웹에서 확인하세요.")
    title = (args.title or meta["title"]).strip()
    need(0 < len(title) <= 100 and not re.search(r"[\x00-\x1f\x7f]", title), "게임 제목을 확인하세요.")
    need(len(args.description) <= 500 and len(args.tag) <= 10 and len(set(args.tag)) == len(args.tag)
         and all(t == t.strip() and 0 < len(t) <= 40 and not re.search(r"[\x00-\x1f\x7f]", t)
                 for t in args.tag), "설명과 태그 길이 또는 중복을 확인하세요.")
    names = set(args.platform.split(","))
    need(names and names <= {"pc", "mobile", "tablet"}, "지원 기기를 확인하세요.")
    info = dict(sha256=sha(blob), size_bytes=len(blob), entry=entry, title=title, warnings=warnings,
                file_count=len(files), age_rating=args.age, tags=args.tag, description=args.description,
                platform={k: k in names for k in ("pc", "mobile", "tablet")}, publish_to_thread=False)
    if "browser_requirements" in meta:
        info["browser_requirements"] = meta["browser_requirements"]
    return blob, info


def run(argv):
    p = Parser(description=__doc__, allow_abbrev=False)
    p.add_argument("action", choices=["plan"])
    p.add_argument("file", type=Path)
    p.add_argument("--title")
    p.add_argument("--description", default="")
    p.add_argument("--tag", action="append", default=[])
    p.add_argument("--age", choices=["all", "12", "15"], default="all")
    p.add_argument("--platform", default="pc,mobile")
    _, info = package(p.parse_args(argv))
    return dict(info, status="planned", upload=UPLOAD, draft=DRAFT)


if __name__ == "__main__":
    try:
        print(json.dumps(run(sys.argv[1:]), ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, zipfile.BadZipFile, struct.error, zlib.error,
            OverflowError, RecursionError, NotImplementedError):
        sys.exit("파일과 작품 정보를 확인하세요. zwf.py check로 파일을 검사할 수 있어요.")
