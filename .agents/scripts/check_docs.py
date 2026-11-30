#!/usr/bin/env python3
"""Check the documentation (README, .agents/docs/, .agents/examples/).

Follows .agents/rules/docs.md. The common definitions are checked by
.agents/scripts/validate.py.

Checks:
  1. Relative Markdown links and #anchors in README*.md, .agents/docs/ and
     .agents/examples/.
  2. Every doc exists in every language, each starts with a language switch
     line that links to its counterparts, and body links stay inside their
     language.

Exit code 0 when everything passes, 1 otherwise. Standard library only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import List, Set

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".agents/scripts"))

import validate as v  # noqa: E402  (shared link helpers and error list)

# language code -> (label, README path, docs dir). The first entry is the default language.
LANGUAGES = {
    "en": ("English", "README.md", ".agents/docs/en"),
    "ko": ("한국어", "README.ko.md", ".agents/docs/ko"),
}


def doc_files() -> List[Path]:
    out = sorted(ROOT.glob("README*.md"))
    for d in (".agents/docs", ".agents/examples"):
        if (ROOT / d).is_dir():
            out += sorted((ROOT / d).rglob("*.md"))
    return out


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
            v.err(f"{LANGUAGES[lang][2]}/{missing}: missing translation ({lang})")
        if not (ROOT / LANGUAGES[lang][1]).is_file():
            v.err(f"{LANGUAGES[lang][1]}: missing README ({lang})")

    for lang in LANGUAGES:
        for name in ["README"] + sorted(sets[lang]):
            p = lang_file(lang, name)
            if not p.is_file():
                continue
            text = p.read_text(encoding="utf-8")
            first = next((l for l in text.splitlines() if l.strip()), "")
            label = LANGUAGES[lang][0]
            if f"**{label}**" not in first:
                v.err(f"{v.rel(p)}: first line must be the language switch with **{label}**")
            links = {(p.parent / t).resolve() for t in v.LINK.findall(first)}
            for other in LANGUAGES:
                if other != lang and lang_file(other, name).resolve() not in links:
                    v.err(f"{v.rel(p)}: language switch has no link to {v.rel(lang_file(other, name))}")
            body = text.split("\n", 1)[1] if "\n" in text else ""
            for target in v.LINK.findall(v.strip_code(body)):
                if re.match(r"^[a-z]+:", target):
                    continue
                dest = (p.parent / target.partition("#")[0]).resolve()
                for other in LANGUAGES:
                    if other == lang:
                        continue
                    odir = (ROOT / LANGUAGES[other][2]).resolve()
                    oreadme = (ROOT / LANGUAGES[other][1]).resolve()
                    if dest == oreadme or odir in dest.parents:
                        v.err(f"{v.rel(p)}: body links to another language: {target}")


def main() -> int:
    v.check_links_in(doc_files())
    check_languages()
    return v.report()


if __name__ == "__main__":
    sys.exit(main())
