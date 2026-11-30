"""Codex adapter.

Codex reads AGENTS.md and .agents/skills/ natively, so they are not copied.

Generates:
  .codex/agents/<name>.toml                      from .agents/agents/<name>.md
  .agents/skills/<name>/agents/openai.yaml       only for skills listed under
                                                 "skills" in mapping.json

Custom agent fields (name, description, developer_instructions; optional
model, model_reasoning_effort) follow the Codex subagents documentation.
developer_instructions is the agent body with a "Rules" section built from
metadata.rules. sandbox_mode is not generated: a read-only sandbox would also
block the gh and test commands these agents need (see docs/*/10-platforms.md).
`agents/openai.yaml` is the Codex location for per-skill policy
(`policy.allow_implicit_invocation`). The `agents/` folder is reserved for
provider metadata and is never copied to other providers.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

from adapters.base import GENERATED_NOTE, Repo, load_mapping, with_preamble

NAME = "codex"
MANIFEST = ".codex/.sync-manifest.json"

_HERE = Path(__file__).resolve().parent
_AGENT_FIELDS = ("model", "model_reasoning_effort")


def _toml_basic(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)  # JSON string escapes are valid TOML basic-string escapes


def _toml_multiline(s: str) -> str:
    esc = s.replace("\\", "\\\\").replace('"', '\\"')
    return '"""\n' + esc + ('' if esc.endswith("\n") else "\n") + '"""'


def _toml_value(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    return _toml_basic(str(v))


def _yaml_value(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    return json.dumps(v, ensure_ascii=False)


def generate(repo: Repo) -> Dict[str, bytes]:
    mapping = load_mapping(_HERE)
    agent_map = mapping.get("agents", {})
    skill_map = mapping.get("skills", {})
    out: Dict[str, bytes] = {}

    for a in repo.agents:
        lines = [f"# {GENERATED_NOTE.format(source=a.path)}"]
        lines.append(f"name = {_toml_basic(a.name)}")
        lines.append(f"description = {_toml_basic(a.meta.get('description', ''))}")
        for k in _AGENT_FIELDS:
            if k in agent_map.get(a.name, {}):
                lines.append(f"{k} = {_toml_value(agent_map[a.name][k])}")
        lines.append(f"developer_instructions = {_toml_multiline(with_preamble(a).strip())}")
        out[f".codex/agents/{a.name}.toml"] = ("\n".join(lines) + "\n").encode("utf-8")

    skills = {s.name: s for s in repo.skills}
    for name, policy in skill_map.items():
        if name not in skills:
            continue  # unknown names are skipped
        src_dir = skills[name].path.rsplit("/", 1)[0]
        lines = [f"# {GENERATED_NOTE.format(source='.agents/adapters/codex/mapping.json')}", "policy:"]
        lines.extend(f"  {k}: {_yaml_value(v)}" for k, v in policy.items())
        out[f"{src_dir}/agents/openai.yaml"] = ("\n".join(lines) + "\n").encode("utf-8")

    return out
