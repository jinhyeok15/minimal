#!/usr/bin/env python3
"""Validate the boilerplate.

Checks:
  1. Common definitions: frontmatter parses; skills follow the Agent Skills
     spec (name, description, size); agents carry no provider-only fields.
  2. .agents/rules/index.md: every rule is listed, every listed file, skill
     and agent exists.
  3. adapters/*/mapping.json only names existing skills and agents.
  4. Markdown links: relative targets and #anchors exist.
  5. Documentation languages: every doc exists in every language, each starts
     with a language switch line, and links stay inside their language.
  6. Rules injected into each agent by the Claude hook fit in 10,000 chars.
  7. Generated files are up to date (`scripts/sync.py --check`).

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

from adapters.base import FrontmatterError, Repo, parse_frontmatter  # noqa: E402

# language code -> (label, README path, docs dir). The first entry is the default language.
LANGUAGES = {
    "en": ("English", "README.md", "docs/en"),
    "ko": ("한국어", "README.ko.md", "docs/ko"),
}

SKILL_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
AGENT_FIELDS = {"name", "description", "metadata"}
SKILL_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
HOOK_LIMIT = 10000
SKIP_DIRS = {".git", "node_modules", "__pycache__"}

errors: List[str] = []
warnings: List[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


# --------------------------------------------------------------------------- 1
def check_definitions(repo: Repo) -> None:
    for d in ("agents", "skills", "rules"):
        base = ROOT / ".agents" / d
        for p in sorted(base.rglob("*.md")) if base.is_dir() else []:
            if "/agents/" in rel(p)[len(".agents/skills/"):] and d == "skills":
                continue
            try:
                parse_frontmatter(p.read_text(encoding="utf-8"))
            except FrontmatterError as e:
                err(f"{rel(p)}: frontmatter: {e}")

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

    for a in repo.agents:
        stem = Path(a.path).stem
        if a.meta.get("name") != stem:
            err(f"{a.path}: name must equal file name '{stem}'")
        if not a.meta.get("description"):
            err(f"{a.path}: description is required")
        extra = set(a.meta) - AGENT_FIELDS
        if extra:
            err(f"{a.path}: provider-only fields {sorted(extra)}; move them to adapters/<provider>/mapping.json")


# --------------------------------------------------------------------------- 2
def table_rows(text: str, heading: str) -> List[List[str]]:
    rows, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.strip() == heading
            continue
        if inside and line.startswith("|") and not re.match(r"^\|\s*-", line):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows[1:]  # drop header


def check_index(repo: Repo) -> None:
    index = ROOT / ".agents/rules/index.md"
    if not index.is_file():
        err(".agents/rules/index.md is missing")
        return
    text = index.read_text(encoding="utf-8")
    rule_files = {Path(r.path).name for r in repo.rules} - {"index.md"}
    listed = {r[0].strip("`") for r in table_rows(text, "## rules")}
    for f in sorted(rule_files - listed):
        err(f"index.md: rule {f} is not listed in the 'rules' table")
    for f in sorted(listed - rule_files):
        err(f"index.md: 'rules' table lists missing file {f}")

    skills = {s.name for s in repo.skills}
    agents = {a.name for a in repo.agents}
    for heading, known, kind in (("## 스킬별 rules", skills, "skill"), ("## 에이전트별 rules", agents, "agent")):
        for row in table_rows(text, heading):
            name = row[0].strip("`")
            if name not in known:
                err(f"index.md '{heading[3:]}': unknown {kind} '{name}'")
            for f in re.findall(r"`([^`]+\.md)`", " ".join(row[1:])):
                if f not in rule_files:
                    err(f"index.md '{heading[3:]}': {name} lists missing rule {f}")


# --------------------------------------------------------------------------- 3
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


# --------------------------------------------------------------------------- 4
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")


def strip_code(text: str) -> str:
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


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


def strip_code_blocks(text: str) -> str:
    return re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)


def markdown_files() -> List[Path]:
    out = []
    for p in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        out.append(p)
    return sorted(out)


def check_links() -> None:
    for p in markdown_files():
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


# --------------------------------------------------------------------------- 5
def doc_set(lang: str) -> Set[str]:
    d = ROOT / LANGUAGES[lang][2]
    return {p.relative_to(d).as_posix() for p in d.rglob("*.md")} if d.is_dir() else set()


def lang_file(lang: str, name: str) -> Path:
    return ROOT / LANGUAGES[lang][1] if name == "README" else ROOT / LANGUAGES[lang][2] / name


def check_languages() -> None:
    sets = {lang: doc_set(lang) for lang in LANGUAGES}
    all_docs = set().union(*sets.values())
    for lang, s in sets.items():
        for missing in sorted(all_docs - s):
            err(f"{LANGUAGES[lang][2]}/{missing}: missing translation ({lang})")
        if not (ROOT / LANGUAGES[lang][1]).is_file():
            err(f"{LANGUAGES[lang][1]}: missing README ({lang})")

    for lang in LANGUAGES:
        for name in ["README"] + sorted(sets[lang]):
            p = lang_file(lang, name)
            if not p.is_file():
                continue
            text = p.read_text(encoding="utf-8")
            first = next((l for l in text.splitlines() if l.strip()), "")
            label = LANGUAGES[lang][0]
            if f"**{label}**" not in first:
                err(f"{rel(p)}: first line must be the language switch with **{label}**")
            for other, (olabel, _, _) in LANGUAGES.items():
                if other == lang:
                    continue
                twin = lang_file(other, name)
                links = dict((t, (p.parent / t).resolve()) for t in LINK.findall(first))
                if twin.resolve() not in links.values():
                    err(f"{rel(p)}: language switch has no link to {rel(twin)}")
            # body links must stay in the same language
            body = text.split("\n", 1)[1] if "\n" in text else ""
            for target in LINK.findall(strip_code(body)):
                if re.match(r"^[a-z]+:", target):
                    continue
                dest = (p.parent / target.partition("#")[0]).resolve()
                for other in LANGUAGES:
                    if other == lang:
                        continue
                    odir = (ROOT / LANGUAGES[other][2]).resolve()
                    oreadme = (ROOT / LANGUAGES[other][1]).resolve()
                    if dest == oreadme or odir in dest.parents:
                        err(f"{rel(p)}: body links to another language: {target}")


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
        if "직접 읽는다:" in text:
            warnings.append(f"hook: some rules for {a.name} exceed the hook limit and are listed by path only")


# --------------------------------------------------------------------------- 7
def check_sync() -> None:
    sync = runpy.run_path(str(ROOT / "scripts/sync.py"))
    buf = io.StringIO()
    with redirect_stdout(buf), redirect_stderr(buf):
        code = sync["main"](["--check", "--quiet"])
    if code != 0:
        err("generated files are out of date or conflict:\n" + buf.getvalue().rstrip())


def main() -> int:
    repo = Repo.load(ROOT)
    for check in (check_definitions, check_index, check_mappings):
        check(repo)
    check_links()
    check_languages()
    check_hook(repo)
    check_sync()
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        print(f"{len(errors)} error(s)")
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
