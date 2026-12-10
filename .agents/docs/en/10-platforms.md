**English** | [한국어](../ko/10-platforms.md)

# 10. How does each tool behave?

Three tools are supported: Claude Code, OpenAI Codex and Gemini CLI. All three use `AGENTS.md` and `.agents/` as the common source, and each tool's native settings are kept as a compatibility layer (`.claude/`, `.codex/`, `.gemini/`). The generated files of each layer are produced by the code in `.agents/adapters/<tool>/`.

- The task pipeline (`.agents/workflows/task-pipeline.md`) works the same in any tool that can run subagents. If a tool cannot reuse a finished agent, the Orchestrator starts a new implementer and passes the PR number and what to fix.
- Each agent runs with the tool set for it in `.agents/settings.json`. The Orchestrator runs an agent set to its own tool as a subagent, and an agent set to another tool with `.agents/scripts/run_agent.py` ([chapter 12](12-extending.md#i-want-to-choose-each-agents-tool)).

## Claude Code

| Common definition | In Claude Code |
|---|---|
| `AGENTS.md` | The root `CLAUDE.md` imports `@AGENTS.md` and `@.agents/rules/git.md` |
| Skills | Copied into `.claude/skills/<name>/`. `disable-model-invocation` and `argument-hint` from `claude` in `.agents/settings.json` are added to the frontmatter |
| Agents | Generated as `.claude/agents/<name>.md`, with `tools` added and a "Rules" section built from `metadata.rules` |
| Rules | Rules with `paths` are copied into `.claude/rules/` and loaded when files under those paths are handled |
| Running with `run_agent.py` | `claude -p --agent <name>` with `--permission-mode dontAsk`. Only commands in `permissions.allow` of `.claude/settings.json` run; other commands are denied, and the agent reports them |

- The files you edit yourself are `CLAUDE.md` and `.claude/settings.json`. The sync script never touches them.

`.claude/settings.json` contains only permissions that are useful in any project.

| Kind | Command | Why |
|---|---|---|
| deny (blocked) | Reading `.env` | Keeps secrets out of conversations and PRs |
| allow (no prompt) | `gh project list`, `view`, `field-list`, `item-list`, `item-add`, `gh auth status`, `git push` | Adds issues and PRs to the Project right away. `git push` without arguments is what `orchestrate` runs after removing a spec folder |
| allow (no prompt) | `python3 .agents/scripts/sync.py` | Runs sync right away |
| allow (no prompt) | `python3 .agents/scripts/run_agent.py` | Runs agents set to another tool right away |

- deny applies before allow, and an allow in another settings file cannot lift it.
- deny blocks the usual forms of a command. It is not a security boundary against every workaround, such as wrapping a command in a script.
- Claude Code ignores `permissions.allow` of a folder you have not trusted yet. Run Claude Code in the repository once and accept the trust dialog.
- Project-only permissions, such as the use-case test command or dangerous cleanup commands, are added in the project ([chapter 12](12-extending.md#i-want-to-add-project-rules)).

### Protecting stage and main

Protect `stage` and `main` yourself on GitHub with branch protection or rulesets.

## OpenAI Codex

| Common definition | In Codex |
|---|---|
| `AGENTS.md` | Read directly. `AGENTS.md` files from the repository root down to the current folder are concatenated (32 KiB by default) |
| Skills | Reads `.agents/skills/` directly. Nothing is copied |
| Blocking automatic invocation | For each skill under `codex` > `skills` in `.agents/settings.json`, `.agents/skills/<name>/agents/openai.yaml` is generated |
| Agents | Generated as `.codex/agents/<name>.toml` with `name`, `description` and `developer_instructions` (the body plus a "Rules" section built from `metadata.rules`) |
| Rules | Skills read the rules in their `metadata.rules`. Agents read the rules listed in their "Rules" section |
| Running with `run_agent.py` | `codex exec` with the agent definition and its input as the prompt. The sandbox is `workspace-write` with network access, so the agent can change files in the repository and run `git push` and `gh` |

- `agents/openai.yaml` sits inside the common skill folder but is a Codex-only file, because Codex reads only that location. It is never copied to other tools and is managed as a generated file.

## Gemini CLI

| Common definition | In Gemini CLI |
|---|---|
| `AGENTS.md` | `.gemini/settings.json` is your file. Sync only makes sure `context.fileName` includes `AGENTS.md` |
| Skills | Reads `.agents/skills/` directly (an alias of `.gemini/skills/`). Nothing is copied |
| Agents | Generated as `.gemini/agents/<name>.md`, with fields from `gemini` > `agents` in `.agents/settings.json` (`tools`, `temperature`, etc.) and a "Rules" section built from `metadata.rules` |
| Rules | Skills read the rules in their `metadata.rules`. Agents read the rules listed in their "Rules" section |
| Running with `run_agent.py` | `gemini -p` with the agent definition and its input as the prompt. Permissions follow the Gemini CLI settings |

How sync handles `.gemini/settings.json`:

| Situation | What sync does |
|---|---|
| The file does not exist | Creates it with `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}`. `GEMINI.md` is Gemini CLI's default context file, so it keeps working |
| `context.fileName` is missing | Adds `["AGENTS.md", "GEMINI.md"]` and keeps every other setting, such as MCP servers and models |
| `context.fileName` does not include `AGENTS.md` | Appends `AGENTS.md` after your entries |
| `AGENTS.md` is already included | Changes nothing |
| The file has comments, cannot be parsed, or has an unexpected type | Changes nothing, reports a conflict and shows what to add by hand |

- Sync rewrites the file as JSON with 2-space indentation when it adds the setting.

---

Previous: [09. What are the common rules?](09-rules.md) · Next: [11. How do I sync the settings?](11-sync.md)
