---
name: project-ops
description: Explains this project's local runtime environment tasks (start, stop, status, re-initialize, load data, clean up) and runs them according to their level. Use when the maintainer asks how to do such a task or asks to run it.
metadata:
  rules: ""
---

# Project task guide

> An example template. Copy it into `.agents/skills/project-ops/`, fill in the situation table and supporting files for your project, and list the rules this skill reads in `metadata.rules` of the frontmatter.

Pick the situation that matches the maintainer's question, read only its supporting file, and explain the commands, order and impact (data that gets deleted, etc.). Whether to run follows the levels below.

When you start, read the rules (in `.agents/rules/`) listed in `metadata.rules` of this skill's frontmatter (`.agents/skills/project-ops/SKILL.md`). Run all commands from the project root.

## Situations

| Situation | Supporting file | Level |
|---|---|---|
| Turning the runtime environment on or off | `references/<file>.md` | Normal |
| Checking the runtime environment's status | `references/<file>.md` | Read |
| Re-initializing | `references/<file>.md` | Normal |
| Full clean-up | `references/<file>.md` | Dangerous. Lookups are Read |

## Levels

- **Read**: only read files or state. Do it right away without asking, and show the result.
- **Normal**: show the commands, order and impact, then ask "Shall I run it?". Once approved, run it to the end in the order of the supporting file without asking again midway. If declined, leave only the commands.
- **Dangerous**: only propose the commands, order and impact; do not run them. Say "Please run this command yourself". Block these commands in the tool's permission settings (deny).

When several situations follow one another (example: load data after re-initializing), explain them at once and follow the rules above per level.

If an error occurs while running, do not retry; explain the error and the remedy in the supporting file.
