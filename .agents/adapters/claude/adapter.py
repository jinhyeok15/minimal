"""Claude Code adapter.

Generates:
  .claude/agents/<name>.md          from .agents/agents/<name>.md, with a "Rules"
                                    section built from metadata.rules (the
                                    SubagentStart hook also injects their text)
  .claude/skills/<name>/...         from .agents/skills/<name>/ (SKILL.md + resources)
  .claude/rules/<name>.md           from .agents/rules/<name>.md, only rules with `paths`

Claude-only frontmatter (tools, model, disable-model-invocation, argument-hint,
...) comes from .agents/adapters/claude/mapping.json, never from the common files.

Not generated (hand-written, never touched by sync):
  CLAUDE.md, .claude/settings.json, .claude/hooks/
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict

from adapters.base import GENERATED_NOTE, Repo, dump_frontmatter, load_mapping, with_preamble

NAME = "claude"
MANIFEST = ".claude/.sync-manifest.json"

_HERE = Path(__file__).resolve().parent


def _note(source: str) -> str:
    return f"<!-- {GENERATED_NOTE.format(source=source)} -->\n"


def _md(meta: Dict, source: str, body: str) -> bytes:
    return (dump_frontmatter(meta) + _note(source) + body.lstrip("\n")).encode("utf-8")


def generate(repo: Repo) -> Dict[str, bytes]:
    mapping = load_mapping(_HERE)
    agent_map = mapping.get("agents", {})
    skill_map = mapping.get("skills", {})
    out: Dict[str, bytes] = {}

    for a in repo.agents:
        meta = {"name": a.name, "description": a.meta.get("description", "")}
        meta.update(agent_map.get(a.name, {}))
        out[f".claude/agents/{a.name}.md"] = _md(meta, a.path, with_preamble(a))

    for s in repo.skills:
        meta = dict(s.meta)
        meta.update(skill_map.get(s.name, {}))
        dst = f".claude/skills/{s.name}"
        out[f"{dst}/SKILL.md"] = _md(meta, s.path, s.body)
        src_dir = s.path.rsplit("/", 1)[0]
        for f in s.files:
            out[f"{dst}/{f}"] = repo.read_bytes(f"{src_dir}/{f}")

    for r in repo.rules:
        paths = r.meta.get("paths")
        if not paths:
            continue  # read through metadata.rules, the hook or CLAUDE.md instead
        out[f".claude/rules/{Path(r.path).name}"] = _md({"paths": paths}, r.path, r.body)

    return out
