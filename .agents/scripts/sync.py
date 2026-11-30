#!/usr/bin/env python3
"""Generate provider files from the common definitions in .agents/.

Usage:
  python3 .agents/scripts/sync.py                 # sync every adapter
  python3 .agents/scripts/sync.py --provider claude
  python3 .agents/scripts/sync.py --check         # report changes, write nothing, exit 1 if out of date
  python3 .agents/scripts/sync.py --force         # also overwrite generated files that were edited by hand

Exit codes: 0 done (or up to date with --check), 1 conflicts or out of date
(--check), 2 bad input (unknown provider, unreadable definition).

Safety:
  - Each adapter records the files it generated, with their SHA-256, in a
    manifest (e.g. .claude/.sync-manifest.json).
  - A file is written only if it is new, or if it is in the manifest and still
    has the recorded hash (nobody edited it). Anything else is a conflict and is
    left untouched: user-authored files are never overwritten.
  - Files that are in the manifest but no longer generated are removed, again
    only if unchanged.
  - Running twice gives the same result; unchanged files are not rewritten.
  - Some adapters manage only one setting inside a file you own (adapter
    MERGED/merge(), e.g. .gemini/settings.json). Such a file is changed only
    when the merge is safe, is never listed in the manifest, never deleted and
    never rewritten by --force. If it cannot be merged safely, it is left
    untouched and reported as a conflict with how to fix it.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".agents"))

from adapters.base import FrontmatterError, Repo  # noqa: E402


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def discover() -> List[str]:
    return sorted(p.parent.name for p in (ROOT / ".agents/adapters").glob("*/adapter.py"))


def load_adapter(name: str):
    return importlib.import_module(f"adapters.{name}.adapter")


def plan(adapter, repo: Repo, force: bool) -> Tuple[List[Tuple[str, str, bytes]], Dict[str, str], List[str]]:
    """Return (actions, new_manifest, conflicts). action = (kind, path, content)."""
    manifest_path = ROOT / adapter.MANIFEST
    old: Dict[str, str] = {}
    if manifest_path.is_file():
        old = json.loads(manifest_path.read_text(encoding="utf-8")).get("files", {})

    wanted = adapter.generate(repo)
    actions: List[Tuple[str, str, bytes]] = []
    conflicts: List[str] = []
    new: Dict[str, str] = {}

    for rel, content in sorted(wanted.items()):
        target = ROOT / rel
        h = sha(content)
        if target.exists():
            cur = sha(target.read_bytes())
            if cur == h:
                new[rel] = h
            elif (rel in old and old[rel] == cur) or force:
                actions.append(("update", rel, content))
                new[rel] = h
            else:
                why = "edited by hand" if rel in old else "not created by sync"
                conflicts.append(f"{rel} ({why})")
                if rel in old:
                    new[rel] = old[rel]
        else:
            actions.append(("create", rel, content))
            new[rel] = h

    merged = set(getattr(adapter, "MERGED", ()))
    for rel in sorted(merged):
        target = ROOT / rel
        current = target.read_bytes() if target.exists() else None
        result = adapter.merge(rel, current)
        if result.problem:
            conflicts.append(f"{rel} (not merged: {result.problem})")
        elif result.content is not None and result.content != current:
            actions.append(("merge", rel, result.content))

    for rel, h in sorted(old.items()):
        if rel in wanted:
            continue
        if rel in merged:
            continue  # now a merged user file: drop it from the manifest, never delete it
        target = ROOT / rel
        if not target.exists():
            continue
        if sha(target.read_bytes()) == h or force:
            actions.append(("delete", rel, b""))
        else:
            conflicts.append(f"{rel} (stale but edited by hand)")
            new[rel] = h

    manifest_bytes = (json.dumps({"generator": ".agents/scripts/sync.py", "adapter": adapter.NAME, "files": new},
                                 indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    cur_manifest = manifest_path.read_bytes() if manifest_path.is_file() else None
    if cur_manifest != manifest_bytes:
        actions.append(("manifest", adapter.MANIFEST, manifest_bytes))
    return actions, new, conflicts


def apply(actions: List[Tuple[str, str, bytes]]) -> None:
    for kind, rel, content in actions:
        target = ROOT / rel
        if kind == "delete":
            target.unlink()
            parent = target.parent
            while parent != ROOT and parent.is_dir() and not any(parent.iterdir()):
                parent.rmdir()
                parent = parent.parent
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--provider", action="append", help="adapter name (repeatable); default: all")
    ap.add_argument("--check", action="store_true", help="do not write; exit 1 if anything would change")
    ap.add_argument("--force", action="store_true", help="overwrite generated files edited by hand")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args(argv)

    available = discover()
    names = args.provider or available
    unknown = [n for n in names if n not in available]
    if unknown:
        print(f"unknown provider: {', '.join(unknown)} (available: {', '.join(available)})", file=sys.stderr)
        return 2

    try:
        repo = Repo.load(ROOT)
    except FrontmatterError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    # Two adapters must never generate the same path.
    seen: Dict[str, str] = {}
    for name in available:
        adapter = load_adapter(name)
        for rel in list(adapter.generate(repo)) + list(getattr(adapter, "MERGED", ())):
            if rel in seen:
                print(f"adapters {seen[rel]} and {name} both generate {rel}", file=sys.stderr)
                return 2
            seen[rel] = name

    dirty = conflicted = False
    for name in names:
        adapter = load_adapter(name)
        actions, _, conflicts = plan(adapter, repo, args.force)
        changes = [a for a in actions if a[0] != "manifest"]
        if changes or conflicts or [a for a in actions if a[0] == "manifest"]:
            dirty = True
        if conflicts:
            conflicted = True
        if not args.quiet or changes or conflicts:
            print(f"[{name}] {len(changes)} change(s), {len(conflicts)} conflict(s)")
        for kind, rel, _ in changes:
            print(f"  {kind:6} {rel}")
        for c in conflicts:
            print(f"  skip   {c}")
        if not args.check:
            apply(actions)

    if args.check and dirty:
        print("out of date: run `python3 .agents/scripts/sync.py`", file=sys.stderr)
        return 1
    if conflicted:
        print("conflicts: the files marked skip were left untouched; resolve them and run sync again", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
