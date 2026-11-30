#!/usr/bin/env python3
"""SubagentStart hook: put an agent's rules into its context.

Reads the hook input (JSON on stdin), takes `agent_type`, reads
`metadata.rules` from that agent's definition (.agents/agents/<name>.md), and
returns the listed rule files as `additionalContext`.

Claude Code caps additionalContext at 10,000 characters. Files that do not fit
under LIMIT are not cut in the middle; they are listed by path instead so the
agent reads them itself (each generated agent file already says to do so).

Agents without a definition (built-in agents such as Explore) get nothing.
A definition that cannot be parsed is reported on stderr with exit code 1
(a non-blocking hook error), never ignored silently.
"""
import json
import os
import sys
from pathlib import Path

LIMIT = 9500
SKIPPED_NOTE = "Rules this hook could not include. Read them yourself before you start: "


def _root():
    return Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])


def build(root, agent):
    """Return the rules text for `agent` (raises adapters.base.FrontmatterError)."""
    sys.path.insert(0, str(root / ".agents"))
    from adapters.base import read_definition, rule_names, Definition  # noqa: E402

    if not agent or not all(c.isalnum() or c in "-_" for c in agent):
        return ""
    path = root / ".agents" / "agents" / f"{agent}.md"
    if not path.is_file():
        return ""
    meta, body = read_definition(root, path)
    names = rule_names(Definition(name=agent, path="", meta=meta, body=body))
    rules_dir = root / ".agents" / "rules"
    parts, skipped, size = [], [], 0
    for name in names:
        p = rules_dir / name
        if not p.is_file():
            skipped.append(f".agents/rules/{name}")
            continue
        chunk = f"<!-- .agents/rules/{name} -->\n{p.read_text(encoding='utf-8')}\n"
        if size + len(chunk) > LIMIT:
            skipped.append(f".agents/rules/{name}")
            continue
        parts.append(chunk)
        size += len(chunk)
    if skipped:
        parts.append(SKIPPED_NOTE + ", ".join(skipped) + "\n")
    return "".join(parts)


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        data = {}
    agent = str(data.get("agent_type") or (sys.argv[1] if len(sys.argv) > 1 else ""))
    agent = agent.split(":")[-1]  # plugin agents: "<plugin>:<name>"
    try:
        text = build(_root(), agent)
    except Exception as e:  # report every failure; the agent still starts
        print(f"inject-rules: {e}", file=sys.stderr)
        return 1
    if text:
        json.dump({"hookSpecificOutput": {"hookEventName": "SubagentStart", "additionalContext": text}},
                  sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
