**English** | [한국어](../ko/02-architecture.md)

# 02. How are the agent documents managed?

The agent documents of this project have three parts: `AGENTS.md`, the entry point every agent reads first; `.agents/`, the source of the agent definitions; and the compatibility layers made from that source for each tool (`.claude/`, `.codex/`, `.gemini/`). What an agent does is written once in `.agents/`, and tools such as Claude Code or Codex read the files made from that source. So when you switch or add a tool, the agents keep working with the same rules and procedures.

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
│   ├── scripts/         Sync and agent run scripts
│   ├── docs/            User documentation (en, ko)
│   ├── examples/        Templates for project rules and skills
│   └── settings.json    Per-tool values and the tool that runs each agent
├── .claude/             Claude Code compatibility layer
├── .codex/              Codex compatibility layer
└── .gemini/             Gemini CLI compatibility layer
```

## AGENTS.md and CLAUDE.md

`AGENTS.md` is an instruction file that many AI tools read (the [AGENTS.md](https://agents.md/) format). It holds the constraints that always apply, whatever the conversation, and the layout of `.agents/`. The criteria read for each task are kept separately in `.agents/rules/`.

`CLAUDE.md` is the entry point Claude Code reads. It only imports `AGENTS.md` and `.agents/rules/git.md`.

## The role of .agents/

`.agents/` is the source of every definition about agents. Agents, rules, skills and workflows are written here once, independent of tools. The values that differ per tool live in `.agents/settings.json`, and the conversion code in `.agents/adapters/`. After you edit a definition and run the sync script, the files the tools read are created in the compatibility layers ([chapter 11](11-sync.md)).

### agents/

Holds the agent definitions. An agent is an AI worker a skill delegates to. One file (`.agents/agents/<name>.md`) is the role, responsibilities and constraints of one agent. Its frontmatter has `name`, `description` and `metadata.rules`. Today there are the implementer, tester, reviewer and issuer ([chapter 08](08-skills-and-agents.md#agents)).

### rules/

Holds the working rules. Skills and agents read the rules listed in `metadata.rules` of their own frontmatter when they start. `index.md` lists every rule. Rules fall into three scopes.

| Scope | Examples |
|---|---|
| Common | `git.md`, `spec-folder.md`, `priority.md`, `docs.md` |
| GitHub | `github.md`, `issue.md` |
| Project | Rules a project adds, such as the implementation order and use-case tests |

[Chapter 09](09-rules.md) summarizes the rules.

### skills/

Holds the skills. A skill is a procedure you run. One folder (`.agents/skills/<name>/`) is one skill, with `SKILL.md` and supporting files. The format follows the [Agent Skills](https://agentskills.io/specification) specification ([chapter 08](08-skills-and-agents.md)).

### workflows/

Holds the flows that chain several skills and agents. A skill is a single repeatable procedure; a workflow fixes the order in which those procedures and agents follow one another, and what they hand over.

| File | Content |
|---|---|
| `feature-lifecycle.md` | The order of you and the skills from opening a feature until closing it |
| `task-pipeline.md` | The implementer → tester → reviewer collaboration that turns one spec into a mergeable PR |

### adapters/

Holds the code that converts common definitions into each tool's format and runs agents with each tool. One tool is one folder.

| File | Content |
|---|---|
| `base.py` | Reading definitions and settings and handling frontmatter, shared by every adapter |
| `<tool>/adapter.py` | The code that creates the files the tool reads, and runs an agent with the tool's CLI |

How to add a new tool is in [chapter 12](12-extending.md#i-want-to-add-a-new-tool).

### scripts/

| File | What it does |
|---|---|
| `sync.py` | Runs the adapters to create and update the files of the compatibility layers ([chapter 11](11-sync.md)) |
| `run_agent.py` | Runs one agent with the tool, model and effort set in `settings.json` ([chapter 12](12-extending.md#i-want-to-choose-each-agents-tool)) |
| `install.py` | Installs minimal into another project |
| `validate.py` | Checks that the common definitions and the generated files agree |
| `check_docs.py` | Checks the links and format of README and docs |

`install.py`, `validate.py` and `check_docs.py` serve the minimal repository, so they are not copied when installing into another project.

### docs/

The user documentation you are reading. Each language has a folder (`en/`, `ko/`) with the same file names and structure. Images are in `assets/`.

### examples/

Templates each project fills in. Copy them into `.agents/rules/` or `.agents/skills/` to use them; they are not read as they are ([chapter 12](12-extending.md)).

| Folder | Templates |
|---|---|
| `project-rules/` | Implementation order, use-case test, code design and infrastructure rules |
| `project-skills/` | A project skill for tasks such as starting the local environment or loading data |

### settings.json

The settings a project changes for its agents. It has three kinds of sections.

| Section | Content | When a change applies |
|---|---|---|
| `language` | The language the AI writes specs, PRs, issues, comments and reviews in, as a language code such as `ko` or `en`. If it is empty, the AI writes in the language you use | At the next run |
| `run` | The tool, model and effort that run each agent. `run_agent.py` reads it | At the next agent run |
| `claude`, `codex`, `gemini` | Values only that tool has, such as agents' tool restrictions and blocking automatic invocation of skills. `sync.py` puts them into the tool's generated files | After you run `sync.py` |

Values that differ per tool live here, not in the common definitions. So the same definitions can still use what each tool does best. How to set `run` is in [chapter 12](12-extending.md#i-want-to-choose-each-agents-tool).

## Common core and the GitHub workflow

The definitions in `.agents/` have two layers.

| Layer | What it contains | Needs GitHub |
|---|---|---|
| Common core | `AGENTS.md`, `git.md`, `spec-folder.md`, `priority.md`, `docs.md`, the adapters, `sync.py` | No |
| GitHub workflow | `github.md`, `issue.md`, the skills `feature-open`, `spec`, `implement`, `github-comments`, `feature-close`, `github-setup`, the agents tester, reviewer, issuer, and the workflows | Yes (`gh`, PRs, issues, Milestones, Projects) |

GitHub rules are read only by the skills and agents that list them in `metadata.rules`. To use only the common core, see [chapter 12](12-extending.md#i-want-to-use-it-without-github).

## Compatibility layers

A compatibility layer is the settings of one tool, placed where that tool reads them. Most of it is generated files that `sync.py` creates from `.agents/`. Each generated file starts with its source path and a "do not edit" note. Do not edit generated files; edit the source and sync.

| Compatibility layer | What it contains |
|---|---|
| `.claude/` | `agents/`, `skills/`, `rules/` (generated files), `settings.json` (permission settings you edit), `.sync-manifest.json` |
| `.codex/` | `agents/*.toml` (generated files), `.sync-manifest.json`. Skills are read from `.agents/skills/` directly, and blocking automatic invocation is in `.agents/skills/<name>/agents/openai.yaml` (generated files) |
| `.gemini/` | `agents/*.md` (generated files), `settings.json` (your file; sync only adds `AGENTS.md` to `context.fileName`), `.sync-manifest.json` |

`.sync-manifest.json` records the files the sync script created and their hashes. Details per tool are in [chapter 10](10-platforms.md).

---

Previous: [01. What do I need before I start?](01-setup.md) · Next: [03. How do I share work with AI?](03-how-we-work.md)
