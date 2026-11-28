**English** | [한국어](../ko/10-platforms.md)

# 10. How does each tool behave?

Three tools are supported: Claude Code, OpenAI Codex and Gemini CLI. All three use `AGENTS.md` and `.agents/` as the common source, and each tool's native settings are kept as a compatibility layer (`.claude/`, `.codex/`, `.gemini/`). The generated files of each layer are produced by the code in `adapters/<tool>/`.

## Verification results

These results were checked on 2026-11-28. Each item has one of five states.

| State | Meaning |
|---|---|
| Verified | Observed with the real CLI |
| Documented | The official documentation describes it. Not run here |
| Partial | Works, but only part of what the name suggests |
| Unsupported | The tool has no such feature, or this boilerplate does not use it |
| Unverified | Not checked, or sources disagree |

Claude Code was checked with Claude Code 2.1.140. Codex and Gemini CLI were not installed, so nothing was run for them.

| Item | Claude Code | Codex | Gemini CLI |
|---|---|---|---|
| Reads `AGENTS.md` | Verified (`@AGENTS.md` in `CLAUDE.md`) | Documented | Documented (`context.fileName`) |
| Agent registration | Verified (`.claude/agents/`) | Documented (`.codex/agents/*.toml`) | Unverified. Documented in `.gemini/agents/`, but sources disagree on whether `experimental.enableAgents` must be set |
| Skill discovery | Verified (`.claude/skills/`) | Documented (`.agents/skills/`) | Documented (`.agents/skills/`) |
| Blocking automatic invocation | Verified (`disable-model-invocation`) | Documented (`agents/openai.yaml`) | Unsupported (no documented setting) |
| Rules for agents | Partial. The hook script output was verified locally; the injection during a real agent start was not observed | Documented. The generated agent file lists the rules to read | Documented. The generated agent file lists the rules to read |
| Tool restrictions | Partial. `tools` removes the file-edit tools from the reviewer, tester and issuer, but `Bash` stays | Unsupported (see below) | Unsupported. `tools` exists, but this boilerplate does not set it |
| Delegating work to agents | Documented | Documented | Unverified |
| Reusing the same agent for a fix request | Unverified | Unverified | Unverified |
| Results and failures | Defined by the workflow only (the agent's last reply) | Defined by the workflow only | Defined by the workflow only |
| Generated file sync | Verified | Verified (files are generated and TOML parses) | Verified (files are generated) |

- The task pipeline (`.agents/workflows/task-pipeline.md`) works the same in any tool that can run subagents. If a tool cannot reuse a finished agent, the Orchestrator starts a new implementer and passes the PR number and what to fix.
- Agents of different tools working together (for example, a Codex reviewer for a Claude Code implementer) is not implemented.

## Claude Code

| Common definition | In Claude Code |
|---|---|
| `AGENTS.md` | The root `CLAUDE.md` imports `@AGENTS.md` and `@.agents/rules/git.md` |
| Skills | Copied into `.claude/skills/<name>/`. `disable-model-invocation` and `argument-hint` from `mapping.json` are added to the frontmatter |
| Agents | Generated as `.claude/agents/<name>.md`, with `tools` and `model` added and a "Rules" section built from `metadata.rules` |
| Rules | Rules with `paths` are copied into `.claude/rules/` and loaded when files under those paths are handled |
| Agents' rules | When an agent starts, `.claude/hooks/inject-rules.py` reads `metadata.rules` of that agent's definition and injects the rules |

- From Claude Code 2.1.277, `AGENTS.md` is read directly when there is no `CLAUDE.md`, according to the official docs. This was not run here. This boilerplate keeps `CLAUDE.md` so older versions behave the same.
- Content injected by one hook is cut after 10,000 characters. `inject-rules.py` injects up to 9,500 characters and lists the remaining rules by path so the agent reads them itself. The implementer, reviewer and issuer currently get part of their rules by path. The validation script reports this as a note.
- If an agent definition cannot be parsed, the hook prints the reason and exits with code 1. Claude Code shows it as a hook error, and the agent still starts.
- The files you edit yourself are `CLAUDE.md`, `.claude/settings.json` and `.claude/hooks/`. The sync script never touches them.

`.claude/settings.json` contains only permissions that are useful in any project.

| Kind | Command | Why |
|---|---|---|
| deny (blocked) | Reading `.env` | Keeps secrets out of conversations and PRs |
| allow (no prompt) | `gh project list`, `view`, `field-list`, `item-list`, `item-add`, `gh auth status`, `git push` | Adds issues and PRs to the Project right away. `git push` without arguments is what `orchestrate` runs after removing a spec folder |
| allow (no prompt) | `python3 scripts/sync.py`, `--check`, `python3 scripts/validate.py` | Runs sync and validation right away |

- deny applies before allow, and an allow in another settings file cannot lift it.
- deny blocks the usual forms of a command. It is not a security boundary against every workaround, such as wrapping a command in a script.
- Project-only permissions, such as the verification test command or dangerous cleanup commands, are added in the project ([chapter 12](12-extending.md#i-want-to-add-project-rules)).

### What is enforced and what is only instructed

| Constraint | How it is kept |
|---|---|
| The reviewer, tester and issuer do not edit files | Partly enforced: `tools` gives them no Write or Edit tool. They still have `Bash`, so a shell command could change files. The rest is kept by instructions |
| Agents do not commit, push, merge or approve except where allowed | Instructions only. GitHub itself does not let a PR's author approve that PR |
| Merges into `main` | Protect it with GitHub branch protection or rulesets. You set these on GitHub; the AI never changes repository security settings |

## OpenAI Codex

| Common definition | In Codex |
|---|---|
| `AGENTS.md` | Read directly. `AGENTS.md` files from the repository root down to the current folder are concatenated (32 KiB by default) |
| Skills | Reads `.agents/skills/` directly. Nothing is copied |
| Blocking automatic invocation | For each skill under `skills` in `mapping.json`, `.agents/skills/<name>/agents/openai.yaml` is generated |
| Agents | Generated as `.codex/agents/<name>.toml` with `name`, `description` and `developer_instructions` (the body plus a "Rules" section built from `metadata.rules`), plus `model` and `model_reasoning_effort` when set in `mapping.json` |
| Rules | Skills read the rules in their `metadata.rules`. Agents read the rules listed in their "Rules" section |

- `agents/openai.yaml` sits inside the common skill folder but is a Codex-only file, because Codex reads only that location. It is never copied to other tools and is managed as a generated file.
- The Codex docs list `sandbox_mode` as a field of agent files. This boilerplate does not set it: a `read-only` sandbox would also block the `gh` commands and test runs these agents need, and one report says the field has no effect from Codex CLI 0.149. Whether it works was not checked.
- Codex also has hooks, but this boilerplate does not use them. Agents read their rules themselves, so they get the same rules without hooks.

## Gemini CLI

| Common definition | In Gemini CLI |
|---|---|
| `AGENTS.md` | `.gemini/settings.json` is your file. Sync only makes sure `context.fileName` includes `AGENTS.md` |
| Skills | Reads `.agents/skills/` directly (an alias of `.gemini/skills/`). Nothing is copied |
| Agents | Generated as `.gemini/agents/<name>.md`, with fields from `agents` in `mapping.json` (`tools`, `model`, etc.) and a "Rules" section built from `metadata.rules` |
| Rules | Skills read the rules in their `metadata.rules`. Agents read the rules listed in their "Rules" section |

How sync handles `.gemini/settings.json`:

| Situation | What sync does |
|---|---|
| The file does not exist | Creates it with `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}`. `GEMINI.md` is Gemini CLI's default context file, so it keeps working |
| `context.fileName` is missing | Adds `["AGENTS.md", "GEMINI.md"]` and keeps every other setting, such as MCP servers and models |
| `context.fileName` does not include `AGENTS.md` | Appends `AGENTS.md` after your entries |
| `AGENTS.md` is already included | Changes nothing |
| The file has comments, cannot be parsed, or has an unexpected type | Changes nothing, reports a conflict and shows what to add by hand |

- Sync rewrites the file as JSON with 2-space indentation when it adds the setting.
- The Gemini CLI docs describe no per-skill setting that blocks automatic invocation and no hook at agent start. Skills that change the repository rely on their descriptions and the constraints in `AGENTS.md`.
- The Gemini CLI docs note that for unpaid tier and Google One users, Gemini CLI was replaced by Antigravity CLI on 2026-06-18. This boilerplate has not checked Antigravity CLI.

## Tools planned for later

Cursor, GitHub Copilot and OpenCode are not supported yet. Adapters and settings will be added when they are actually supported ([chapter 12](12-extending.md#i-want-to-add-a-new-tool)). What the official docs say:

| Tool | According to the docs | Check when adding |
|---|---|---|
| Cursor | Reads `AGENTS.md` and `.agents/skills/`. Also reads `.claude/skills/` | Behaviour when the same skill exists in both `.agents/skills/` and `.claude/skills/` |
| GitHub Copilot | Some Copilot environments support `AGENTS.md` | Which environments, and where settings go in `.github/` |
| OpenCode | Reads `AGENTS.md`, `.agents/skills/` and `.claude/skills/`. Agents go in `.opencode/agents/` | Precedence when skill names collide |

---

Previous: [09. What are the common rules?](09-rules.md) · Next: [11. How do I sync the settings?](11-sync.md)
