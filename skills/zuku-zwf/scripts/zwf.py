#!/usr/bin/env python3
"""Offline ZWF2 builder and preflight for ordinary HTML5 games. Python 3.9+."""
import argparse
import hashlib
import io
import json
import math
import os
from pathlib import Path
import re
import stat
import struct
import sys
import unicodedata
import zipfile
import zlib

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from refs import check_refs

MIB = 1024 ** 2
MAX_FILE, MAX_TOTAL, MAX_PACKAGE = 128 * MIB, 512 * MIB, 500 * MIB
MAX_COUNT, MAX_MANIFEST = 8000, 2 * MIB
HEADER = struct.Struct("<4sHHII")
PROFILE = "html5-sandbox/2"
PERMISSIONS = {"network": "package-only", "storage": "none"}
CAPABILITIES = set("""
javascript.es3 javascript.es5 javascript.es6 javascript.module network.promise network.fetch
network.xhr network.xhrUpload network.url network.webSocket graphics.canvas graphics.webgl1
graphics.webgl2 graphics.webgpu runtime.wasm runtime.modules runtime.serviceWorker
runtime.webComponents css.grid css.flex css.variables storage.indexedDB storage.localStorage
files.file files.blob files.fileReader files.arrayBuffer files.formData security.secureTransport
security.subtleCrypto media.video media.audio media.flash
""".split())
SOURCES = set("html htm js mjs cjs css".split())
EXTS = SOURCES | set(("json xml txt map md png jpg jpeg gif webp svg ico bmp avif mp3 ogg "
                      "oga wav m4a aac flac opus weba mp4 webm woff woff2 ttf otf eot wasm "
                      "data bin pck unityweb gz br gltf glb obj mtl fnt atlas plist csv tsv "
                      "glsl vert frag").split())
MAGIC = (b"MZ", b"\x7fELF", b"\xfe\xed\xfa\xce", b"\xfe\xed\xfa\xcf", b"\xce\xfa\xed\xfe",
         b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe", b"\xd0\xcf\x11\xe0", b"dex\n", b"PK\x03\x04")
STORED, DEFLATE = zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def key(path):
    return unicodedata.normalize("NFC", path).casefold()


def valid_path(name, directory=False):
    parts = name.split("/")
    need(len(name.encode("utf-16le")) <= 2048 and not re.search(r"[\x00-\x1f\x7f:%?#\\]", name)
         and all(part and not part.startswith(".") and not part.endswith((" ", "."))
                 and part.lower() not in {"node_modules", "__macosx"} for part in parts),
         f"배포용 폴더에서 숨김 파일·개발 폴더·위험한 경로를 제외하세요 ({name!r})")
    if not directory:
        need("." in parts[-1] and name.rsplit(".", 1)[-1].lower() in EXTS,
             f"HTML5 패키지에서 지원하지 않는 파일입니다 ({name})")


def sizes(count, size, total):
    need(count <= MAX_COUNT and size <= MAX_FILE and total <= MAX_TOTAL,
         "파일 8,000개, 개별 128 MiB, 전체 원본 512 MiB 한도를 확인하세요.")


def read_local(path, cap):
    def snapshot(info):
        need(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
             "링크 대신 독립된 일반 파일을 사용하세요.")
        need(info.st_size <= cap, "크기 한도를 넘었습니다.")
        return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)

    before = snapshot(os.lstat(path))
    flags = os.O_RDONLY
    for flag in ("O_NOFOLLOW", "O_NONBLOCK", "O_BINARY"):
        flags |= getattr(os, flag, 0)
    fd = os.open(path, flags)
    changed = "검사 중 파일이 바뀌었습니다. 변경을 끝낸 뒤 다시 시도하세요."
    try:
        need(snapshot(os.fstat(fd)) == before, changed)
        with os.fdopen(fd, "rb", closefd=False) as stream:
            data = stream.read(before[2] + 1)
        need(len(data) == before[2] and snapshot(os.fstat(fd)) == before
             and snapshot(os.lstat(path)) == before, changed)
        return data
    finally:
        os.close(fd)


def from_folder(root):
    files, total = {}, 0
    def fail(exc):
        raise exc
    for parent, dirs, names in os.walk(root, onerror=fail):
        for component in dirs + names:
            if component == ".DS_Store":
                continue
            path = Path(parent) / component
            need(not path.is_symlink(), f"심볼릭 링크는 제외하세요 ({path})")
            name = path.relative_to(root).as_posix()
            valid_path(name, path.is_dir())
            if path.is_dir():
                continue
            sizes(len(files) + 1, path.stat().st_size, total + path.stat().st_size)
            data = read_local(path, MAX_FILE)
            total += len(data)
            sizes(len(files) + 1, len(data), total)
            files[name] = data
    return files


def finder_metadata(path, is_dir):
    # Discard Finder bookkeeping only on ZIP import. Never filter an existing ZWF.
    parts = path.split("/")
    if not all(parts) or any(p in {".", ".."} for p in parts) or re.search(r"[\\:\x00-\x1f]", path):
        return False
    if not is_dir and parts[-1] == ".DS_Store":
        return True
    return parts[0] == "__MACOSX" and (is_dir or parts[-1].startswith("._"))


def read_zip(buf, *, import_zip=False):
    # Bound the central directory before asking zipfile to allocate per-entry objects.
    pos = buf.rfind(b"PK\x05\x06", max(0, len(buf) - 65557))
    need(pos >= 0 and len(buf) >= pos + 22, "ZIP 끝 레코드가 없습니다.")
    disk, cd_disk, local, count, cd_size, start, comment = struct.unpack_from("<4H2IH", buf, pos + 4)
    need(not disk and not cd_disk and local == count and 0 < count <= MAX_COUNT
         and cd_size <= 4*MIB and start + cd_size == pos and pos + 22 + comment == len(buf),
         "ZIP 크기·항목 수·중앙 디렉터리를 확인하세요. 분할 ZIP과 ZIP64는 지원하지 않습니다.")
    entries, seen, total, spans = [], set(), 0, []
    with zipfile.ZipFile(io.BytesIO(buf)) as z:
        need(len(z.infolist()) == count and z.start_dir == start, "ZIP 항목 수 또는 위치 오류")
        for info in z.infolist():
            path = info.filename
            is_dir = info.is_dir()
            name = path[:-1] if is_dir else path
            skip = import_zip and finder_metadata(name, is_dir)
            if not skip:
                valid_path(name, is_dir)
            need(path == info.orig_filename and key(name) not in seen, f"중복 또는 변형된 경로 ({name})")
            seen.add(key(name))
            size, packed, off = info.file_size, info.compress_size, info.header_offset
            total += size
            sizes(count, size, total)
            need(size < MIB or size <= max(1, packed) * 80, f"압축률 80배 초과 ({name})")
            flags, method = info.flag_bits, info.compress_type
            need(not flags & ~0x080e and not info.volume and method in (STORED, DEFLATE)
                 and (method != STORED or (size == packed and not flags & 6))
                 and stat.S_IFMT(info.external_attr >> 16) in (0, stat.S_IFDIR if is_dir else stat.S_IFREG)
                 and (not is_dir or not size), f"지원하지 않는 ZIP 항목 ({name})")
            need(0 <= off <= start - 30 and buf[off:off+4] == b"PK\x03\x04", "ZIP 로컬 헤더 오류")
            fl, how, crc, cs, us, nl, xl = struct.unpack_from("<HH4xIIIHH", buf, off+6)
            begin = off + 30 + nl + xl
            end = begin + packed
            need((fl, how) == (flags, method) and buf[off+30:off+30+nl] == path.encode("utf-8")
                 and end <= start, f"ZIP 헤더와 파일 경로가 일치하지 않습니다 ({name})")
            expected = (info.CRC, packed, size)
            if flags & 8:
                need(all(v in (0, e) for v, e in zip((crc, cs, us), expected)), "ZIP 지연 필드 오류")
                if buf[end:end+4] == b"PK\x07\x08":
                    end += 4
                need(end + 12 <= start and struct.unpack_from("<III", buf, end) == expected, "ZIP 설명자 오류")
                end += 12
            else:
                need((crc, cs, us) == expected, f"ZIP 크기 또는 CRC 불일치 ({name})")
            spans.append((off, end))
            entries.append((info, begin, skip))
        spans.sort()
        need(all(a[1] <= b[0] for a, b in zip(spans, spans[1:])), "ZIP 항목이 겹칩니다.")
        files = {}
        for info, start_at, skip in entries:
            raw = memoryview(buf)[start_at:start_at + info.compress_size]
            if info.compress_type == DEFLATE:
                decoder = zlib.decompressobj(-15)
                data = decoder.decompress(raw, info.file_size + 1)
                need(decoder.eof and not decoder.unused_data and not decoder.unconsumed_tail,
                     f"DEFLATE 데이터가 올바르지 않습니다 ({info.filename})")
            else:
                data = bytes(raw)
            need(len(data) == info.file_size and zlib.crc32(data) == info.CRC,
                 f"파일 크기 또는 CRC 오류 ({info.filename})")
            if not info.is_dir() and not skip:
                files[info.filename] = data
    return files


def inspect_files(files):
    names, sources = set(), {}
    for name, data in files.items():
        valid_path(name)
        need(key(name) not in names, f"대소문자·유니코드가 충돌합니다 ({name})")
        names.add(key(name))
        need(not data.startswith(MAGIC), f"실행 파일 또는 중첩 압축 파일을 제외하세요 ({name})")
        if name.rsplit(".", 1)[-1].lower() in SOURCES:
            need(len(data) <= 64*MIB, f"소스 한 파일은 64 MiB 이하로 나누세요 ({name})")
            try:
                sources[name] = data.decode("utf-8-sig")
            except UnicodeDecodeError as exc:
                raise ValueError(f"UTF-8로 저장하세요 ({name})") from exc
    for name in files:
        need(not any(key(p.as_posix()) in names for p in Path(name).parents),
             f"파일과 폴더 경로가 충돌합니다 ({name})")
    candidates = [n for n in files if re.fullmatch(r"(?:[^/]+/)?index\.html?", n, re.I)]
    roots = [n for n in candidates if "/" not in n]
    need(len(roots or candidates) == 1, "루트 또는 한 겹의 폴더에 시작 파일 index.html을 하나 두세요.")
    entry = (roots or candidates)[0]
    need(sources[entry].strip(), f"시작 파일이 비어 있습니다 ({entry})")
    return entry, sources


def build_zip(files):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", allowZip64=False) as z:
        for name in sorted(files):
            data = files[name]
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system, info.external_attr = 3, 0o100644 << 16
            method = DEFLATE
            if len(data) >= MIB and len(data) > 78 * len(zlib.compress(data, 6)):
                method = STORED
            z.writestr(info, data, compress_type=method, compresslevel=6)
    return out.getvalue()


def requirements(obj):
    need(isinstance(obj, dict) and set(obj) == {"version", "required", "optional"}
         and type(obj["version"]) is int and obj["version"] == 1
         and all(isinstance(obj[field], list) for field in ("required", "optional")),
         "browser_requirements 형식을 확인하세요.")
    items = obj["required"] + obj["optional"]
    need(all(isinstance(k, str) and k in CAPABILITIES for k in items) and len(set(items)) == len(items),
         "알 수 없거나 중복된 브라우저 기능입니다.")
    return obj


def manifest(files, entry, title, payload, browser=None):
    meta = dict(format="zwf", version=2, profile=PROFILE, entry_point=entry, title=title,
                permissions=PERMISSIONS)
    if browser is not None:
        meta["browser_requirements"] = requirements(browser)
    meta.update(zip_sha256=sha(payload),
                files=[dict(path=n, size=len(b), sha256=sha(b)) for n, b in files.items()])
    return meta


def encode(files, entry, title, browser=None):
    need(title.strip() and len(title.encode("utf-16le")) <= 200, "제목은 UTF-16 기준 1~100자로 입력하세요.")
    ordered = dict(sorted(files.items()))
    payload = build_zip(ordered)
    meta = json.dumps(manifest(ordered, entry, title, payload, browser), ensure_ascii=False,
                      separators=(",", ":")).encode()
    need(len(meta) <= MAX_MANIFEST, "매니페스트가 2 MiB를 넘었습니다.")
    need(16 + len(meta) + len(payload) <= MAX_PACKAGE, "완성된 .zwf는 500 MiB 이하여야 합니다.")
    return HEADER.pack(b"ZWF2", 2, 0, len(meta), len(payload)) + meta + payload


def unique_fields(pairs):
    obj = dict(pairs)
    need(len(obj) == len(pairs), "JSON에 중복 키가 있습니다.")
    return obj


def finite_number(raw):
    number = float(raw)
    need(math.isfinite(number), "JSON 숫자의 허용 범위를 확인하세요.")
    return number


def decode(blob):
    need(blob.startswith(b"ZWF2"), "일반 HTML5용 ZWF2가 아닙니다. 원본을 보존하고 형식을 확인하세요.")
    need(len(blob) >= HEADER.size, "ZWF2 헤더가 잘렸습니다.")
    magic, version, flags, ml, zl = HEADER.unpack_from(blob)
    need(version == 2 and flags == 0 and ml <= MAX_MANIFEST and 16+ml+zl == len(blob),
         "ZWF2 버전·플래그·섹션 길이를 확인하세요.")
    meta = json.loads(blob[16:16+ml].decode("utf-8"), object_pairs_hook=unique_fields,
                      parse_constant=finite_number, parse_float=finite_number)
    payload = blob[16+ml:]
    need(isinstance(meta, dict) and isinstance(meta.get("title"), str)
         and type(meta.get("version")) is int and meta.get("zip_sha256") == sha(payload),
         "ZWF2 매니페스트 또는 ZIP SHA-256 불일치")
    need(meta["title"].strip() and len(meta["title"].encode("utf-16le")) <= 200, "제목 길이를 확인하세요.")
    if "browser_requirements" in meta:
        requirements(meta["browser_requirements"])
    files = read_zip(payload)
    entry, sources = inspect_files(files)
    expected = manifest(files, entry, meta["title"], payload)
    need(all(meta.get(k) == v for k, v in expected.items())
         and all(type(d["size"]) is int for d in meta["files"]),
         "프로필·권한·진입점·파일 순서·크기·SHA-256 중 불일치가 있습니다.")
    return files, entry, sources, meta


def write_new(path, data):
    path.parent.mkdir(exist_ok=True, parents=True)
    with path.open("xb") as stream:
        stream.write(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    pack = sub.add_parser("pack", help="빌드 폴더, 단일 HTML 또는 ZIP → ZWF2")
    pack.add_argument("source", type=Path)
    pack.add_argument("output", type=Path)
    pack.add_argument("--title", required=True)
    pack.add_argument("--requirements-from", type=Path, help="원본 ZWF2의 브라우저 요구사항 보존")
    check = sub.add_parser("check", help="ZWF2 무결성 및 정적 참조 검사")
    check.add_argument("source", type=Path)
    unpack = sub.add_parser("unpack", help="ZWF2 또는 ZIP을 새 작업 폴더에 복사")
    unpack.add_argument("source", type=Path)
    unpack.add_argument("output", type=Path)
    args = parser.parse_args()
    src = args.source
    need(not src.is_symlink(), "원본 링크 대신 실제 파일이나 폴더를 지정하세요.")
    meta, blob = {}, None
    if args.cmd == "check" or (args.cmd == "unpack" and src.suffix.lower() != ".zip"):
        blob = read_local(src, MAX_PACKAGE)
        files, entry, sources, meta = decode(blob)
    else:
        if src.is_dir() and args.cmd == "pack":
            need(src.resolve() not in args.output.resolve().parents, "출력은 입력 폴더 밖에 두세요.")
            files = from_folder(src)
        elif src.suffix.lower() == ".zip":
            files = read_zip(read_local(src, MAX_PACKAGE), import_zip=True)
        elif src.suffix.lower() in {".html", ".htm"} and args.cmd == "pack":
            files = {"index.html": read_local(src, MAX_FILE)}
        else:
            raise ValueError("pack에는 폴더·HTML·ZIP, unpack에는 .zip·.zwf를 지정하세요.")
        entry, sources = inspect_files(files)
    warnings = []
    if args.cmd == "unpack":
        args.output.mkdir(parents=True, exist_ok=False)
        for name, data in files.items():
            write_new(args.output / name, data)
        warnings.append("편집용 사본입니다. 수정 후 pack 및 check로 참조를 검사하세요.")
    else:
        warnings += check_refs(sources, set(files), entry)
        if "zuku:surface" in sources[entry].lower():
            warnings.append("캔버스 전용 선언은 이 도구의 검사 범위 밖입니다. 별도 프로필을 확인하세요.")
        if args.cmd == "pack":
            need(args.output.suffix.lower() == ".zwf", "출력 확장자는 .zwf입니다.")
            browser = None
            if args.requirements_from:
                original = decode(read_local(args.requirements_from, MAX_PACKAGE))[3]
                browser = original.get("browser_requirements")
            blob = encode(files, entry, args.title, browser)
            reread, _, _, meta = decode(blob)
            need(reread == files, "원본과 재검사한 파일이 다릅니다.")
            write_new(args.output, blob)
    report = dict(operation=args.cmd, entry=entry, count=len(files), warnings=warnings)
    if "browser_requirements" in meta:
        report["browser_requirements"] = meta["browser_requirements"]
    if blob is not None:
        report.update(profile=PROFILE, title=meta["title"], bytes=len(blob), sha256=sha(blob))
    if args.cmd != "check":
        report["output"] = str(args.output)
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, zipfile.BadZipFile, zlib.error, struct.error,
            OverflowError, RecursionError, NotImplementedError) as exc:
        sys.exit(f"ZWF 오류 — {exc}")
