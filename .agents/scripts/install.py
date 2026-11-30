#!/usr/bin/env python3
"""Install the agent definitions of minimal into an existing project.

Usage:
  python3 .agents/scripts/install.py <target-dir> [--dry-run]

Copies the agent definitions and the compatibility layer into <target-dir>:

  AGENTS.md, CLAUDE.md, .agents/ (with its adapters, sync script, docs and
  examples), .claude/settings.json, .claude/hooks/

Rules:
  - An existing file in the target is never overwritten. It is reported as
    "skip" with what to merge by hand.
  - Generated files (listed in the sync manifests) are not copied. After
    copying, the target's own .agents/scripts/sync.py generates them, so the target
    gets its own manifests. sync.py also adds AGENTS.md to an existing
    .gemini/settings.json when that is safe, keeping everything else.
  - Not copied: README and LICENSE (the target has its own), and what serves
    only minimal: CI (.github/), its check scripts
    (.agents/scripts/validate.py, .agents/scripts/check_docs.py) and this script.
  - Updating is not automatic. Running this script again copies only files
    the target does not have yet; compare changed files by hand.

Exit code: the target sync's exit code (0, or 1 when it reports conflicts),
2 for a bad target.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Set

ROOT = Path(__file__).resolve().parents[2]
INCLUDE = ["AGENTS.md", "CLAUDE.md", ".agents", ".claude/settings.json", ".claude/hooks"]
EXCLUDE = {".agents/scripts/install.py", ".agents/scripts/validate.py", ".agents/scripts/check_docs.py"}
IGNORE_NAMES = {"__pycache__", ".DS_Store"}

# What to merge by hand when one of these files already exists in the target.
MERGE_HINTS = {
    "AGENTS.md": "merge the sections of this AGENTS.md into yours; every skill and agent relies on them",
    "CLAUDE.md": "add the lines `@AGENTS.md` and `@.agents/rules/git.md` to your CLAUDE.md",
    ".claude/settings.json": "merge `hooks.SubagentStart` (rule injection for agents) and the `permissions` entries from this file into yours",
}


def generated_paths() -> Set[str]:
    out: Set[str] = set()
    for m in ROOT.glob(".*/.sync-manifest.json"):
        out.add(m.relative_to(ROOT).as_posix())
        out.update(json.loads(m.read_text(encoding="utf-8")).get("files", {}))
    return out


def sources() -> List[Path]:
    skip = generated_paths() | EXCLUDE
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
    ap = argparse.ArgumentParser(description="Install the agent definitions of minimal into a project without overwriting files.")
    ap.add_argument("target")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    target = Path(args.target).expanduser().resolve()
    if not target.is_dir():
        print(f"target is not a directory: {target}", file=sys.stderr)
        return 2
    if target == ROOT:
        print("target is this repository itself", file=sys.stderr)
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
        hint = MERGE_HINTS.get(s, f"compare it with {ROOT / s} and merge by hand")
        print(f"skip   {s} (exists; {hint})")
    print(f"{len(copied)} copied, {len(skipped)} skipped{' (dry run)' if args.dry_run else ''}")

    if args.dry_run:
        return 0
    sync = target / ".agents" / "scripts" / "sync.py"
    if sync.is_file():
        print("running .agents/scripts/sync.py in target")
        return subprocess.call([sys.executable, str(sync)], cwd=str(target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
