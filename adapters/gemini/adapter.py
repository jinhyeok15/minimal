"""Gemini CLI adapter.

Gemini CLI reads .agents/skills/ natively (workspace alias of .gemini/skills/),
so skills are not copied.

Generates:
  .gemini/agents/<name>.md     from .agents/agents/<name>.md (local subagents),
                               with a "Rules" section built from metadata.rules

Merges (the file stays yours; only one setting is managed):
  .gemini/settings.json        makes sure `context.fileName` includes AGENTS.md,
                               so Gemini CLI loads it as context

Gemini-only agent fields (tools, model, temperature, max_turns, timeout_mins,
...) come from "agents" in mapping.json. Gemini CLI documents no per-skill flag
that blocks model activation and no subagent start hook; see docs/*/10-platforms.md.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Optional

from adapters.base import GENERATED_NOTE, Merge, Repo, dump_frontmatter, load_mapping, with_preamble

NAME = "gemini"
MANIFEST = ".gemini/.sync-manifest.json"
MERGED = (".gemini/settings.json",)

_HERE = Path(__file__).resolve().parent
_CONTEXT_FILE = "AGENTS.md"
# Gemini CLI's default context file. Kept when this adapter adds the setting,
# so a project that already has GEMINI.md keeps loading it.
_DEFAULT_CONTEXT_FILE = "GEMINI.md"
_FIX = (
    f'add "{_CONTEXT_FILE}" to "context.fileName" in .gemini/settings.json by hand, '
    f'for example "context": {{"fileName": ["{_CONTEXT_FILE}", "{_DEFAULT_CONTEXT_FILE}"]}}'
)


def generate(repo: Repo) -> Dict[str, bytes]:
    mapping = load_mapping(_HERE)
    out: Dict[str, bytes] = {}
    agent_map = mapping.get("agents", {})
    for a in repo.agents:
        meta = {"name": a.name, "description": a.meta.get("description", "")}
        meta.update(agent_map.get(a.name, {}))
        note = f"<!-- {GENERATED_NOTE.format(source=a.path)} -->\n"
        out[f".gemini/agents/{a.name}.md"] = (dump_frontmatter(meta) + note + with_preamble(a)).encode("utf-8")
    return out


def _strip_comments(text: str) -> str:
    """Remove // and /* */ comments outside JSON strings (used only for reading)."""
    out, i, n, in_str = [], 0, len(text), False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 1
            elif c == '"':
                in_str = False
        elif c == '"':
            in_str = True
            out.append(c)
        elif text.startswith("//", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        else:
            out.append(c)
        i += 1
    return "".join(out)


def _dump(data: Any) -> bytes:
    return (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def merge(rel: str, current: Optional[bytes]) -> Merge:
    if current is None:
        return Merge(content=_dump({"context": {"fileName": [_CONTEXT_FILE, _DEFAULT_CONTEXT_FILE]}}))
    try:
        text = current.decode("utf-8")
    except UnicodeDecodeError:
        return Merge(problem=f"not UTF-8 text; {_FIX}")
    has_comments = False
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        try:
            data = json.loads(_strip_comments(text))
            has_comments = True
        except json.JSONDecodeError as e:
            return Merge(problem=f"cannot parse JSON ({e}); fix the file, then {_FIX}")
    if not isinstance(data, dict):
        return Merge(problem=f"top level is not a JSON object; {_FIX}")

    ctx = data.get("context")
    if ctx is None:
        data["context"] = {"fileName": [_CONTEXT_FILE, _DEFAULT_CONTEXT_FILE]}
    elif not isinstance(ctx, dict):
        return Merge(problem=f'"context" is not an object; {_FIX}')
    else:
        names = ctx.get("fileName")
        if names is None:
            ctx["fileName"] = [_CONTEXT_FILE, _DEFAULT_CONTEXT_FILE]
        elif isinstance(names, str):
            if names == _CONTEXT_FILE:
                return Merge()
            ctx["fileName"] = [names, _CONTEXT_FILE]
        elif isinstance(names, list) and all(isinstance(x, str) for x in names):
            if _CONTEXT_FILE in names:
                return Merge()
            names.append(_CONTEXT_FILE)
        else:
            return Merge(problem=f'"context.fileName" is not a string or a list of strings; {_FIX}')

    if has_comments:
        return Merge(problem=f"the file has comments, which rewriting would remove; {_FIX}")
    return Merge(content=_dump(data))
