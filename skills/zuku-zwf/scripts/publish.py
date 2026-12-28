"""Verify a local ZWF2. Bind a particular draft/public action to the game and account."""
import hashlib
from pathlib import Path
import secrets
import struct
import zipfile
import zlib

from account import USER, Failure, Rejected, api, date, encode, identity, match, need, quota
import zwf

CONTENT = r"cnt_[a-f0-9]{32}"
UPLOAD = r"/uploads/[0-9]{4}-[0-9]{2}/[A-Za-z0-9_-]{1,128}\.zwf"
MAX = 100 * 1024**2


def digest(doc):
    return hashlib.sha256(encode(doc)).hexdigest()


def text(value, length):
    return isinstance(value, str) and value == value.strip() and value.isprintable() and 0 < len(value) <= length


def prepare(args):
    source = Path(args.file)
    need(source.suffix.lower() == ".zwf", "ZWF2_REQUIRED")
    need(match(USER, args.account), "CHECK_ACCOUNT")
    need(not source.is_symlink() and source.is_file(), "CHECK_FILE")
    need(source.stat().st_size <= MAX, "USE_WEB_SIZE")
    try:
        blob = zwf.read_local(source, MAX)
        files, entry, sources, meta = zwf.decode(blob)
        warnings = zwf.check_refs(sources, set(files), entry)
    except (ValueError, zipfile.BadZipFile, struct.error, zlib.error, RecursionError,
            OverflowError, NotImplementedError, TypeError, KeyError, IndexError):
        raise Failure("CHECK_FILE") from None
    need(not warnings and "zuku:surface" not in sources[entry].lower(), "CHECK_ASSETS")
    sha = zwf.sha(blob)
    title = meta["title"] if args.title is None else args.title
    platforms = args.platform.split(",")
    tags = args.tag
    need(text(title, 100) and len(title.encode("utf-16le")) <= 200, "CHECK_TITLE")
    need(len(args.description) <= 500 and not any(
        not c.isprintable() and c != "\n" for c in args.description), "CHECK_DESCRIPTION")
    need(len(tags) <= 10 and len(set(tags)) == len(tags)
         and all(text(tag, 30) for tag in tags), "CHECK_TAGS")
    need(match(r"[a-z0-9][a-z0-9_-]{0,31}", args.genre), "CHECK_GENRE")
    need(set(platforms) <= {"pc", "mobile", "tablet"}
         and len(set(platforms)) == len(platforms), "CHECK_PLATFORM")
    need(args.age_rating in ("all", "12", "15"), "CHECK_AGE")
    game = dict(title=title, description=args.description, age_rating=args.age_rating,
                genre=args.genre, tags=tags, platform=sorted(platforms),
                size_bytes=len(blob), sha256=sha, files=len(files), entry=entry)
    project = dict(client="zuku-game-maker", account=args.account, game=game)
    # Stable across temporary workspaces. The server scopes this key to user + app.
    key = digest(project)[:40]
    action = args.action
    need(action in ("draft", "public"), "CHECK_ACTION")
    plan = dict(account=args.account, action=action, game=game, thread=False)
    plan["confirm"] = digest(plan)
    return plan, key, blob


def draft(g, url):
    pkg = dict(format="zwf", entry_point=g["entry"], size_bytes=g["size_bytes"],
               hash=g["sha256"], version="1.0.0", url=url)
    game = dict(game_id="game_" + g["sha256"][:24], game_type="html5",
                genre=g["genre"], distribution_mode="online",
                platform={p: p in g["platform"] for p in ("pc", "mobile", "tablet")},
                mobile_optimized=dict(certified=False, level=None), package=pkg,
                play_count=0, rating_avg=0, rating_count=0, status="draft")
    return dict(category="jump", type="game", title=g["title"], description=g["description"],
                tags=g["tags"], age_rating=g["age_rating"], thumbnail_url="", media_url=url,
                publish_to_thread=False, jump=game)


def upload(token, blob, g):
    boundary = "Zuku" + secrets.token_hex(18)
    body = (("--" + boundary + '\r\nContent-Disposition: form-data; name="file"; '
             'filename="game.zwf"\r\nContent-Type: application/zwf\r\n\r\n').encode() +
            blob + ("\r\n--" + boundary + "--\r\n").encode())
    obj = api(token, "/uploads", payload=body, mime="multipart/form-data; boundary=" + boundary,
              expected=201).get("upload")
    need(isinstance(obj, dict) and obj.get("sha256") == g["sha256"]
         and obj.get("kind") == "zwf" and obj.get("mime") == "application/zwf"
         and type(obj.get("size")) is int and obj["size"] == g["size_bytes"]
         and match(UPLOAD, obj.get("url")), "UPLOAD_UNVERIFIED")
    package = obj.get("package")
    need(isinstance(package, dict) and package.get("format") == "zwf"
         and package.get("scan") == "clean" and package.get("entry_point") == g["entry"]
         and type(package.get("file_count")) is int and package["file_count"] == g["files"],
         "UPLOAD_UNVERIFIED")
    return obj["url"]


def verify(data, key, g, known=None):
    rec = data.get("deployment")
    need(isinstance(rec, dict) and rec.get("idempotency_key") == key and
         match(CONTENT, rec.get("content_id")) and (known is None or rec["content_id"] == known)
         and rec.get("package_sha256") == g["sha256"]
         and type(rec.get("size_bytes")) is int and rec["size_bytes"] == g["size_bytes"]
         and rec.get("source_verified") is True
         and rec.get("status") in ("draft", "published")
         and rec.get("status") == rec.get("content_status")
         and "reserved_at" in rec and "completed_at" in rec, "OUTCOME_UNKNOWN")
    public = rec["status"] == "published"
    need((public and date(rec["reserved_at"]) and date(rec["completed_at"])) or
         (rec["status"] == "draft" and rec["reserved_at"] is None and rec["completed_at"] is None),
         "OUTCOME_UNKNOWN")
    result = dict(status=rec["status"], content_id=rec["content_id"], sha256=g["sha256"],
                  verified=True, published=public)
    if public:
        result.update(url="https://zuku.kr/g/" + rec["content_id"], completed_at=rec["completed_at"])
    return result


def receipt(token, key, game, known=None):
    try:
        info = api(token, "/oauth/games/deployments/" + key)
    except Failure as error:
        if error.args == ("CONTENT_NOT_FOUND",) and not known:
            return None
        raise
    return verify(info, key, game, known)


def run(store, args):
    need(args.cmd in ("lookup", "send"), "CHECK_ARGUMENTS")
    plan, key, blob = prepare(args)
    game = plan["game"]
    if args.cmd == "send":
        need(match(r"[0-9a-f]{64}", args.confirm) and
             secrets.compare_digest(plan["confirm"], args.confirm), "APPROVAL_MISMATCH")
    token, user = identity(store)
    need(user["id"] == plan["account"], "ACCOUNT_MISMATCH")
    name = "receipt-" + key
    prior = store.get(name) or {}
    current = receipt(token, key, game, prior.get("id"))
    if current:
        if current["published"] or args.cmd == "lookup" or plan["action"] == "draft":
            # A later draft-only send is not a request to resolve an outstanding
            # publication. Only a published receipt or an explicit lookup is.
            if current["published"] or args.cmd == "lookup" or prior.get("state") != "publish_requested":
                store.put(name, dict(state=current["status"], id=current["content_id"]))
            return current
    else:
        need(args.cmd != "lookup" and not prior, "OUTCOME_UNKNOWN" if prior else "NOT_SENT")
    if plan["action"] == "public":
        need(quota(token)["remaining"] > 0, "LIMIT_REACHED")
    if not current:
        store.put(name, dict(state="upload_requested"))
        try:
            url = upload(token, blob, game)
            store.put(name, dict(state="draft_requested"))
            info = api(token, "/contents", payload=encode(draft(game, url)), key=key, expected=201)
        except Rejected:
            # Keep ambiguous network outcomes blocked. A definite refusal of
            # upload/create allows a later explicit send, with the same key.
            store.put(name, None)
            raise
        content = info.get("content")
        need(isinstance(content, dict) and match(CONTENT, content.get("id"))
             and isinstance(content.get("jump"), dict) and content["jump"].get("status") == "draft",
             "OUTCOME_UNKNOWN")
        store.put(name, dict(state="verify_draft", id=content["id"]))
        current = receipt(token, key, game, content["id"])
        need(current and not current["published"], "OUTCOME_UNKNOWN")
    cid = current["content_id"]
    if plan["action"] == "public":
        # A mutation can have succeeded even if its HTTP answer was lost.
        # Repeating send requires an explicit request after checking the receipt.
        need(prior.get("state") != "publish_requested", "CHECK_RECEIPT_FIRST")
        store.put(name, dict(state="publish_requested", id=cid))
        obj = api(token, "/contents/" + cid + "/publish",
                  payload=encode({"mode": "yolo"}), key=key)
        need(verify(obj, key, game, cid)["published"], "OUTCOME_UNKNOWN")
        current = receipt(token, key, game, cid)
        need(current and current["published"], "OUTCOME_UNKNOWN")
    store.put(name, dict(state=current["status"], id=cid))
    return current
