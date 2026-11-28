**English** | [한국어](../ko/02-architecture.md)

# 02. How is the repository organized?

This boilerplate separates agent definitions from the tools that run them. What an agent does is written once in `.agents/`, and the files that tools such as Claude Code or Codex read are generated from that source. So when you switch or add a tool, the agents keep working with the same rules and procedures.

## Directories

```text
.
├── AGENTS.md            Common instructions and entry point for every agent
├── CLAUDE.md            Entry point for Claude Code. Imports AGENTS.md
├── .agents/             Common definitions (single source of truth)
│   ├── agents/          Roles, responsibilities and constraints of agents
│   ├── rules/           Rules. index.md decides who reads what
│   ├── skills/          Skills (Agent Skills specification)
│   └── workflows/       Flows that chain several skills and agents
├── .claude/             Claude Code compatibility layer
├── .codex/              Codex compatibility layer
├── .gemini/             Gemini CLI compatibility layer
├── adapters/            Code and settings that convert common definitions per tool
├── scripts/             Sync, validation and install scripts
├── examples/            Templates for project rules and skills
└── docs/                User documentation (en, ko)
```

## Common definitions

| Kind | Location | Format | Standard |
|---|---|---|---|
| Instructions | `AGENTS.md` | Markdown | [AGENTS.md](https://agents.md/) |
| Skills | `.agents/skills/<name>/SKILL.md` | Markdown + YAML frontmatter | [Agent Skills](https://agentskills.io/specification) |
| Agents | `.agents/agents/<name>.md` | Markdown + YAML frontmatter (`name`, `description`) | Defined by this boilerplate |
| Rules | `.agents/rules/<name>.md` | Markdown. Optional `paths` frontmatter | Defined by this boilerplate |
| Workflows | `.agents/workflows/<name>.md` | Markdown | Defined by this boilerplate |

- Common definitions never contain values for a specific model or tool. Values such as tool restrictions, models and blocking automatic invocation live in `adapters/<tool>/mapping.json`.
- A repeatable single procedure is a skill; a flow that chains several tasks and agents is a workflow. For example, the `orchestrate` skill owns the repository procedure, while the `task-pipeline` workflow defines the collaboration order implementer → tester → reviewer.
- Rules do not repeat `AGENTS.md`. `AGENTS.md` holds the constraints that always apply; rules are the criteria read for each task.

## Three kinds of files

| Kind | Examples | Who edits them |
|---|---|---|
| Source | `AGENTS.md`, `.agents/**`, `adapters/*/mapping.json` | You |
| Hand-written tool settings | `CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/` | You |
| Generated files | `.claude/agents/`, `.claude/skills/`, `.claude/rules/`, `.codex/agents/`, `.agents/skills/*/agents/openai.yaml`, `.gemini/settings.json`, `.gemini/agents/` | `scripts/sync.py` |

Each generated file starts with its source path and a "do not edit" note. The sync script records the files it creates, with their hashes, in a manifest (`.<tool>/.sync-manifest.json`), and never overwrites files that are not in the record or that were edited by hand ([chapter 11](11-sync.md)).

## What was taken from the original setup

This boilerplate was built by splitting up a Claude Code setup (`.claude/`, `AGENTS.md`, docs) used in one project.

| Category | Original assets | In this boilerplate |
|---|---|---|
| Universal | Constraints in `AGENTS.md`, five common rules (`git`, `spec-folder`, `docs`, `priority`, `issue`), four agents, eight skills, the way-of-working docs | Moved to `.agents/` and `docs/`. Domain examples were replaced with generic ones |
| Provider-specific | Agents' `tools` and `model`, skills' `disable-model-invocation` and `argument-hint`, permissions and hooks in `settings.json` | Split into `adapters/claude/mapping.json` and `.claude/` |
| Project-specific | Language, database and API spec rules, the local database skill, project data | Not taken. Only the shape of rules and skills is kept as templates in `examples/` |
| Runtime | Conversation history, connection secrets | Not taken. If you need run state, keep it in `.runtime/`, which Git ignores |
| Redundant | Rule lists repeated as hook arguments per agent, the one-line import in `.claude/CLAUDE.md` | Merged into the single "에이전트별 rules" (rules per agent) table in `index.md`. The import moved to the root `CLAUDE.md` |

## How each tool reads the common definitions

| Common definition | Claude Code | Codex | Gemini CLI |
|---|---|---|---|
| `AGENTS.md` | `@AGENTS.md` in `CLAUDE.md` | Read directly | `context.fileName` in `.gemini/settings.json` |
| Skills | Generated into `.claude/skills/` | Reads `.agents/skills/` directly | Reads `.agents/skills/` directly |
| Agents | Generated into `.claude/agents/*.md` | Generated into `.codex/agents/*.toml` | Generated into `.gemini/agents/*.md` |
| Rules | Generated into `.claude/rules/` when they have `paths`. A hook injects them into agents | Skills and agents read them via `index.md` | Skills and agents read them via `index.md` |

Details and verification results per tool are in [chapter 10](10-platforms.md).

---

Previous: [01. What do I need before I start?](01-setup.md) · Next: [03. How do I share work with AI?](03-how-we-work.md)
