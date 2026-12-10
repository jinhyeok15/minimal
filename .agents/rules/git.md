# Git rules

Apply to branches and commits. For GitHub work such as PRs, issues, reviews and comments, also follow `github.md`.

## Check before working

Before changing files or committing or pushing, always check where you are and the current state. Do not assume the state you checked earlier in the conversation.

1. Fetch the remote state with `git fetch`.
2. Check the current branch, the difference from the remote and uncommitted changes with `git branch --show-current` and `git status -sb`.
3. If there is a branch you intend to continue, check that its PR is still open (`github.md`, check before working). If it was merged or closed, create a new branch from the latest dev.
4. If the current branch is `docs/<work>` and you are not working through the `write-docs` skill, treat it as a problem: stop, run `write-docs`, and continue inside it. This applies even when the work started as a question or continues an existing branch.

## Base branches

| Branch | Purpose | Who merges |
|---|---|---|
| `main` | Release baseline | Maintainer |
| `stage` | QA baseline. Merged from dev; merged into main after passing QA. The project decides how to run QA | Maintainer |
| `dev` | Integration baseline. The branch origin and PR target of every work branch | Maintainer |

Changes flow dev → stage → main.

## Work branches

| Branch | Purpose |
|---|---|
| `spec/<work>` | Writing the spec |
| `<type>/<work>` | Implementation. `<type>`: `feat` `fix` `refactor` `perf` `chore` `docs` `test` |

- `<work>` is kebab-case and is always the same in the spec branch, the work branch and the spec folder.
  - Example: `spec/user-login`, `feat/user-login`, `specs/2026-11-13_user-login/`
- Stacked work, which must continue earlier work, gets a two-digit number in front of `<work>`.
  - Example: `spec/01-user-login`, `spec/02-user-logout`
- Stacked work branches from the previous number's branch, and its PR targets the previous number's branch too (GitHub's stacked PR). This applies to both spec branches and work branches.

  ```text
  Branching: dev → 01 → 02 → 03
  PRs:       dev ← 01, 01 ← 02, 02 ← 03
  ```

- If a fix from a review changes files of a PR in the middle of a stack and may conflict with later-numbered branches, do not change that PR directly; make it a follow-up spec with the next number. The spec branch branches from dev like any other spec and opens its PR to dev; only the work branch branches from the last work branch of the stack and is stacked on top of it.

  ```text
  Example: a fix from the review of 01 overlaps 02–14
  Spec: dev → spec/15-<work>, PR: dev ← spec/15
  Work: feat/14 → <type>/15-<work>, PR: feat/14 ← 15
  ```

## Docs and rules changes

Never mix the files below into work branches. Apply them on a `docs/<work>` branch created from dev, after discussing them with the maintainer through the `write-docs` skill, and open a PR to dev.

- README, `.agents/docs/`
- Agent definitions: `AGENTS.md`, `CLAUDE.md`, `.agents/` (including `.agents/adapters/` and `.agents/scripts/`), `.claude/`, `.codex/`, `.gemini/`

The branch name is always `docs/<work>`. Match the commit `<type>` to what changed: `docs` for the text of documents and agent definitions, and one of `fix`, `feat`, `refactor`, `chore` for code in `.agents/adapters/` and `.agents/scripts/`.

## Commits

- A commit is a change that cannot be split further while keeping the build and features working.
- Always name paths in `git add`. Never use `git add .` or `git add -A`.
- Message format: `<type>(<scope>): <summary>`. `<type>` is one of the `<type>` list of work branches.
