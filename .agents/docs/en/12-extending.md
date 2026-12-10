**English** | [한국어](../ko/12-extending.md)

# 12. I want to add rules or tools

The agent documents of this project are split so they can grow with almost no change to the common definitions. Whatever you add, edit only the source, then run `python3 .agents/scripts/sync.py`. These are docs and rules changes, so make them with the `write-docs` skill on a `docs/<work>` branch ([chapter 04](04-branches.md#when-changing-docs-and-rules)).

## I want to add project rules

The implementer needs an implementation order and the tester needs a use-case test command in the rules before they can work. Both differ by project, so they are provided only as templates.

1. Copy the templates in [.agents/examples/project-rules/](../../examples/project-rules/) into `.agents/rules/`.
   - `workflow.md`: implementation order, self-checks, size of change
   - `use-case-test.md`: the use-case test command and writing rules
   - `code-design.md`: code design rules (interfaces first, separated dependencies, layered cross-cutting features, etc.)
   - `infrastructure.md`: infrastructure as code and traceable deployment
2. Replace the `<...>` placeholders for your project. You can add more rules, such as code rules or specification rules.
3. Add a row for each rule to the rules table of [.agents/rules/index.md](../../rules/index.md) with the scope `Project`.
4. Add the rule names to `metadata.rules` of the definitions that need them.
   - `.agents/agents/implementer.md`: the implementation order, code design, infrastructure and code/test rules
   - `.agents/agents/reviewer.md`: code design, infrastructure and code/test rules
   - `.agents/agents/tester.md`: the use-case test rule
   - A skill that needs a rule: its `SKILL.md`

   ```yaml
   metadata:
     rules: "git.md github.md spec-folder.md workflow.md"
   ```
5. To load a rule automatically when files under certain paths are handled, put `paths` at the top of the rule. In Claude Code it is copied into `.claude/rules/` and loaded for those paths. Codex and Gemini CLI do not use `paths`, so rules that are essential also go in `metadata.rules` (step 4).

```markdown
---
paths:
  - "src/**"
---
```

Also add the use-case test command to the tool's permission settings so the tester runs it without a prompt. For Claude Code, add it to `permissions.allow` in `.claude/settings.json`. Add dangerous commands (deleting data, connecting to a database directly, etc.) to `permissions.deny`.

## I want to add a project skill

Work needed only by one project, such as starting the local environment or loading data, belongs in a project skill. [.agents/examples/project-skills/project-ops/SKILL.md](../../examples/project-skills/project-ops/SKILL.md) is a template that sorts actions into three levels (read, normal, dangerous) to decide whether to run them.

1. Copy the template into `.agents/skills/project-ops/`, fill in the situation table, and list the rules it reads in `metadata.rules`.
2. Put one supporting file per situation in `references/`. Keep `SKILL.md` at most 500 lines.
3. If the skill changes the repository, block automatic invocation under `claude` > `skills` and `codex` > `skills` in `.agents/settings.json`.

## I want to add a common skill or agent

| Add | Source | Also edit |
|---|---|---|
| Skill | `.agents/skills/<name>/SKILL.md`. `name` equals the folder name and uses only lowercase letters, digits and `-`. List its rules in `metadata.rules` | The tool sections of `.agents/settings.json` if needed |
| Agent | `.agents/agents/<name>.md`. Frontmatter has only `name`, `description` and `metadata.rules` | Tool restrictions go under `claude` > `agents` in `.agents/settings.json` |
| Workflow | `.agents/workflows/<name>.md` | The skill that runs the flow |

- Common definitions never contain tool-only values (tool names, models, substitution syntax such as `$ARGUMENTS`).
- Describe a skill's arguments in prose in its body. Claude Code appends the received arguments as `ARGUMENTS: <value>`.
- To point to other files from a skill, use a path relative to the skill folder (`references/pr.md`) or to the repository root (`.agents/workflows/task-pipeline.md`). Relative links that leave the skill folder break once the skill is copied for Claude Code.

## I want to add a new tool

One tool is one adapter. The common definitions do not change.

1. Create `.agents/adapters/<name>/adapter.py` defining these three things.

   ```python
   NAME = "<name>"                         # same as the folder name
   MANIFEST = ".<name>/.sync-manifest.json"

   def generate(repo):                     # adapters.base.Repo
       return {"<repo-relative path>": b"<content>"}
   ```

   - `generate` writes no files; it only returns the paths and contents to create. The same input always gives the same result.
   - `repo.agents`, `repo.skills` and `repo.rules` hold the common definitions. Use the functions in `.agents/adapters/base.py` to read and write frontmatter.
   - Tool-only values go under `<name>` in `.agents/settings.json`. Read them with `adapters.base.tool_settings(<adapter folder>)`.
   - Use `adapters.base.with_preamble(agent)` for agent bodies, so the generated file lists the agent's rules.
   - To run agents with the tool, also define `EXECUTABLE` (the CLI command), `RUN_KEYS` (the run keys it accepts besides `tool`, such as `model`) and `run(task)`, which runs one agent and returns its last reply. `.agents/adapters/codex/adapter.py` is an example.
   - If the tool needs one setting inside a file the user owns, do not generate the whole file. Define `MERGED` (the paths) and `merge(rel, current)`, which returns the merged content or a problem that tells the user what to add by hand. `.gemini/settings.json` in `.agents/adapters/gemini/adapter.py` is an example.
2. Run `python3 .agents/scripts/sync.py`. `sync.py` finds and runs every `.agents/adapters/*/adapter.py`. It handles writing files, the manifest and protecting your files.
3. Do not generate what the tool reads natively. For example, if the tool reads `.agents/skills/` directly, do not copy the skills.
4. Check with the tool's CLI that it actually reads the files, then add a section for the tool to [chapter 10](10-platforms.md).

## I want to choose each agent's tool

Each agent can run with a different tool, model and effort. Effort is how much a model reasons before it answers. For example, the Orchestrator runs in Claude Code, the reviewer runs in Codex with `gpt-6.2-astra`, and the other agents run in Claude Code. You set this under `run` in `.agents/settings.json`.

The Orchestrator runs an agent set to its own tool as a subagent, as before. It runs an agent set to another tool with `.agents/scripts/run_agent.py`. The script runs the agent once with that tool's CLI and returns the agent's last reply to the Orchestrator.

1. Install the CLI of every tool you use, and sign in. Run each CLI once in the repository folder.
2. Find the values to write. Copy each value exactly as the tool shows it.

   | Key | Where to find the values |
   |---|---|
   | `tool` | The folder names under `.agents/adapters/`: `claude`, `codex`, `gemini` |
   | `model` for Claude Code | Run `/model` in Claude Code and copy a name it shows, such as `opus` or `sonnet` |
   | `effort` for Claude Code | The values of `--effort` in `claude --help`: `low`, `medium`, `high`, `xhigh`, `max` |
   | `model` and `effort` for Codex | Run the command below. Each line shows a model name and the efforts that model accepts |
   | `model` for Gemini CLI | Run `/model` in Gemini CLI and copy a name it shows. Gemini CLI takes no `effort` |

   ```bash
   codex debug models | jq -r '.models[] | "\(.slug)\t\([.supported_reasoning_levels[]?.effort] | join(","))"'
   ```

3. Write the values under `run` in `.agents/settings.json`. `default` applies to every agent, and an entry under `agents` replaces it for that agent. If you leave out `model` or `effort`, the tool uses its own default.

   ```json
   "run": {
     "default": { "tool": "claude" },
     "agents": {
       "reviewer": { "tool": "codex", "model": "gpt-6.2-astra", "effort": "high" }
     }
   }
   ```

   - An agent set to a tool other than the one in `default` takes nothing from `default`. Write its `model` and `effort` in its own entry.
4. Check the settings.

   ```bash
   python3 .agents/scripts/run_agent.py --check
   python3 .agents/scripts/run_agent.py --show reviewer
   ```

   `--check` lists each tool in use and whether its CLI is installed. It also reports wrong settings, such as an unknown agent or a key the tool does not take. `--show` prints the tool, model and effort an agent runs with. A wrong model name is reported by the tool when the agent runs.
5. Give the agents the permissions they need in each tool. How each tool runs and what it allows are in [chapter 10](10-platforms.md). For example, an agent run in Claude Code with the script runs only the commands in `permissions.allow` of `.claude/settings.json`, so add the commit, `gh` and test commands the agent needs.
6. Run `/orchestrate` as before. The input the Orchestrator passes to the script is kept in `.runtime/`, which `.gitignore` excludes.

## I want to use it without GitHub

The common definitions, sync and validation do not need GitHub. The GitHub way of working is a separate layer you can remove ([chapter 02](02-architecture.md#common-core-and-the-github-workflow)).

1. Delete the GitHub skills: `feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close`, `github-setup`.
2. Delete the agents tester, reviewer and issuer, the workflows in `.agents/workflows/`, and the rules `github.md` and `issue.md`. Delete `priority.md` too if nothing else lists it.
3. Remove the deleted names from `index.md`, from the tool sections and `run` in `.agents/settings.json`, and from `metadata.rules` of the remaining definitions.
4. The implementer and `write-docs` open PRs with `gh`. Change that step, or delete them too.
5. Run `python3 .agents/scripts/sync.py`. Sync deletes the generated files of the removed definitions.

## I want to add a language

1. Add a row to the language table in [.agents/rules/docs.md](../../rules/docs.md).
2. Create `README.<code>.md` and `.agents/docs/<code>/`, and translate every document under the same file names.
3. Add the new language to the first line (language switch) of every document.

---

Previous: [11. How do I sync the settings?](11-sync.md) · Next: [Appendix. What do the terms mean?](glossary.md)
