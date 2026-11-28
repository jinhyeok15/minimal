---
name: write-docs
description: Handles changes to README, docs and agent definitions (AGENTS.md; rules, skills, agents and workflows in .agents; per-tool settings; adapters; scripts). Discusses and confirms the scope and content of the change with the maintainer, then applies it on a docs/<work> branch created from dev and opens a PR. Use when the maintainer asks to change docs, change rules or workflows, or change skills or agents.
metadata:
  rules: "git.md github.md"
---

# Docs and rules changes

Changes README, `docs/` and agent definitions (the docs and rules change targets of `git.md`). These files are never mixed into work branches and are changed only with this skill.

When you start, read the rules (in `.agents/rules/`) listed in `metadata.rules` of this skill's frontmatter (`.agents/skills/write-docs/SKILL.md`). If no rules are listed or a listed file does not exist, follow only the procedure in this document.

## 1. Discuss and confirm

- Read the current files relevant to the request, and present the files to change and their content.
- When options diverge, present only the options and their trade-offs; do not conclude. The maintainer decides.
- Do not change files or create branches before the maintainer confirms.

## 2. Branch

If the current branch has leftover changes, tell the maintainer before switching branches.

```bash
git switch dev && git pull --ff-only
git switch -c docs/<work>
```

`<work>` is a kebab-case name describing the change. When continuing on a `docs/<work>` branch already created, also do the check before working of the rules first, and continue only if its PR is open.

## 3. Apply

- Change only what was confirmed.
- When writing README and docs, follow `.agents/rules/docs.md` if it exists. It is the documentation rule of the boilerplate repository and includes applying changes to every supported language together. In a project without this file, follow the format of the existing documents.
- Change only the sources of agent definitions. The sources are `.agents/`, `AGENTS.md`, the hand-written per-tool files (`CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/`, `.gemini/settings.json`), `adapters/` and `scripts/`. Never edit generated files (the paths listed in the common definitions section of `AGENTS.md`) directly.
- When you change a source, also change the places that summarize or point to its content.
  - The list of rules in `.agents/rules/index.md`, and `metadata.rules` of the skills and agents that read those rules
  - Chapters of docs that explain that content (the rules, skills and agents, and tools chapters, etc.)
  - Places where other skills, agents or workflows refer to its name or section
- After changing sources, regenerate the generated files.

  ```bash
  python3 scripts/sync.py
  ```

## 4. Check

```bash
python3 scripts/validate.py
python3 scripts/check_docs.py   # only in a repository that has this file (the boilerplate)
```

- `validate.py` checks the format of common definitions, `metadata.rules` and the list of rules, relative links inside definitions, the number of characters of rules injected into agents, and the syntax of generated files and their match with the sources.
- `check_docs.py` checks links in README and docs, document pairs per language, and language switch links.
- Check with `grep` that nothing still refers to deleted or renamed files, sections or skills.

## 5. Commit and PR

Commit as the rules say and open a PR to dev. Match the `<type>` of the commit and the PR title to what changed, by the docs and rules change criteria of the rules. Put the sources and the regenerated files in the same commit.

```bash
git push -u origin docs/<work>
gh pr create --base dev --title "<type>: <summary>" --body-file <body file>
```

In the PR body, write what changed, what was confirmed in the discussion, and the check results.

## 6. Report

Report briefly the PR URL and the list of changed files.
