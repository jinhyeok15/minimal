#!/usr/bin/env python3
"""Run one agent with the tool, model and effort set in .agents/settings.json.

Usage:
  python3 .agents/scripts/run_agent.py --show <agent>
      Print the run setting of the agent as JSON: {"agent", "tool", "model", "effort"}.
  python3 .agents/scripts/run_agent.py <agent> --input <file>
      Run the agent with its tool. <file> holds what the agent receives
      (task-pipeline "Receives"). Prints JSON: {"agent", "tool", "ok", "report"},
      where report is the agent's last reply or why the run failed.
  python3 .agents/scripts/run_agent.py --check
      Check .agents/settings.json and that the CLI of every tool in use is installed.

Exit codes: 0 done, 1 the run or check failed, 2 bad input.
Only the Python standard library is used (Python 3.9+).
"""
from __future__ import annotations

import argparse
import importlib
import json
import shutil
import sys
from pathlib import Path
from typing import Any, Dict

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".agents"))

from adapters.base import (FrontmatterError, Repo, RunTask, load_settings, run_setting,  # noqa: E402
                           settings_problems)


def adapters() -> Dict[str, Any]:
    names = sorted(p.parent.name for p in (ROOT / ".agents/adapters").glob("*/adapter.py"))
    return {n: importlib.import_module(f"adapters.{n}.adapter") for n in names}


def emit(data: Dict[str, Any]) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("agent", nargs="?")
    ap.add_argument("--input", help="file with what the agent receives")
    ap.add_argument("--show", metavar="AGENT", help="print the run setting of AGENT")
    ap.add_argument("--check", action="store_true", help="check settings and installed tools")
    args = ap.parse_args(argv)

    try:
        repo = Repo.load(ROOT)
        settings = load_settings(ROOT)
    except (FrontmatterError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    mods = adapters()
    problems = settings_problems(settings, repo, mods)
    if problems:
        for p in problems:
            print(f"error: .agents/settings.json: {p}", file=sys.stderr)
        return 2

    agents = {a.name: a for a in repo.agents}

    if args.check:
        tools = sorted({run_setting(settings, a)["tool"] for a in agents})
        missing = [t for t in tools if shutil.which(mods[t].EXECUTABLE) is None]
        for t in tools:
            state = "missing" if t in missing else "ok"
            print(f"{t:8} {mods[t].EXECUTABLE:8} {state}")
        return 1 if missing else 0

    name = args.show or args.agent
    if name not in agents:
        print(f"unknown agent: {name} (one of: {', '.join(sorted(agents))})", file=sys.stderr)
        return 2
    setting = run_setting(settings, name)
    tool = setting["tool"]

    if args.show:
        emit({"agent": name, "tool": tool, "model": setting.get("model"), "effort": setting.get("effort")})
        return 0

    if not args.input:
        print("--input <file> is required to run an agent", file=sys.stderr)
        return 2
    mod = mods[tool]
    if shutil.which(mod.EXECUTABLE) is None:
        emit({"agent": name, "tool": tool, "ok": False,
              "report": f"`{mod.EXECUTABLE}` is not installed; install it or change run.agents.{name} in .agents/settings.json"})
        return 1
    task = RunTask(root=ROOT, agent=agents[name], input=Path(args.input).read_text(encoding="utf-8"),
                   model=setting.get("model"), effort=setting.get("effort"))
    result = mod.run(task)
    emit({"agent": name, "tool": tool, "ok": result.ok, "report": result.report})
    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())
