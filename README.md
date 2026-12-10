**English** | [한국어](README.ko.md)

# minimal

minimal is a project template designed from the ground up for agents to do the work. It sets up a multi-agent orchestration environment where agents split the roles of implementing, testing and reviewing code, with nothing beyond what is needed. Everything that could be left out was left out, so it works the moment you clone it.

You don't need to stand up Notion or Jira and wire them to your agents. The project is managed in a single GitHub Project, and the structure is ready for multi-agent coding tools such as Herdr and Orca to start working right away. The same structure works whether you develop alone or as a team.

## Features

- **No separate collaboration tool**: GitHub alone covers everything from managing work to agents working together.
- **Only decisions come to you**: agents handle everything from implementation to code review, and only what needs your approval arrives as an issue.
- **Same structure, solo or team**: a project you start alone grows into a team project as it is.
- **Mix any coding agents**: use Claude Code, Codex and Gemini CLI together, and pick a model for each agent.
- **Start right away**: clone it or install it into an existing project, and you're done. No extra packages.

## Installation

This setup comes from the [minimal](https://github.com/jinhyeok15/minimal) repository. For a new repository, you can also create it with **Use this template** on GitHub.

To add it to an existing project, use the install script. The script never overwrites a file your project already has; it reports the file as `skip`.

```bash
git clone https://github.com/jinhyeok15/minimal.git
python3 minimal/.agents/scripts/install.py <path to your project> --dry-run   # only lists what would change
python3 minimal/.agents/scripts/install.py <path to your project>
```

- Copied: `AGENTS.md`, `CLAUDE.md`, `.agents/` (definitions, adapters, the sync script, docs and templates), `.claude/settings.json`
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

| Tool | Compatibility layer |
|---|---|
| Claude Code | `CLAUDE.md`, `.claude/` |
| OpenAI Codex | `.codex/`, `.agents/skills/` |
| Gemini CLI | `.gemini/`, `.agents/skills/` |

Each agent can run with a different tool and model ([chapter 12](.agents/docs/en/12-extending.md#i-want-to-choose-each-agents-tool)). See [chapter 10](.agents/docs/en/10-platforms.md) for how each tool behaves.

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
