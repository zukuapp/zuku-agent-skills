"""ZUKU. Run with python3 -IBS zuku.py <command>."""
import argparse
import json
from pathlib import Path
import sys

# Resolve only the installed skill's siblings, never the game or a ZIP member.
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import account
import publish


class Parser(argparse.ArgumentParser):
    def error(self, message):
        # Never echo a stray command-line argument or untrusted metadata.
        raise account.Failure("CHECK_ARGUMENTS")


def parse(argv):
    parser = Parser(prog="zuku.py", allow_abbrev=False)
    commands = parser.add_subparsers(dest="cmd", required=True)
    for name in ("login", "status", "logout"):
        commands.add_parser(name, allow_abbrev=False)
    finish = commands.add_parser("finish", allow_abbrev=False)
    finish.add_argument("--wait", type=int, default=0, choices=range(0, 61), metavar="0-60")
    for cmd in ("plan", "lookup", "send"):
        p = commands.add_parser(cmd, allow_abbrev=False)
        p.add_argument("file", metavar="game.zwf")
        p.add_argument("--account", required=True, metavar="usr_ID")
        p.add_argument("--action", required=True, choices=["draft", "public"])
        p.add_argument("--age-rating", required=True, choices=["all", "12", "15"])
        p.add_argument("--platform", required=True, metavar="pc,mobile,tablet")
        p.add_argument("--genre", default="arcade")
        p.add_argument("--tag", action="append", default=[])
        p.add_argument("--description", default="")
        p.add_argument("--title")
        if cmd == "send":
            p.add_argument("--confirm", required=True, metavar="PLAN_SHA256")
    return parser.parse_args(argv)


def execute(argv):
    args = parse(argv)
    if args.cmd == "plan":
        return publish.prepare(args)[0]
    account.need(sys.flags.isolated and sys.flags.no_site, "USE_ISOLATED_PYTHON")
    with account.vault() as store:
        if args.cmd == "finish":
            return account.finish(store, args.wait)
        if args.cmd in ("lookup", "send"):
            return publish.run(store, args)
        return {"login": account.login, "status": account.status, "logout": account.logout}[args.cmd](store)


def main(argv):
    try:
        result = execute(argv)
    except account.Failure as exc:
        result = dict(error=exc.args[0])
    except (OSError, ValueError, UnicodeError, KeyError, TypeError, OverflowError):
        result = dict(error="LOCAL_STATE_UNAVAILABLE")
    except KeyboardInterrupt:
        result = dict(error="INTERRUPTED_CHECK_RECEIPT")
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    return 1 if "error" in result else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
