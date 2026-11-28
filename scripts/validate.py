#!/usr/bin/env python3
"""Validate the common agent definitions and the generated files.

Runs in this boilerplate and in every project it is installed into. It does
not look at README or docs/ (this boilerplate checks its own documentation
with scripts/check_docs.py, which is not installed).

Checks:
  1. Common definitions: frontmatter parses (supported subset only); skills
     follow the Agent Skills spec (name, description, size, metadata values are
     strings); agents carry no provider-only fields.
  2. metadata.rules of every agent and skill names existing rule files.
  3. .agents/rules/index.md mentions every rule file, and every rule file in
     its tables exists.
  4. adapters/*/mapping.json only names existing skills and agents.
  5. File references: relative Markdown links and #anchors inside AGENTS.md
     and .agents/, and `@` imports in CLAUDE.md.
  6. Rules injected into each agent by the Claude hook fit in 10,000 chars.
  7. Syntax of generated files: JSON parses, TOML parses (needs Python 3.11+,
     otherwise reported as skipped), Markdown frontmatter parses. This is a
     syntax check only; whether a tool accepts the fields is not checked.
  8. Generated files are up to date (`scripts/sync.py --check`).

Exit code 0 when everything passes, 1 otherwise. Standard library only.
"""
from __future__ import annotations

import io
import json
import re
import runpy
import sys
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path
from typing import Dict, List, Set

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from adapters.base import FrontmatterError, Repo, parse_frontmatter, rules_problems  # noqa: E402

SKILL_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
AGENT_FIELDS = {"name", "description", "metadata"}
SKILL_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
HOOK_LIMIT = 10000

errors: List[str] = []
notes: List[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


# --------------------------------------------------------------------------- 1, 2
def check_definitions(repo: Repo) -> None:
    rule_files = sorted(Path(r.path).name for r in repo.rules)
    for s in repo.skills:
        dirname = s.path.split("/")[-2]
        if not SKILL_NAME.match(s.name) or len(s.name) > 64:
            err(f"{s.path}: name '{s.name}' must be 1-64 chars of a-z, 0-9 and single hyphens")
        if s.name != dirname:
            err(f"{s.path}: name '{s.name}' must match directory '{dirname}'")
        desc = s.meta.get("description", "")
        if not isinstance(desc, str) or not 1 <= len(desc) <= 1024:
            err(f"{s.path}: description must be 1-1024 characters")
        extra = set(s.meta) - SKILL_FIELDS
        if extra:
            err(f"{s.path}: provider-only fields {sorted(extra)}; move them to adapters/<provider>/mapping.json")
        if (s.body.count("\n") + 1) > 500:
            err(f"{s.path}: SKILL.md over 500 lines; move detail to references/")
        if "$ARGUMENTS" in s.body:
            err(f"{s.path}: $ARGUMENTS is Claude-only substitution; describe the arguments in prose")
        for p in rules_problems(s, rule_files):
            err(f"{s.path}: {p}")

    for a in repo.agents:
        stem = Path(a.path).stem
        if a.meta.get("name") != stem:
            err(f"{a.path}: name must equal file name '{stem}'")
        if not a.meta.get("description"):
            err(f"{a.path}: description is required")
        extra = set(a.meta) - AGENT_FIELDS
        if extra:
            err(f"{a.path}: provider-only fields {sorted(extra)}; move them to adapters/<provider>/mapping.json")
        for p in rules_problems(a, rule_files):
            err(f"{a.path}: {p}")


# --------------------------------------------------------------------------- 3
def check_index(repo: Repo) -> None:
    index = ROOT / ".agents/rules/index.md"
    if not index.is_file():
        err(".agents/rules/index.md is missing")
        return
    text = index.read_text(encoding="utf-8")
    rule_files = {Path(r.path).name for r in repo.rules} - {"index.md"}
    mentioned = set(re.findall(r"`([a-z0-9-]+\.md)`", text))
    for f in sorted(rule_files - mentioned):
        err(f".agents/rules/index.md: rule {f} is not listed")
    for line in text.splitlines():
        m = re.match(r"^\|\s*`([a-z0-9-]+\.md)`\s*\|", line)
        if m and m.group(1) not in rule_files:
            err(f".agents/rules/index.md: lists missing rule {m.group(1)}")


# --------------------------------------------------------------------------- 4
def check_mappings(repo: Repo) -> None:
    skills = {s.name for s in repo.skills}
    agents = {a.name for a in repo.agents}
    for p in sorted((ROOT / "adapters").glob("*/mapping.json")):
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            err(f"{rel(p)}: invalid JSON: {e}")
            continue
        for k in data.get("skills", {}):
            if k not in skills:
                err(f"{rel(p)}: unknown skill '{k}'")
        for k in data.get("agents", {}):
            if k not in agents:
                err(f"{rel(p)}: unknown agent '{k}'")


# --------------------------------------------------------------------------- 5
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")


def strip_code_blocks(text: str) -> str:
    return re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)


def strip_code(text: str) -> str:
    return re.sub(r"`[^`\n]*`", "", strip_code_blocks(text))


def slug(heading: str) -> str:
    h = re.sub(r"`", "", heading.strip().lower())
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def anchors(p: Path) -> Set[str]:
    out: Set[str] = set()
    counts: Dict[str, int] = {}
    for line in strip_code_blocks(p.read_text(encoding="utf-8")).splitlines():
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            s = slug(m.group(1))
            n = counts.get(s, 0)
            out.add(s if n == 0 else f"{s}-{n}")
            counts[s] = n + 1
    return out


def check_links_in(files: List[Path]) -> None:
    """Relative Markdown links and #anchors in `files` must exist."""
    for p in files:
        for target in LINK.findall(strip_code(p.read_text(encoding="utf-8"))):
            if re.match(r"^[a-z]+:", target) or target.startswith("<"):
                continue
            path, _, frag = target.partition("#")
            dest = (p.parent / path).resolve() if path else p
            if not dest.exists():
                err(f"{rel(p)}: broken link {target}")
                continue
            if frag and dest.is_file() and dest.suffix == ".md" and frag not in anchors(dest):
                err(f"{rel(p)}: missing anchor #{frag} in {rel(dest)}")


def definition_files() -> List[Path]:
    out = [ROOT / "AGENTS.md"] if (ROOT / "AGENTS.md").is_file() else []
    base = ROOT / ".agents"
    if base.is_dir():
        out += sorted(p for p in base.rglob("*.md") if "__pycache__" not in p.parts)
    return out


def check_references() -> None:
    check_links_in(definition_files())
    claude = ROOT / "CLAUDE.md"
    if claude.is_file():
        for line in claude.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^@(\S+)\s*$", line.strip())
            if m and not (ROOT / m.group(1)).is_file():
                err(f"CLAUDE.md: imports missing file {m.group(1)}")


# --------------------------------------------------------------------------- 6
def check_hook(repo: Repo) -> None:
    hook = ROOT / ".claude/hooks/inject-rules.py"
    if not hook.is_file():
        return
    mod = runpy.run_path(str(hook))
    for a in repo.agents:
        text = mod["build"](ROOT, a.name)
        if len(text) > HOOK_LIMIT:
            err(f"hook: rules for {a.name} are {len(text)} chars (> {HOOK_LIMIT})")
        if mod["SKIPPED_NOTE"] in text:
            notes.append(f"hook: some rules for {a.name} exceed the hook limit; the agent is told to read them by path")


# --------------------------------------------------------------------------- 7
def check_syntax() -> None:
    try:
        import tomllib  # Python 3.11+
    except ImportError:
        tomllib = None
    files: Set[str] = set()
    for m in ROOT.glob(".*/.sync-manifest.json"):
        files.add(rel(m))
        try:
            files.update(json.loads(m.read_text(encoding="utf-8")).get("files", {}))
        except json.JSONDecodeError as e:
            err(f"{rel(m)}: invalid JSON: {e}")
    # Merged user files (adapter MERGED) are checked by sync --check: the
    # adapter's merge() reports a file it cannot read, with how to fix it.
    skipped_toml = 0
    for f in sorted(files):
        p = ROOT / f
        if not p.is_file():
            continue
        if p.suffix == ".json":
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except json.JSONDecodeError as e:
                err(f"{f}: invalid JSON: {e}")
        elif p.suffix == ".toml":
            if tomllib is None:
                skipped_toml += 1
                continue
            try:
                tomllib.loads(p.read_text(encoding="utf-8"))
            except tomllib.TOMLDecodeError as e:
                err(f"{f}: invalid TOML: {e}")
        elif p.suffix == ".md":
            try:
                parse_frontmatter(p.read_text(encoding="utf-8"))
            except FrontmatterError as e:
                err(f"{f}: frontmatter: {e}")
    if skipped_toml:
        notes.append(f"syntax: {skipped_toml} TOML file(s) not parsed; needs Python 3.11+ (tomllib)")


# --------------------------------------------------------------------------- 8
def check_sync() -> None:
    sync = runpy.run_path(str(ROOT / "scripts/sync.py"))
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = sync["main"](["--check", "--quiet"])
    if code != 0:
        err("generated files are out of date or conflict:\n" + buf.getvalue().rstrip())


def report() -> int:
    for n in notes:
        print(f"note: {n}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        print(f"{len(errors)} error(s)")
        return 1
    print("ok")
    return 0


def main() -> int:
    try:
        repo = Repo.load(ROOT)
    except FrontmatterError as e:
        err(str(e))
        return report()
    for check in (check_definitions, check_index, check_mappings, check_hook):
        check(repo)
    check_references()
    check_syntax()
    check_sync()
    return report()


if __name__ == "__main__":
    sys.exit(main())
