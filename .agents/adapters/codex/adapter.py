"""Codex adapter.

Codex reads AGENTS.md and .agents/skills/ natively, so they are not copied.

Generates:
  .codex/agents/<name>.toml                      from .agents/agents/<name>.md
  .agents/skills/<name>/agents/openai.yaml       only for skills listed under
                                                 "codex" > "skills" in .agents/settings.json

Custom agent fields (name, description, developer_instructions) follow the
Codex subagents documentation. developer_instructions is the agent body with a
"Rules" section built from metadata.rules. sandbox_mode is not generated: a
read-only sandbox would also block the gh and test commands these agents need.
`agents/openai.yaml` is the Codex location for per-skill policy
(`policy.allow_implicit_invocation`). The `agents/` folder is reserved for
provider metadata and is never copied to other providers.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

import subprocess
import tempfile

from adapters.base import GENERATED_NOTE, SETTINGS, Repo, RunResult, RunTask, tool_settings, with_preamble

NAME = "codex"
MANIFEST = ".codex/.sync-manifest.json"
EXECUTABLE = "codex"
RUN_KEYS = ("model", "effort")

_HERE = Path(__file__).resolve().parent


def _toml_basic(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)  # JSON string escapes are valid TOML basic-string escapes


def _toml_multiline(s: str) -> str:
    esc = s.replace("\\", "\\\\").replace('"', '\\"')
    return '"""\n' + esc + ('' if esc.endswith("\n") else "\n") + '"""'


def _yaml_value(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    return json.dumps(v, ensure_ascii=False)


def generate(repo: Repo) -> Dict[str, bytes]:
    mapping = tool_settings(_HERE)
    skill_map = mapping.get("skills", {})
    out: Dict[str, bytes] = {}

    for a in repo.agents:
        lines = [f"# {GENERATED_NOTE.format(source=a.path)}"]
        lines.append(f"name = {_toml_basic(a.name)}")
        lines.append(f"description = {_toml_basic(a.meta.get('description', ''))}")
        lines.append(f"developer_instructions = {_toml_multiline(with_preamble(a).strip())}")
        out[f".codex/agents/{a.name}.toml"] = ("\n".join(lines) + "\n").encode("utf-8")

    skills = {s.name: s for s in repo.skills}
    for name, policy in skill_map.items():
        if name not in skills:
            continue  # unknown names are skipped
        src_dir = skills[name].path.rsplit("/", 1)[0]
        lines = [f"# {GENERATED_NOTE.format(source=SETTINGS)}", "policy:"]
        lines.extend(f"  {k}: {_yaml_value(v)}" for k, v in policy.items())
        out[f"{src_dir}/agents/openai.yaml"] = ("\n".join(lines) + "\n").encode("utf-8")

    return out


def run(task: RunTask) -> RunResult:
    """Run the agent with `codex exec`.

    The agent definition and its input are passed as the prompt. stdin is
    closed, because `codex exec` otherwise waits for more input. The sandbox
    allows writing in the repository and network access, which git push and
    gh need.
    """
    prompt = with_preamble(task.agent).strip() + "\n\n## Input\n\n" + task.input.strip() + "\n"
    with tempfile.TemporaryDirectory() as tmp:
        last = Path(tmp) / "last-message.txt"
        cmd = [EXECUTABLE, "exec", "-C", str(task.root), "-s", "workspace-write",
               "-c", "sandbox_workspace_write.network_access=true", "-o", str(last)]
        if task.model:
            cmd += ["-m", task.model]
        if task.effort:
            cmd += ["-c", f"model_reasoning_effort={task.effort}"]
        cmd.append(prompt)
        p = subprocess.run(cmd, cwd=task.root, stdin=subprocess.DEVNULL, capture_output=True, text=True)
        if last.is_file():
            return RunResult(p.returncode == 0, last.read_text(encoding="utf-8").strip())
    return RunResult(False, (p.stderr or p.stdout).strip()[-4000:])
