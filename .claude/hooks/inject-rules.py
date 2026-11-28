#!/usr/bin/env python3
"""SubagentStart hook: put an agent's rules into its context.

Reads the hook input (JSON on stdin), takes `agent_type`, finds that agent's
row in the "에이전트별 rules" table of .agents/rules/index.md, and returns the
listed rule files as `additionalContext`.

Claude Code caps additionalContext at 10,000 characters. Files that do not fit
under LIMIT are not cut in the middle; they are listed by path instead so the
agent reads them itself (each agent definition already says to do so).

Agents without a row (built-in agents such as Explore) get nothing.
"""
import json
import os
import re
import sys
from pathlib import Path

LIMIT = 9500
SECTION = "## 에이전트별 rules"


def rules_for(index_text, agent):
    lines = index_text.splitlines()
    try:
        start = next(i for i, l in enumerate(lines) if l.strip() == SECTION)
    except StopIteration:
        return []
    for line in lines[start + 1:]:
        if line.startswith("## "):
            break
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or cells[0].strip("`") != agent:
            continue
        return re.findall(r"`([^`]+\.md)`", cells[1])
    return []


def build(root, agent):
    rules_dir = root / ".agents" / "rules"
    index = rules_dir / "index.md"
    if not index.is_file():
        return ""
    parts, skipped, size = [], [], 0
    for name in rules_for(index.read_text(encoding="utf-8"), agent):
        p = rules_dir / name
        if not p.is_file():
            continue
        chunk = f"<!-- .agents/rules/{name} -->\n{p.read_text(encoding='utf-8')}\n"
        if size + len(chunk) > LIMIT:
            skipped.append(f".agents/rules/{name}")
            continue
        parts.append(chunk)
        size += len(chunk)
    if skipped:
        parts.append("이 hook에 담지 못한 rules다. 작업 전에 직접 읽는다: " + ", ".join(skipped) + "\n")
    return "".join(parts)


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        data = {}
    agent = str(data.get("agent_type") or (sys.argv[1] if len(sys.argv) > 1 else ""))
    agent = agent.split(":")[-1]  # plugin agents: "<plugin>:<name>"
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
    text = build(root, agent)
    if text:
        json.dump({"hookSpecificOutput": {"hookEventName": "SubagentStart", "additionalContext": text}},
                  sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
