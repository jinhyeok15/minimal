"""Gemini CLI adapter.

Gemini CLI reads .agents/skills/ natively (workspace alias of .gemini/skills/),
so skills are not copied. AGENTS.md is loaded through `context.fileName`.

Generates:
  .gemini/settings.json        from the "settings" object in mapping.json
  .gemini/agents/<name>.md     from .agents/agents/<name>.md (local subagents)

Gemini-only agent fields (tools, model, temperature, max_turns, timeout_mins,
...) come from "agents" in mapping.json. Gemini CLI documents no per-skill flag
that blocks model activation and no subagent start hook; see docs/*/10-platforms.md.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

from adapters.base import GENERATED_NOTE, Repo, dump_frontmatter, load_mapping

NAME = "gemini"
MANIFEST = ".gemini/.sync-manifest.json"

_HERE = Path(__file__).resolve().parent


def generate(repo: Repo) -> Dict[str, bytes]:
    mapping = load_mapping(_HERE)
    out: Dict[str, bytes] = {}

    settings = mapping.get("settings", {"context": {"fileName": ["AGENTS.md"]}})
    out[".gemini/settings.json"] = (json.dumps(settings, indent=2, ensure_ascii=False) + "\n").encode("utf-8")

    agent_map = mapping.get("agents", {})
    for a in repo.agents:
        meta = {"name": a.name, "description": a.meta.get("description", "")}
        meta.update(agent_map.get(a.name, {}))
        note = f"<!-- {GENERATED_NOTE.format(source=a.path)} -->\n"
        out[f".gemini/agents/{a.name}.md"] = (dump_frontmatter(meta) + note + a.body.lstrip("\n")).encode("utf-8")

    return out
