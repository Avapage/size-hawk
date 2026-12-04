"""Largest files in the working tree and largest blobs in git history."""
from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}


@dataclass
class Entry:
    path: str
    size: int

    @property
    def human(self) -> str:
        n = float(self.size)
        for unit in ("B", "KB", "MB", "GB"):
            if n < 1024 or unit == "GB":
                return f"{n:.1f} {unit}"
            n /= 1024
        return f"{n:.1f} GB"


def largest_in_tree(root: str, top: int = 10) -> list[Entry]:
    entries = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            p = os.path.join(dirpath, f)
            try:
                entries.append(Entry(os.path.relpath(p, root), os.path.getsize(p)))
            except OSError:
                pass
    return sorted(entries, key=lambda e: e.size, reverse=True)[:top]


def largest_in_history(root: str, top: int = 10) -> list[Entry]:
    try:
        objs = subprocess.run(["git", "-C", root, "rev-list", "--objects", "--all"],
                              capture_output=True, text=True, timeout=60)
        if objs.returncode != 0:
            return []
        lines = [ln for ln in objs.stdout.splitlines() if " " in ln]
        if not lines:
            return []
        ids = "\n".join(ln.split(" ", 1)[0] for ln in lines)
        names = {ln.split(" ", 1)[0]: ln.split(" ", 1)[1] for ln in lines}
        check = subprocess.run(["git", "-C", root, "cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)"],
                               input=ids, capture_output=True, text=True, timeout=60)
        entries = []
        for ln in check.stdout.splitlines():
            parts = ln.split()
            if len(parts) == 3 and parts[1] == "blob":
                entries.append(Entry(names.get(parts[0], parts[0]), int(parts[2])))
        return sorted(entries, key=lambda e: e.size, reverse=True)[:top]
    except (OSError, subprocess.TimeoutExpired):
        return []
