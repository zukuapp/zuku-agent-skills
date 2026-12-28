"""Static, reachable resource checks for a ZWF2 web game. Never execute game code."""
import re
from collections import deque
from html.parser import HTMLParser
from urllib.parse import unquote


# Consume runs of ordinary characters together so large embedded assets stay cheap.
_QUOTED = r"""(?:'[^'\\]*(?:\\.[^'\\]*)*'|"[^"\\]*(?:\\.[^"\\]*)*")"""
_CSS = re.compile(
    r"/\*.*?\*/|@import\s*(?P<imp>" + _QUOTED + r")"
    r"|\burl\(\s*(?P<url>" + _QUOTED + r"""|[^\s()'"]+)\s*\)|""" + _QUOTED,
    re.I | re.S,
)
_JS = re.compile(r"//[^\r\n]*|/\*.*?\*/|" + _QUOTED + r"|`[^`\\]*(?:\\.[^`\\]*)*`|[\w$]+|\S", re.S)
_LINKS = {"stylesheet", "icon", "preload", "modulepreload", "apple-touch-icon", "manifest"}
_SCRIPT_TYPES = {"", "module", "text/javascript", "application/javascript", "application/ecmascript", "text/ecmascript"}


def _css(text, ref):
    for match in _CSS.finditer(text):
        raw = match["imp"] or match["url"]
        if raw:
            ref(raw[1:-1] if raw[0] in "'\"" else raw)


def _js(text, ref, warn):
    # Token history avoids treating sample code inside strings or comments as imports.
    seen = deque(maxlen=11)
    for match in _JS.finditer(text):
        tok = match[0]
        if tok.startswith(("//", "/*")):
            continue
        seen.append(tok)
        if tok in ("localStorage", "sessionStorage", "indexedDB", "WebSocket", "serviceWorker"):
            warn(f"{tok} 사용을 확인하세요. 저장소와 외부 통신이 제한됩니다.")
        if tok not in (",", ")") and tok[0] not in "'\"`":
            continue
        t = list(seen)
        module = document = False
        if tok[0] in "'\"`" and len(t) >= 2 and t[-2] in ("import", "from"):
            raw, module = tok, True
        elif tok in (",", ")") and len(t) >= 4 and t[-3] == "(" and t[-4] in ("import", "fetch"):
            raw = t[-2]
            module, document = t[-4] == "import", t[-4] == "fetch"
        elif t[:3] == ["new", "URL", "("] and t[4:] == [",", "import", ".", "meta", ".", "url", ")"]:
            raw = t[3]
        else:
            continue
        if raw[0] not in "'\"`" or (raw.startswith("`") and "${" in raw) or "\\" in raw:
            warn("동적 경로나 이스케이프를 쓴 경로를 실행 중 확인하세요.")
        else:
            ref(raw[1:-1], module=module, document=document)


class _Page(HTMLParser):
    def __init__(self, ref, warn):
        super().__init__()
        self.ref, self.warn, self.inline = ref, warn, None

    def handle_starttag(self, tag, attrs):
        a = {key: value or "" for key, value in attrs}
        if tag == "base" and "href" in a:
            raise ValueError("base 태그 대신 패키지 상대 경로를 사용하세요.")
        if tag in {"iframe", "frame", "embed", "object"}:
            self.warn(f"{tag} 요소는 게임 샌드박스에서 차단됩니다.")
        if tag == "object" and "data" in a:
            self.ref(a["data"])
        if tag == "script" and a.get("src", "").strip().lower().startswith(("data:", "blob:", "#")):
            raise ValueError("스크립트는 문서에 직접 쓰거나 패키지 안의 상대 경로로 연결하세요.")
        if tag in {"script", "img", "audio", "video", "source", "track", "input", "iframe", "embed"} and "src" in a:
            self.ref(a["src"])
        if tag == "link" and _LINKS.intersection(a.get("rel", "").lower().split()) and "href" in a:
            self.ref(a["href"])
        if tag in {"use", "image"}:
            for attr in ("href", "xlink:href"):
                if attr in a:
                    self.ref(a[attr])
        if tag == "video" and "poster" in a:
            self.ref(a["poster"])
        if tag in {"img", "source", "link"}:
            for match in re.finditer(r"(?:^|,)\s*(data:\S*[^,\s]|[^,\s]+)", a.get("srcset", a.get("imagesrcset", "")), re.I):
                self.ref(match[1])
        if "style" in a:
            _css(a["style"], self.ref)
        if tag == "style":
            self.inline = "style"
        if tag == "script" and "src" not in a and a.get("type", "").split(";")[0].strip().lower() in _SCRIPT_TYPES:
            self.inline = "script"

    def handle_endtag(self, tag):
        if tag == self.inline:
            self.inline = None

    def handle_data(self, data):
        if self.inline == "script":
            _js(data, self.ref, self.warn)
        elif self.inline == "style":
            _css(data, self.ref)


def check_refs(sources: dict[str, str], names: set[str], entry: str) -> list[str]:
    """Check decoded source files reachable from entry against all package names."""
    warnings = set()
    # A module may run from multiple HTML pages. fetch resolves against the page.
    pending, visited = {(entry, entry): None}, set()
    while pending:
        (path, page), _ = pending.popitem()
        visited.add((path, page))
        if path not in sources:
            raise ValueError(f"{path} 내용을 검사할 수 없습니다.")

        def warn(message):
            warnings.add(f"{path} — {message}")

        def ref(value, module=False, document=False):
            value = value.strip()
            if not module and value.lower().startswith(("#", "data:", "blob:")):
                return
            raw = value.partition("?")[0].partition("#")[0]
            decoded = unquote(raw)
            # A reference may be a signed URL, contain login details or belong
            # to a private host. Only show validated package-local paths.
            if (not decoded or decoded.startswith("/") or not decoded.isprintable()
                    or any(c in decoded for c in ":\\?#")):
                raise ValueError("패키지 안의 상대 경로를 사용하세요.")
            parts = (page if document else path).split("/")[:-1]
            for segment in decoded.split("/"):
                if segment in ("", "."):
                    continue
                if segment == "..":
                    if not parts:
                        raise ValueError("파일 경로가 패키지를 벗어납니다.")
                    parts.pop()
                else:
                    parts.append(segment)
            target = "/".join(parts)
            if target not in names:
                raise ValueError(f"참조한 파일이 없습니다 ({target[:200]})")
            if module and not raw.startswith(("./", "../")):
                warn(f"모듈 경로 {target[:120]} 앞에 ./ 가 필요한지 확인하세요.")
            ext = target.rsplit(".", 1)[-1].lower()
            if ext in {"html", "htm", "css", "js", "cjs", "mjs"}:
                task = (target, target if ext in {"html", "htm"} else page)
                if task not in visited:
                    pending[task] = None

        ext = path.rsplit(".", 1)[-1].lower()
        try:
            if ext in ("html", "htm"):
                parser = _Page(ref, warn)
                try:
                    parser.feed(sources[path])
                    parser.close()
                except AssertionError:
                    # Some supported Python versions signal malformed markup
                    # declarations with an assertion containing document text.
                    raise ValueError("HTML 선언 형식을 확인하세요.") from None
            elif ext == "css":
                _css(sources[path], ref)
            else:
                _js(sources[path], ref, warn)
        except ValueError as exc:
            raise ValueError(f"{path} — {exc}") from exc
    return sorted(warnings)
