"""Usage: size-hawk <path> [--top N] [--json]"""
from __future__ import annotations

import argparse
import json
import os

from . import __version__
from .core import largest_in_tree, largest_in_history


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="size-hawk", description=__doc__)
    parser.add_argument("path", nargs="?", default=os.getcwd())
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)
    tree = largest_in_tree(args.path, args.top)
    history = largest_in_history(args.path, args.top)
    if args.json:
        print(json.dumps({
            "tree": [{"path": e.path, "size": e.size} for e in tree],
            "history": [{"path": e.path, "size": e.size} for e in history],
        }, indent=2))
        return 0
    print("Largest files in the working tree:")
    for e in tree:
        print(f"  {e.human:>10}  {e.path}")
    print("Largest blobs in git history (deleted files still count):")
    for e in history:
        print(f"  {e.human:>10}  {e.path}")
    if not history:
        print("  (not a git repository, or no history)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
