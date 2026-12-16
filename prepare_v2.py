#!/usr/bin/env python3
"""Apply a minimal, versioned V2 native patch; keep upstream features intact."""
import argparse
import json
from pathlib import Path
import subprocess
from prepare import replace_file

def apply(root):
    spec = json.loads((Path(__file__).parent / "v2-patch.json").read_text(encoding="utf-8"))
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args])
    if git("rev-parse", "--show-prefix").strip() or git("rev-parse", "HEAD").decode().strip() != spec["upstream"]:
        raise ValueError("Expected a dedicated upstream v1.10.1 checkout")
    original = {}
    for path, sha in spec["blobs"].items():
        if git("rev-parse", "HEAD:" + path).decode().strip() != sha:
            raise ValueError("Unexpected blob: " + path)
        original[path] = git("cat-file", "blob", sha).decode("utf-8")
    updated = original.copy()
    for path, anchor, replacement in spec["replacements"]:
        if updated[path].count(anchor) != 1:
            raise ValueError("Unexpected anchor: " + path)
        updated[path] = updated[path].replace(anchor, replacement, 1)
    for path, suffix in spec["append"].items():
        updated[path] += suffix
    for entry in git("status", "--porcelain=v1", "-z", "--no-renames", "--untracked-files=no").decode().split("\0"):
        if entry and (entry[:3] != " M " or entry[3:] not in updated):
            raise ValueError("Unexpected tracked changes: " + entry)
    pending = []
    for path, content in updated.items():
        target = root / path
        if target.is_symlink():
            raise ValueError("Refusing symlink: " + path)
        current = target.read_bytes().decode("utf-8")
        if current not in (original[path], content):
            raise ValueError("Unexpected working-tree change: " + path)
        if current != content:
            pending.append((target, content))
    for target, content in pending:
        replace_file(target, content)
    return len(pending)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    print("V2 native files changed:", apply(parser.parse_args().source.resolve()))
