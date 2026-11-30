**English** | [한국어](../ko/12-extending.md)

# 12. I want to add rules or tools

The agent documents of this project are split so they can grow with almost no change to the common definitions. Whatever you add, edit only the source, then run `python3 scripts/sync.py` and `python3 scripts/validate.py`. These are docs and rules changes, so make them with the `write-docs` skill on a `docs/<work>` branch ([chapter 04](04-branches.md#when-changing-docs-and-rules)).

## I want to add project rules

The implementer needs an implementation order and the tester needs a verification test command in the rules before they can work. Both differ by project, so they are provided only as templates.

1. Copy the templates in [examples/project-rules/](../../examples/project-rules/) into `.agents/rules/`.
   - `workflow.md`: implementation order, self-checks, size of change
   - `verification-test.md`: the verification test command and writing rules
2. Replace the `<...>` placeholders for your project. You can add more rules, such as code rules or specification rules.
3. Add a row for each rule to the rules table of [.agents/rules/index.md](../../.agents/rules/index.md) with the scope `Project`.
4. Add the rule names to `metadata.rules` of the definitions that need them.
   - `.agents/agents/implementer.md`: the implementation order and code/test rules
   - `.agents/agents/reviewer.md`: code/test rules
   - `.agents/agents/tester.md`: the verification test rule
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

Also add the verification test command to the tool's permission settings so the tester runs it without a prompt. For Claude Code, add it to `permissions.allow` in `.claude/settings.json`. Add dangerous commands (deleting data, connecting to a database directly, etc.) to `permissions.deny`.

## I want to add a project skill

Work needed only by one project, such as starting the local environment or loading data, belongs in a project skill. [examples/project-skills/project-ops/SKILL.md](../../examples/project-skills/project-ops/SKILL.md) is a template that sorts actions into three levels (read, normal, dangerous) to decide whether to run them.

1. Copy the template into `.agents/skills/project-ops/`, fill in the situation table, and list the rules it reads in `metadata.rules`.
2. Put one supporting file per situation in `references/`. Keep `SKILL.md` at most 500 lines.
3. If the skill changes the repository, block automatic invocation under `skills` in `adapters/claude/mapping.json` and `adapters/codex/mapping.json`.

## I want to add a common skill or agent

| Add | Source | Also edit |
|---|---|---|
| Skill | `.agents/skills/<name>/SKILL.md`. `name` equals the folder name and uses only lowercase letters, digits and `-`. List its rules in `metadata.rules` | `mapping.json` if needed |
| Agent | `.agents/agents/<name>.md`. Frontmatter has only `name`, `description` and `metadata.rules` | Tool restrictions go under `agents` in `mapping.json` |
| Workflow | `.agents/workflows/<name>.md` | The skill that runs the flow |

- Common definitions never contain tool-only values (tool names, models, substitution syntax such as `$ARGUMENTS`). The validation script rejects them.
- Describe a skill's arguments in prose in its body. Claude Code appends the received arguments as `ARGUMENTS: <value>`.
- To point to other files from a skill, use a path relative to the skill folder (`references/pr.md`) or to the repository root (`.agents/workflows/task-pipeline.md`). Relative links that leave the skill folder break once the skill is copied for Claude Code.

## I want to add a new tool

One tool is one adapter. The common definitions do not change.

1. Create `adapters/<name>/adapter.py` defining these three things.

   ```python
   NAME = "<name>"                         # same as the folder name
   MANIFEST = ".<name>/.sync-manifest.json"

   def generate(repo):                     # adapters.base.Repo
       return {"<repo-relative path>": b"<content>"}
   ```

   - `generate` writes no files; it only returns the paths and contents to create. The same input always gives the same result.
   - `repo.agents`, `repo.skills` and `repo.rules` hold the common definitions. Use the functions in `adapters/base.py` to read and write frontmatter.
   - Tool-only values go in `adapters/<name>/mapping.json`.
   - Use `adapters.base.with_preamble(agent)` for agent bodies, so the generated file lists the agent's rules.
   - If the tool needs one setting inside a file the user owns, do not generate the whole file. Define `MERGED` (the paths) and `merge(rel, current)`, which returns the merged content or a problem that tells the user what to add by hand. `.gemini/settings.json` in `adapters/gemini/adapter.py` is an example.
2. Run `python3 scripts/sync.py`. `sync.py` finds and runs every `adapters/*/adapter.py`. It handles writing files, the manifest and protecting your files.
3. Do not generate what the tool reads natively. For example, if the tool reads `.agents/skills/` directly, do not copy the skills.
4. Check with the tool's CLI that it actually reads the files, then add it to the verification table in [chapter 10](10-platforms.md). Never claim support for a feature you have not checked.

The responsibilities of an adapter:

| Responsibility | Now | Later |
|---|---|---|
| Configuration mapping | `mapping.json` | |
| Agent definition conversion | `generate()` | |
| Skill discovery compatibility | Uses the native path or copies | |
| CLI execution | Not implemented | The adapter calls the tool's CLI or SDK to delegate work to an agent |
| Result normalization | Not implemented | Converts run results into a common format |

## I want to extend orchestration

Today the main session acts as the Orchestrator and runs the implementer, tester, reviewer and issuer in turn through the tool's subagent feature. The flow is in [.agents/workflows/task-pipeline.md](../../.agents/workflows/task-pipeline.md).

- Workflows never fix a tool. For example, to run only the reviewer in another tool, implement the CLI execution responsibility in an adapter; the workflow's participant table only fixes what each participant receives and returns.
- If you need to keep run state, results or logs, put them in `.runtime/`, which `.gitignore` excludes.
- No scheduler, database, message queue or MCP server is included. Add them as options when you need them.

## I want to use it without GitHub

The common definitions, sync and validation do not need GitHub. The GitHub way of working is a separate layer you can remove ([chapter 02](02-architecture.md#common-core-and-the-github-workflow)).

1. Delete the GitHub skills: `feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close`, `github-setup`.
2. Delete the agents tester, reviewer and issuer, the workflows in `.agents/workflows/`, and the rules `github.md` and `issue.md`. Delete `priority.md` too if nothing else lists it.
3. Remove the deleted names from `index.md`, from `skills` and `agents` in `adapters/claude/mapping.json` and `adapters/codex/mapping.json`, and from `metadata.rules` of the remaining definitions.
4. The implementer and `write-docs` open PRs with `gh`. Change that step, or delete them too.
5. Run `python3 scripts/sync.py` and `python3 scripts/validate.py`. Sync deletes the generated files of the removed definitions, and validation reports any name you missed.

## I want to add a language

1. Add a row to the language table in [.agents/rules/docs.md](../../.agents/rules/docs.md).
2. Create `README.<code>.md` and `docs/<code>/`, and translate every document under the same file names.
3. Add the new language to the first line (language switch) of every document.
4. Add `"<code>": ("<language name>", "README.<code>.md", "docs/<code>")` to `LANGUAGES` in `scripts/check_docs.py`.
5. Run `python3 scripts/check_docs.py` to find missing translations and broken links.

---

Previous: [11. How do I sync the settings?](11-sync.md) · Next: [Appendix. What do the terms mean?](glossary.md)
