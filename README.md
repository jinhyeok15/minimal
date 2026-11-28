**English** | [한국어](README.ko.md)

# minimal

A provider-independent boilerplate for AI agents. Write your agents' rules, skills and roles once in `AGENTS.md` and `.agents/`, and Claude Code, OpenAI Codex and Gemini CLI all work from the same definitions.

Repositories that use this boilerplate run everything from creating branches to implementation, testing and review together with AI. The order of work is defined as skills, so running the skills one after another carries the work forward. People decide what to do and only review the decisions the AI raises.

## Features

- **Single source of truth**: common definitions live only in `.agents/`. `scripts/sync.py` generates the files each tool needs.
- **Open standards**: instructions follow [AGENTS.md](https://agents.md/), skills follow the [Agent Skills](https://agentskills.io/specification) specification.
- **Native features**: each tool's own features, such as Claude Code hooks and tool restrictions or Codex skill policies, are kept through `adapters/`.
- **Your settings are safe**: sync gives the same result however often you run it, and never overwrites files you created or edited. In your `.gemini/settings.json` it only adds `AGENTS.md` to `context.fileName`, and only when that is safe.
- **GitHub workflow is a separate layer**: the common definitions, sync and validation work without GitHub. The GitHub way of working (PRs, issues, Milestones, Projects) is a set of skills, agents and rules you can remove.
- **Comments are checked by account**: skills that act on GitHub comments decide the author by the GitHub account and its repository permission, never by the text of the comment.
- **No dependencies**: only the Python 3.9 standard library.

## Quick start

```bash
# New repository: click "Use this template" on GitHub, or
git clone https://github.com/jinhyeok15/minimal.git

# Install into an existing project
python3 minimal/scripts/install.py <path to your project>

# After editing the common definitions
python3 scripts/sync.py
python3 scripts/validate.py
```

## Supported tools

| Tool | Compatibility layer | Verified |
|---|---|---|
| Claude Code | `CLAUDE.md`, `.claude/` | Run locally (Claude Code 2.1.140) |
| OpenAI Codex | `.codex/`, `.agents/skills/` | Official docs only, not run |
| Gemini CLI | `.gemini/`, `.agents/skills/` | Official docs only, not run |

Cursor, GitHub Copilot and OpenCode are planned. See [chapter 10](docs/en/10-platforms.md) for the detailed results.

If you are new here, read from chapter 01 in order.

## Part 1. Understanding the structure

1. [What do I need before I start?](docs/en/01-setup.md)
2. [How is the repository organized?](docs/en/02-architecture.md)

## Part 2. Learning the way of working

3. [How do I share work with AI?](docs/en/03-how-we-work.md)
4. [What is the branch strategy?](docs/en/04-branches.md)
5. [How do I build a new feature?](docs/en/05-new-feature.md)
6. [How do I review issues raised by AI?](docs/en/06-review-issues.md)
7. [What do I do when work stops?](docs/en/07-troubleshooting.md)
8. [When are skills and agents used?](docs/en/08-skills-and-agents.md)
9. [What are the common rules?](docs/en/09-rules.md)

## Part 3. Tools and extension

10. [How does each tool behave?](docs/en/10-platforms.md)
11. [How do I sync the settings?](docs/en/11-sync.md)
12. [I want to add rules or tools](docs/en/12-extending.md)

## Appendix

- [What do the terms mean?](docs/en/glossary.md)

## License

[MIT](LICENSE)
