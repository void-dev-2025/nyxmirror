from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .core import MirrorError, mirror_repo


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nyxmirror",
        description="Mirror and sync Git repositories with one command.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )

    sub = parser.add_subparsers(dest="command", required=True)

    p_sync = sub.add_parser("sync", help="Clone or update one or more repositories.")
    p_sync.add_argument("repos", nargs="+", help="Git URLs or SSH repo URLs to mirror.")
    p_sync.add_argument(
        "--into",
        default="mirrors",
        help="Destination directory for mirrors (default: ./mirrors).",
    )
    p_sync.add_argument(
        "--no-mirror",
        action="store_true",
        help="Use a normal clone/fetch instead of git --mirror.",
    )

    p_name = sub.add_parser("name", help="Print the normalized repo name for a URL.")
    p_name.add_argument("repo", help="Git URL or SSH repo URL.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "name":
            from .core import repo_name_from_url

            print(repo_name_from_url(args.repo))
            return 0

        if args.command == "sync":
            dest = Path(args.into).expanduser().resolve()
            failures = 0
            for repo in args.repos:
                try:
                    result = mirror_repo(repo, dest, mirror=not args.no_mirror)
                    print(f"[{result.action}] {result.repo} -> {result.path}")
                except MirrorError as exc:
                    print(f"[error] {repo}: {exc}", file=sys.stderr)
                    failures += 1
            return 1 if failures else 0

        parser.error(f"unknown command: {args.command}")
        return 2
    except MirrorError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
