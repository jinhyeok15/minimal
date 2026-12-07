**English** | [한국어](../ko/02-architecture.md)

# 02. How are the agent documents managed?

This project manages agent documents (definitions) separately from the tools that run them. What an agent does is written once in `.agents/`, and the files that tools such as Claude Code or Codex read are generated from that source. So when you switch or add a tool, the agents keep working with the same rules and procedures.

## Directories

```text
.
├── AGENTS.md            Common instructions and entry point for every agent
├── CLAUDE.md            Entry point for Claude Code. Imports AGENTS.md
├── .agents/             Agent definitions and the code and docs that serve them
│   ├── agents/          Roles, responsibilities and constraints of agents
│   ├── rules/           Rules. index.md lists them
│   ├── skills/          Skills (Agent Skills specification)
│   ├── workflows/       Flows that chain several skills and agents
│   ├── adapters/        Code and settings that convert common definitions per tool
│   ├── scripts/         Sync script
│   ├── docs/            User documentation (en, ko)
│   └── examples/        Templates for project rules and skills
├── .claude/             Claude Code compatibility layer
├── .codex/              Codex compatibility layer
└── .gemini/             Gemini CLI compatibility layer
```

## Common definitions

| Kind | Location | Format | Standard |
|---|---|---|---|
| Instructions | `AGENTS.md` | Markdown | [AGENTS.md](https://agents.md/) |
| Skills | `.agents/skills/<name>/SKILL.md` | Markdown + YAML frontmatter | [Agent Skills](https://agentskills.io/specification) |
| Agents | `.agents/agents/<name>.md` | Markdown + YAML frontmatter (`name`, `description`, `metadata.rules`) | Defined by this project |
| Rules | `.agents/rules/<name>.md` | Markdown. Optional `paths` frontmatter | Defined by this project |
| Workflows | `.agents/workflows/<name>.md` | Markdown | Defined by this project |

- Common definitions never contain values for a specific model or tool. Values such as tool restrictions, models and blocking automatic invocation live in `.agents/adapters/<tool>/mapping.json`.
- A repeatable single procedure is a skill; a flow that chains several tasks and agents is a workflow. For example, the `orchestrate` skill owns the repository procedure, while the `task-pipeline` workflow defines the collaboration order implementer → tester → reviewer.
- Which rules a skill or agent reads is written in `metadata.rules` of its own frontmatter, as a string of rule file names separated by spaces (for example `"git.md spec-folder.md"`). Agent Skills allows `metadata` with string values, so skills stay within the specification.
- Rules do not repeat `AGENTS.md`. `AGENTS.md` holds the constraints that always apply; rules are the criteria read for each task.

## Three kinds of files

| Kind | Examples | Who edits them |
|---|---|---|
| Source | `AGENTS.md`, `.agents/**`, `.agents/adapters/*/mapping.json` | You |
| Hand-written tool settings | `CLAUDE.md`, `.claude/settings.json`, `.gemini/settings.json` | You. Sync only adds `AGENTS.md` to `context.fileName` of `.gemini/settings.json` |
| Generated files | `.claude/agents/`, `.claude/skills/`, `.claude/rules/`, `.codex/agents/`, `.agents/skills/*/agents/openai.yaml`, `.gemini/agents/` | `.agents/scripts/sync.py` |

Each generated file starts with its source path and a "do not edit" note. The sync script records the files it creates, with their hashes, in a manifest (`.<tool>/.sync-manifest.json`), and never overwrites files that are not in the record or that were edited by hand ([chapter 11](11-sync.md)).

## Where does each kind of asset go?

Everything related to agents has a fixed place, depending on what kind of content it is. When you add something new, first decide which category it belongs to.

| Category | Examples | Where it goes |
|---|---|---|
| Universal | Constraints that always apply, work rules, agents' roles, skills' procedures, the way-of-working docs | `AGENTS.md`, `.agents/`, `.agents/docs/` |
| Provider-specific | Agents' tool restrictions and models, skills' blocking of automatic invocation and argument hints, permissions | `.agents/adapters/<tool>/mapping.json`, and hand-written settings such as `.claude/settings.json` |
| Project-specific | Implementation order, use-case test commands, code design, infrastructure, language, database and API spec rules, local environment tasks | Project rules (`.agents/rules/`, scope `Project`) and project skills. Templates are in `.agents/examples/` ([chapter 12](12-extending.md)) |
| Runtime | Conversation history, run state, connection secrets | Never in the repository. If you need run state, keep it in `.runtime/`, which Git ignores |

Keep each piece of content in one place only. For example, the list of rules a skill or agent reads is written once, in `metadata.rules` of its definition.

## How each tool reads the common definitions

| Common definition | Claude Code | Codex | Gemini CLI |
|---|---|---|---|
| `AGENTS.md` | `@AGENTS.md` in `CLAUDE.md` | Read directly | `context.fileName` in `.gemini/settings.json` |
| Skills | Generated into `.claude/skills/` | Reads `.agents/skills/` directly | Reads `.agents/skills/` directly |
| Agents | Generated into `.claude/agents/*.md` | Generated into `.codex/agents/*.toml` | Generated into `.gemini/agents/*.md` |
| Rules | Generated into `.claude/rules/` when they have `paths`. Skills and agents read the rules in `metadata.rules` | Skills and agents read the rules in `metadata.rules` | Skills and agents read the rules in `metadata.rules` |

Details and verification results per tool are in [chapter 10](10-platforms.md).

## Common core and the GitHub workflow

The agent documents have two layers.

| Layer | What it contains | Needs GitHub |
|---|---|---|
| Common core | `AGENTS.md`, `git.md`, `spec-folder.md`, `priority.md`, `docs.md`, the adapters, `sync.py` | No |
| GitHub workflow | `github.md`, `issue.md`, the skills `feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close`, `github-setup`, the agents tester, reviewer, issuer, and the workflows | Yes (`gh`, PRs, issues, Milestones, Projects) |

GitHub rules are read only by the skills and agents that list them in `metadata.rules`. To use only the common core, see [chapter 12](12-extending.md#i-want-to-use-it-without-github).

---

Previous: [01. What do I need before I start?](01-setup.md) · Next: [03. How do I share work with AI?](03-how-we-work.md)
