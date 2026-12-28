"""Device authorization on the fixed ZUKU host. No API keys, cookies or browser access."""
from contextlib import contextmanager
from datetime import datetime
import http.client
import json
import math
import os
from pathlib import Path
import re
import secrets
import ssl
import stat
import time
from urllib.parse import urlencode

HOST = "zuku.kr"
VERIFY = "https://zuku.kr/oauth/device"
CLIENT = "zuku-game-maker"
SCOPES = ("games:upload", "games:create", "games:publish")
GRANT = "urn:ietf:params:oauth:grant-type:device_code"
USER = r"usr_[1-9][0-9]{0,18}"
PART = re.compile(r"([0-9A-F]{4}-){2}[0-9A-F]{4}")
LIMIT = 131072


class Failure(Exception):
    """Only static, public machine codes may reach the user."""


class Rejected(Failure):
    """A well-formed rejection conclusively returned before a mutation."""


def need(ok, error="INVALID_RESPONSE"):
    if not ok:
        raise Failure(error)


def match(pattern, value):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


def integer(n, low, high):
    return type(n) is int and low <= n <= high


def date(s):
    if not match(r"[0-9T:.\-+]{10,38}Z?", s):
        return False
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).utcoffset() is not None
    except ValueError:
        return False


def record(fields):
    result = dict(fields)
    need(len(fields) == len(result))
    return result


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def finite_number(raw):
    number = float(raw)
    need(math.isfinite(number))
    return number


def decode(raw):
    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=record, parse_float=finite_number,
                           parse_constant=lambda _: need(False))
    except (ValueError, RecursionError):
        raise Failure("INVALID_RESPONSE") from None
    need(type(value) is dict)
    return value


def safe_file(fd, directory=False):
    st = os.fstat(fd)
    need(st.st_uid == os.geteuid() and st.st_mode & 0o077 == 0 and
         (stat.S_ISDIR(st.st_mode) if directory else
          (stat.S_ISREG(st.st_mode) and st.st_nlink == 1)), "UNSAFE_STORAGE")


class Vault:
    """Only use directory-relative operations in a private locked directory."""

    def __init__(self, fd):
        self.fd = fd

    def get(self, name):
        need(match(r"[a-z0-9_-]{1,80}", name), "UNSAFE_STORAGE")
        try:
            fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=self.fd)
        except FileNotFoundError:
            return None
        with os.fdopen(fd, "rb") as f:
            safe_file(fd)
            data = f.read(LIMIT + 1)
        need(0 < len(data) <= LIMIT, "UNSAFE_STORAGE")
        return decode(data)

    def put(self, name, doc):
        need(match(r"[a-z0-9_-]{1,80}", name), "UNSAFE_STORAGE")
        if doc is None:
            try:
                os.unlink(name, dir_fd=self.fd)
            except FileNotFoundError:
                return
        else:
            raw = encode(doc)
            need(0 < len(raw) <= LIMIT, "UNSAFE_STORAGE")
            tmp = ".next-" + secrets.token_hex(16)
            fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                         0o600, dir_fd=self.fd)
            try:
                with os.fdopen(fd, "wb") as f:
                    safe_file(fd)
                    f.write(raw)
                    f.flush()
                    os.fsync(fd)
                os.replace(tmp, name, src_dir_fd=self.fd, dst_dir_fd=self.fd)
            finally:
                try:
                    os.unlink(tmp, dir_fd=self.fd)
                except FileNotFoundError:
                    pass
        os.fsync(self.fd)


@contextmanager
def vault():
    need(os.name == "posix" and hasattr(os, "O_NOFOLLOW"), "USE_WEB")
    import fcntl
    home = Path.home()
    need(home.is_absolute() and home.resolve(strict=True) == home and
         home != Path("/") and not str(home).startswith(("/mnt/data", "/home/oai/share")),
         "UNSAFE_STORAGE")
    home_fd = os.open(home, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        st = os.fstat(home_fd)
        need(st.st_uid == os.geteuid() and st.st_mode & 0o022 == 0, "UNSAFE_STORAGE")
        name = ".zuku-game-maker"
        try:
            os.mkdir(name, mode=0o700, dir_fd=home_fd)
        except FileExistsError:
            pass
        fd = os.open(name, os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY, dir_fd=home_fd)
    finally:
        os.close(home_fd)
    try:
        safe_file(fd, True)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise Failure("BUSY") from None
        yield Vault(fd)
    finally:
        os.close(fd)


def transport(method, path, payload=b"", content_type="", bearer="", key=""):
    """One HTTPS exchange. No redirects, proxies, automatic retries or ambient cookies."""
    need(match(r"/(?:oauth/(?:device/authorization|token|me|revoke|deploy-quota|games/deployments/[a-f0-9]{40})|uploads|contents(?:/cnt_[a-f0-9]{32}/publish)?)",
               path) and method in ("GET", "POST"), "INVALID_ENDPOINT")
    headers = {"Accept": "application/json", "User-Agent": "ZUKU-Game-Maker/1.1"}
    if bearer:
        need(match(r"zuku_oa_[a-f0-9]{64}", bearer), "LOGIN_REQUIRED")
        headers["Authorization"] = "Bearer " + bearer
    if key:
        need(match(r"[a-f0-9]{40}", key))
        headers["Idempotency-Key"] = key
    if content_type:
        headers["Content-Type"] = content_type
    # Construct the context directly to keep environment-specific TLS key logs off.
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.load_default_certs()
    conn = http.client.HTTPSConnection(HOST, timeout=90 if path == "/uploads" else 15,
                                       context=context)
    try:
        conn.request(method, "/api/v1" + path, payload if method == "POST" else None, headers)
        res = conn.getresponse()
        need(not 300 <= res.status <= 399, "REDIRECT_REFUSED")
        need(res.headers.get_content_type() == "application/json",
             "HTTP_" + str(res.status) if res.status >= 400 else "INVALID_RESPONSE")
        raw = res.read(LIMIT + 1)
        need(len(raw) <= LIMIT)
        return res.status, decode(raw)
    except (http.client.HTTPException, OSError):
        raise Failure("NETWORK") from None
    finally:
        conn.close()


def form(path, **values):
    return transport("POST", "/oauth/" + path, urlencode(dict(client_id=CLIENT, **values)).encode(),
                     "application/x-www-form-urlencoded")


def http_error(status, data):
    if status == 401:
        raise Failure("LOGIN_REQUIRED")
    error = data.get("error")
    code = error.get("code") if isinstance(error, dict) else error
    if status == 404 and code == "CONTENT_NOT_FOUND":
        raise Failure("CONTENT_NOT_FOUND")
    if code in ("POLICY_CONSENT_REQUIRED", "ACCOUNT_SUSPENDED", "ADULT_CONTENT_NOT_ALLOWED",
                "OAUTH_SCOPE_DENIED", "ACCOUNT_DELETION_PENDING", "invalid_grant",
                "invalid_scope", "access_denied", "expired_token", "slow_down"):
        raise Failure(code)
    raise Failure("HTTP_" + str(status) if integer(status, 400, 599) else "INVALID_RESPONSE")


def api(token, path, *, payload=None, mime="application/json", key="", expected=200):
    status, obj = transport("GET" if payload is None else "POST", path, payload or b"",
                            "" if payload is None else mime, token, key)
    # Only a structured, unambiguous refusal proves the server did not act.
    # A missing receipt can authorize a new upload, so a contradictory 404
    # must not be interpreted as a verified absence.
    refused = (obj.get("success") is False and obj.get("data") is None
               and isinstance(obj.get("error"), dict)
               and match(r"[A-Z0-9_]{2,72}", obj["error"].get("code")))
    if status == 404 and not refused:
        raise Failure("HTTP_404")
    if status != expected or obj.get("success") is not True or type(obj.get("data")) is not dict:
        try:
            http_error(status, obj)
        except Failure as error:
            if status in (400, 401, 403, 413, 415, 422, 429) and refused:
                raise Rejected(*error.args) from None
            raise
    need(obj.get("error") is None)
    return obj["data"]


def token_pair(res):
    status, info = res
    if status != 200:
        http_error(status, info)
    need(info.get("token_type") == "Bearer" and info.get("scope") == " ".join(SCOPES)
         and match(r"zuku_oa_[a-f0-9]{64}", info.get("access_token"))
         and match(r"zuku_or_[a-f0-9]{64}", info.get("refresh_token"))
         and integer(info.get("expires_in"), 1, 900))
    return dict(access=info["access_token"], refresh=info["refresh_token"],
                expiry=int(time.time()) + info["expires_in"])


def login(store):
    need(not store.get("credentials"), "ALREADY_CONNECTED")
    now = time.time()
    pending = store.get("pending")
    if not pending or now >= pending["end"]:
        status, result = form("device/authorization", scope=" ".join(SCOPES))
        if status != 200:
            http_error(status, result)
        code = result.get("user_code")
        need(match(PART, code) and result.get("verification_uri") == VERIFY and
             result.get("verification_uri_complete") == VERIFY + "?user_code=" + code and
             match(r"zuku_od_[a-f0-9]{64}", result.get("device_code")) and
             integer(result.get("expires_in"), 1, 900) and integer(result.get("interval"), 5, 60))
        wait = result["interval"]
        pending = dict(code=code, device=result["device_code"], wait=wait,
                       next=time.time()+wait, end=now+result["expires_in"])
        store.put("pending", pending)
    need(match(PART, pending["code"]), "UNSAFE_STORAGE")
    return dict(status="approve_in_browser", user_code=pending["code"],
                url=VERIFY + "?user_code=" + pending["code"],
                seconds_left=max(0, int(pending["end"]-time.time())))


def finish(store, wait=0):
    deadline = time.monotonic() + wait
    if store.get("credentials"):
        return status(store)
    p = store.get("pending")
    need(p and match(r"zuku_od_[a-f0-9]{64}", p.get("device")), "LOGIN_REQUIRED")
    while time.time() < p["end"]:
        until = max(0, p["next"] - time.time())
        if until > 0:
            if time.monotonic() + until > deadline:
                return dict(status="waiting", retry_after=int(until)+1)
            time.sleep(until)
            continue
        p["next"] = time.time()+p["wait"]
        store.put("pending", p)
        try:
            response = form("token", grant_type=GRANT, device_code=p["device"])
        except Failure:
            p.update(wait=min(300, p["wait"]*2))
            p["next"] = time.time()+p["wait"]
            store.put("pending", p)
            raise
        code, info = response
        err = info.get("error")
        if code == 200:
            pair = token_pair(response)
            store.put("credentials", pair)
            store.put("pending", None)
            return status(store)
        if code in (400, 429) and err in ("authorization_pending", "slow_down"):
            if err == "slow_down":
                p["wait"] = min(605, p["wait"]+5)
            p["next"] = time.time()+p["wait"]
            store.put("pending", p)
            continue
        if code == 400:
            store.put("pending", None)
        http_error(code, info)
    store.put("pending", None)
    raise Failure("expired_token")


def identity(store):
    pair = store.get("credentials")
    need(pair and match(r"zuku_or_[a-f0-9]{64}", pair.get("refresh")), "LOGIN_REQUIRED")
    need(not pair.get("rotating"), "REFRESH_UNCERTAIN")
    if pair["expiry"] <= time.time()+30:
        # Do not ever replay a refresh if the server response was lost.
        store.put("credentials", dict(pair, rotating=True))
        renewed = token_pair(form("token", grant_type="refresh_token", refresh_token=pair["refresh"]))
        need(renewed["access"] != pair.get("access") and renewed["refresh"] != pair["refresh"],
             "REFRESH_UNCERTAIN")
        pair = renewed
        store.put("credentials", pair)
    token = pair["access"]
    data = api(token, "/oauth/me")
    user = data.get("user")
    need(data.get("client_id") == CLIENT and data.get("scopes") == list(SCOPES)
         and date(data.get("expires_at")) and isinstance(user, dict)
         and match(USER, user.get("id")) and isinstance(user.get("handle"), str)
         and 0 < len(user["handle"]) <= 128 and user["handle"].isprintable())
    return token, dict(id=user["id"], handle=user["handle"])


def quota(token):
    q = api(token, "/oauth/deploy-quota")
    used, pending, left = (q.get(k) for k in ("used", "pending", "remaining"))
    need(q.get("limit") == 3 and q.get("window_seconds") == 21600
         and all(integer(n, 0, 3) for n in (used, pending, left)) and used+pending+left == 3
         and integer(q.get("retry_after"), 0 if left else 1, 0 if left else 21600)
         and ("reset_at" in q and (q["reset_at"] is None if left == 3 else date(q["reset_at"]))))
    return dict(remaining=left, used=used, pending=pending, limit=3, window_seconds=21600,
                retry_after=q["retry_after"], reset_at=q["reset_at"])


def status(store):
    token, user = identity(store)
    return dict(status="connected", account=user, quota=quota(token))


def logout(store):
    pair = store.get("credentials")
    store.put("pending", None)
    if pair:
        try:
            need(match(r"zuku_or_[a-f0-9]{64}", pair.get("refresh")), "UNSAFE_STORAGE")
            code, body = form("revoke", token=pair["refresh"], token_type_hint="refresh_token")
            need(code == 200 and body == {} and not pair.get("rotating"), "REVOKE_UNCERTAIN")
        except Failure:
            raise Failure("REVOKE_UNCERTAIN") from None
        finally:
            store.put("credentials", None)
    return dict(status="signed_out", revocation_requested=bool(pair))
