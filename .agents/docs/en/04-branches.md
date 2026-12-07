**English** | [한국어](../ko/04-branches.md)

# 04. What is the branch strategy?

Each work item uses two branches: a `spec/<work>` branch for writing the spec and a `<type>/<work>` branch for implementing it. The AI creates branches and opens work PRs; you merge them. Still, knowing these rules helps you read the issues and PRs the AI opens. The originals are [.agents/rules/git.md](../../rules/git.md) for branches and commits, and [.agents/rules/github.md](../../rules/github.md) for PRs.

## Base branches

| Branch | Purpose | Who merges |
|---|---|---|
| `main` | Release baseline | You |
| `stage` | QA baseline. Merged from `dev`, and merged into `main` after passing QA. The project decides how to run QA | You |
| `dev` | Integration baseline. Every work branch starts here | You |

Changes flow `dev` → `stage` → `main`.

## Branch names

| Branch | Purpose | Example |
|---|---|---|
| `spec/<work>` | Writing the spec | `spec/user-login` |
| `<type>/<work>` | Implementation | `feat/user-login` |

- `<type>` is one of `feat` `fix` `refactor` `perf` `chore` `docs` `test`.
- `<work>` is always the same in the spec branch, the work branch and the spec folder (`specs/<date>_<work>/`).
- Every branch starts from `dev` and merges into `dev`. Only work that continues earlier work (stacked work) is an exception.

## When changing docs and rules

README, `.agents/docs/` and the agent definitions (`AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/`, `.codex/`, `.gemini/`, `.agents/adapters/`, `.agents/scripts/`) are never changed on work branches. Mixed into a work PR, such changes are hard to find.

- Requests such as "fix the README" or "I want to change this rule" run the `write-docs` skill.
- The AI proposes the change and, once confirmed, creates a `docs/<work>` branch from `dev`, applies it and opens a PR.
- The implementer never changes these files.
- The commit type matches what changed: `docs` for documents and agent definitions, and `fix`, `feat`, `refactor` or `chore` for code in `.agents/adapters/` and `.agents/scripts/`.

## Stacked work and numbers

Work that depends on the result of earlier work gets a two-digit number in front of the branch name. A numbered branch starts from the previous number's branch, and its PR targets that branch too. GitHub calls this a stacked PR.

```text
Branching: dev → 01 → 02 → 03
PRs:       dev ← 01, 01 ← 02, 02 ← 03
```

- Example: `spec/01-user-login`, `spec/02-user-logout`
- Merge work PRs in order, starting from the lowest number. After merging 01, change the target of the PR of 02 to `dev`, then merge 02. The `orchestrate` report lists the merge order and each target branch.

## When a review fix overlaps later numbers

Changing a PR in the middle of a stack can conflict with the branches after it. So such a fix does not change that PR; it becomes a new work item with the next number (a follow-up spec).

```text
Example: a fix from the review of 01 overlaps 02–14
Spec: dev → spec/15-<work>, PR: dev ← spec/15
Work: feat/14 → <type>/15-<work>, PR: feat/14 ← 15
```

- The follow-up spec PR targets `dev`, like any other spec.
- Only the implementation is stacked on top of the last branch of the stack.
- `github-comments` decides whether a fix overlaps and creates the follow-up spec ([chapter 06](06-review-issues.md)).

## Commit and PR titles

- A commit is a change that cannot be split further while keeping the build and features working.
- A PR is the smallest bundle of commits that completes one meaningful change.
- Format: `<type>(<scope>): <summary>`. Example: `feat(auth): implement email login`
- The summary describes the actual change instead of repeating the branch's `<work>` name.

## Referring to other work

PRs, comments and commit messages never say "work item 37". Use PR numbers such as `#89` or commit SHAs so GitHub can link them. Inside repository files, use full URLs. The exact notation is in [the work reference section of github.md](../../rules/github.md#referring-to-work).

---

Previous: [03. How do I share work with AI?](03-how-we-work.md) · Next: [05. How do I build a new feature?](05-new-feature.md)
