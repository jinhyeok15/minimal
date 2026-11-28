**English** | [한국어](../ko/10-platforms.md)

# 10. How does each tool behave?

Three tools are officially supported: Claude Code, OpenAI Codex and Gemini CLI. All three use `AGENTS.md` and `.agents/` as the common source, and each tool's native settings are kept as a compatibility layer (`.claude/`, `.codex/`, `.gemini/`). The generated files of each layer are produced by the code in `adapters/<tool>/`.

## Verification results

These results were checked on 2026-11-28. "Run locally" means the behaviour was observed with the real CLI; "Docs" means it was checked against official documentation only.

| Item | Claude Code | Codex | Gemini CLI |
|---|---|---|---|
| How checked | Run locally (Claude Code 2.1.140) | Docs. The CLI was not installed | Docs. The CLI was not installed |
| Reads `AGENTS.md` | Verified (`@AGENTS.md` in `CLAUDE.md`) | Docs: read directly | Docs: `context.fileName` |
| Skills | Verified (`.claude/skills/`) | Docs: `.agents/skills/` | Docs: `.agents/skills/` |
| Blocking automatic invocation | Verified (`disable-model-invocation`) | Docs: `agents/openai.yaml` | No documented way |
| Agents | Verified (`.claude/agents/`) | Docs: `.codex/agents/*.toml` | Docs: `.gemini/agents/*.md` |
| Agent tool restrictions | Verified (`tools`, `disallowedTools`) | Cannot be set in agent files (docs) | `tools` exists but this boilerplate does not use it |
| Injecting rules into agents | Verified (SubagentStart hook) | Agents read them themselves | Agents read them themselves |
| Generated file sync | Verified | Verified (file generation) | Verified (file generation) |

For all three tools, `scripts/validate.py` checks the format of the generated files and that repeated runs change nothing. Whether Codex and Gemini CLI actually read those files must be checked in an environment with their CLIs installed.

## Claude Code

| Common definition | In Claude Code |
|---|---|
| `AGENTS.md` | The root `CLAUDE.md` imports `@AGENTS.md` and `@.agents/rules/git.md` |
| Skills | Copied into `.claude/skills/<name>/`. `disable-model-invocation` and `argument-hint` from `mapping.json` are added to the frontmatter |
| Agents | Generated as `.claude/agents/<name>.md`, with `tools`, `disallowedTools` and `model` added |
| Rules | Rules with `paths` are copied into `.claude/rules/` and loaded when files under those paths are handled |
| Agents' rules | When an agent starts, `.claude/hooks/inject-rules.py` reads the "에이전트별 rules" (rules per agent) table in `index.md` and injects them |

- From Claude Code 2.1.277, `AGENTS.md` is read directly when there is no `CLAUDE.md`. This boilerplate keeps `CLAUDE.md` so older versions behave the same.
- Content injected by one hook is cut after 10,000 characters. `inject-rules.py` injects up to 9,500 characters and lists the remaining rules by path so the agent reads them itself. The validation script checks the length for each agent.
- The files you edit yourself are `CLAUDE.md`, `.claude/settings.json` and `.claude/hooks/`. The sync script never touches them.

`.claude/settings.json` contains only permissions that are useful in any project.

| Kind | Command | Why |
|---|---|---|
| deny (blocked) | Reading `.env` | Keeps secrets out of conversations and PRs |
| allow (no prompt) | `gh project list`, `view`, `field-list`, `item-list`, `item-add`, `gh auth status`, `git push` | Adds issues and PRs to the Project right away |
| allow (no prompt) | `python3 scripts/sync.py`, `--check`, `python3 scripts/validate.py` | Runs sync and validation right away |

- deny applies before allow, and an allow in another settings file cannot lift it.
- deny blocks the usual forms of a command. It is not a security boundary against every workaround, such as wrapping a command in a script.
- Project-only permissions, such as the verification test command or dangerous cleanup commands, are added in the project ([chapter 12](12-extending.md#i-want-to-add-project-rules)).

## OpenAI Codex

| Common definition | In Codex |
|---|---|
| `AGENTS.md` | Read directly. `AGENTS.md` files from the repository root down to the current folder are concatenated (32 KiB by default) |
| Skills | Reads `.agents/skills/` directly. Nothing is copied |
| Blocking automatic invocation | For each skill under `skills` in `mapping.json`, `.agents/skills/<name>/agents/openai.yaml` is generated |
| Agents | Generated as `.codex/agents/<name>.toml` with `name`, `description` and `developer_instructions`, plus `model` and `model_reasoning_effort` when set in `mapping.json` |
| Rules | Skills and agents read them via `index.md`, as their bodies instruct |

- `agents/openai.yaml` sits inside the common skill folder but is a Codex-only file, because Codex reads only that location. It is never copied to other tools and is managed as a generated file.
- According to the Codex docs, agent files cannot change permission settings such as `sandbox_mode`. The constraint that the reviewer, tester and issuer do not change files is kept only by the instructions in the agent bodies.
- Codex also has hooks, but this boilerplate does not use them. Agents read their rules themselves, so they get the same rules without hooks.

## Gemini CLI

| Common definition | In Gemini CLI |
|---|---|
| `AGENTS.md` | `context.fileName` in `.gemini/settings.json` is set to `["AGENTS.md"]` |
| Skills | Reads `.agents/skills/` directly (an alias of `.gemini/skills/`). Nothing is copied |
| Agents | Generated as `.gemini/agents/<name>.md`, with fields from `agents` in `mapping.json` (`tools`, `model`, etc.) |
| Rules | Skills and agents read them via `index.md`, as their bodies instruct |

- `.gemini/settings.json` is a generated file. To change Gemini CLI settings, edit `settings` in `adapters/gemini/mapping.json` and sync.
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
