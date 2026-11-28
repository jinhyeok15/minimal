#!/usr/bin/env python3
"""Install the boilerplate into an existing project.

Usage:
  python3 scripts/install.py <target-dir> [--dry-run]

Copies the agent definitions and the compatibility layer into <target-dir>:

  AGENTS.md, CLAUDE.md, .agents/, .claude/settings.json, .claude/hooks/,
  adapters/, scripts/

Rules:
  - An existing file in the target is never overwritten. It is reported as
    "skip" so you can merge it by hand.
  - Generated files (listed in the sync manifests) are not copied. After
    copying, the target's own scripts/sync.py generates them, so the target
    gets its own manifests.
  - README, docs/, examples/, LICENSE and CI are not copied: they describe this
    boilerplate, not your project.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Set

ROOT = Path(__file__).resolve().parent.parent
INCLUDE = ["AGENTS.md", "CLAUDE.md", ".agents", ".claude/settings.json", ".claude/hooks", "adapters", "scripts"]
IGNORE_NAMES = {"__pycache__", ".DS_Store"}


def generated_paths() -> Set[str]:
    out: Set[str] = set()
    for m in ROOT.glob(".*/.sync-manifest.json"):
        out.add(m.relative_to(ROOT).as_posix())
        out.update(json.loads(m.read_text(encoding="utf-8")).get("files", {}))
    return out


def sources() -> List[Path]:
    skip = generated_paths()
    files: List[Path] = []
    for item in INCLUDE:
        p = ROOT / item
        candidates = [p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file())
        for f in candidates:
            r = f.relative_to(ROOT)
            if r.as_posix() in skip or any(part in IGNORE_NAMES for part in r.parts):
                continue
            files.append(r)
    return files


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Install the boilerplate into a project without overwriting files.")
    ap.add_argument("target")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    target = Path(args.target).expanduser().resolve()
    if not target.is_dir():
        print(f"target is not a directory: {target}", file=sys.stderr)
        return 2
    if target == ROOT:
        print("target is this boilerplate itself", file=sys.stderr)
        return 2

    copied, skipped = [], []
    for r in sources():
        dst = target / r
        if dst.exists():
            skipped.append(r.as_posix())
            continue
        copied.append(r.as_posix())
        if not args.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / r, dst)

    for c in copied:
        print(f"copy   {c}")
    for s in skipped:
        print(f"skip   {s} (exists; merge by hand)")
    print(f"{len(copied)} copied, {len(skipped)} skipped{' (dry run)' if args.dry_run else ''}")

    if args.dry_run:
        return 0
    sync = target / "scripts" / "sync.py"
    if sync.is_file():
        print("running scripts/sync.py in target")
        return subprocess.call([sys.executable, str(sync)], cwd=str(target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
