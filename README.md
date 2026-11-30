**English** | [한국어](README.ko.md)

# minimal

A provider-independent boilerplate for AI agents. Write your agents' rules, skills and roles once in `AGENTS.md` and `.agents/`, and Claude Code, OpenAI Codex and Gemini CLI all work from the same definitions.

Repositories that use this boilerplate run everything from creating branches to implementation, testing and review together with AI. The order of work is defined as skills, so running the skills one after another carries the work forward. People decide what to do and only review the decisions the AI raises.

## Features

- **Rules live in one place**: when each AI coding agent has its own instructions, you tend to update one and forget the rest. Then the same project works differently depending on which agent you use. You write the rules and the work order once, and the boilerplate generates each agent's settings from them.
- **Open standards**: if you write for one agent's format, you have to start over when you switch agents. This boilerplate follows open standards shared by many agents, so you can move to another agent or add a new one with little work.
- **Each agent's strengths are kept**: using only what every agent has in common means losing what each one does best. The common rules stay the same, and the boilerplate adds features unique to an agent only to that agent's settings.
- **Your settings are left alone**: whether you add this to an existing project or regenerate the settings, files you created or edited stay as they are. If a file overlaps, the boilerplate reports it instead of overwriting it, so you can check it and decide. You can add it to a project already in use without worry.
- **Nothing to install**: all you need is Python. It adds no packages to your project, so nothing clashes with your existing dependencies. No external package update can suddenly break it either.

## Installation

This setup comes from the [minimal](https://github.com/jinhyeok15/minimal) repository. For a new repository, you can also create it with **Use this template** on GitHub.

To add it to an existing project, use the install script. The script never overwrites a file your project already has; it reports the file as `skip`.

```bash
git clone https://github.com/jinhyeok15/minimal.git
python3 minimal/.agents/scripts/install.py <path to your project> --dry-run   # only lists what would change
python3 minimal/.agents/scripts/install.py <path to your project>
```

- Copied: `AGENTS.md`, `CLAUDE.md`, `.agents/` (definitions, adapters, the sync script, docs and templates), `.claude/settings.json`, `.claude/hooks/`
- Not copied: README, LICENSE, `.github/`, `.agents/scripts/install.py`, `.agents/scripts/validate.py`, `.agents/scripts/check_docs.py`
- If `AGENTS.md`, `CLAUDE.md` or `.claude/settings.json` already exists, merge in what the script tells you, by hand.
- After copying, the script runs `.agents/scripts/sync.py` in your project to create each tool's files.

Updating is not automatic. Running the script again copies only the files you do not have yet. Compare changed files with the minimal repository yourself.

### After adopting it

- Delete this section, and replace README and LICENSE with your project's own.
- Change the language table in `.agents/rules/docs.md` to the languages you use.
- To delete `.agents/examples/` after moving the templates you need, also change the places that point to it (`.agents/rules/index.md`, docs chapters 08 and 12).
- If you used the template, `.github/`, `.agents/scripts/install.py`, `.agents/scripts/validate.py` and `.agents/scripts/check_docs.py` are the CI, install tool and check scripts of the minimal repository. Delete them if you do not need them.

## After editing the common definitions

After editing the common definitions, regenerate each tool's files with the sync script.

```bash
python3 .agents/scripts/sync.py
```

## Supported tools

| Tool | Compatibility layer | Verified |
|---|---|---|
| Claude Code | `CLAUDE.md`, `.claude/` | Run locally (Claude Code 2.1.140) |
| OpenAI Codex | `.codex/`, `.agents/skills/` | Official docs only, not run |
| Gemini CLI | `.gemini/`, `.agents/skills/` | Official docs only, not run |

Cursor, GitHub Copilot and OpenCode are planned. See [chapter 10](.agents/docs/en/10-platforms.md) for the detailed results.

If you are new here, read from chapter 01 in order.

## Part 1. Understanding the structure

1. [What do I need before I start?](.agents/docs/en/01-setup.md)
2. [How are the agent documents managed?](.agents/docs/en/02-architecture.md)

## Part 2. Learning the way of working

3. [How do I share work with AI?](.agents/docs/en/03-how-we-work.md)
4. [What is the branch strategy?](.agents/docs/en/04-branches.md)
5. [How do I build a new feature?](.agents/docs/en/05-new-feature.md)
6. [How do I review issues raised by AI?](.agents/docs/en/06-review-issues.md)
7. [What do I do when work stops?](.agents/docs/en/07-troubleshooting.md)
8. [When are skills and agents used?](.agents/docs/en/08-skills-and-agents.md)
9. [What are the common rules?](.agents/docs/en/09-rules.md)

## Part 3. Tools and extension

10. [How does each tool behave?](.agents/docs/en/10-platforms.md)
11. [How do I sync the settings?](.agents/docs/en/11-sync.md)
12. [I want to add rules or tools](.agents/docs/en/12-extending.md)

## Appendix

- [What do the terms mean?](.agents/docs/en/glossary.md)

## License

[MIT](LICENSE)
