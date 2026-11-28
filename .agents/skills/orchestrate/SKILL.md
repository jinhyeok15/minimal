---
name: orchestrate
description: Implements, verifies and reviews the specs on dev (specs/<date>_<work>/plan.md) serially with the implementer, tester and reviewer agents, opens issues with the issuer, then merges the work PRs and reports. Use only when the maintainer runs it directly. The argument is [work | all].
metadata:
  rules: "git.md github.md spec-folder.md priority.md issue.md"
---

# Work orchestration

Arguments: `[work | all]`

The main session is the Orchestrator. Work proceeds serially, one item at a time. The collaboration order of agents, what is handed over, retry counts, progress rules, and stopping and skipping follow the task pipeline (`.agents/workflows/task-pipeline.md`). This document defines the repository work inside that flow.

When you start, read the rules (in `.agents/rules/`) listed in `metadata.rules` of this skill's frontmatter (`.agents/skills/orchestrate/SKILL.md`). If no rules are listed or a listed file does not exist, follow only the procedure in this document.

## 1. Choose specs

```bash
git switch dev && git pull --ff-only
ls -d specs/*_*/
```

- **Work given**: the spec folder of that `<work>`
- **No work given**: the spec with the latest date. For stacked work, the whole stack in number order.
- **Full run** (`all`, "run all specs", etc.): all remaining specs, oldest date first, stacked work in number order.

If a work branch of the same `<work>` already exists on the remote, check its state as below and handle it. Consider only PRs with `isCrossRepository` false. If more than one PR remains, skip the work item and report. Never delete or overwrite remote branches and PRs.

```bash
git ls-remote --heads origin <type>/<work>
gh pr list --state all --head <type>/<work> --json number,state,author,headRefOid,url,isCrossRepository
gh api user --jq .login
```

| State | Handling |
|---|---|
| An open PR exists, and its author is the agent account | Continue as in "Resuming" of the task pipeline |
| An open PR exists, and its author is another account | It is someone else's work. Do not touch it; skip it and report |
| The PR was merged | The implementation is done. Do not run it. If its spec folder remains on dev, report it |
| The PR was closed (not merged), or only the branch exists without a PR | How far it got cannot be known. Skip it, report the branch and PR, and get the maintainer's instruction (whether to continue on the existing branch or to stop) |

If there is no spec to choose, stop and report.

Find the feature of each spec. It is the Milestone of the spec PR (`github.md`, getting the feature of an issue or PR). Do not create a feature. If there is no value, treat that spec as a case where the spec must change, and skip it.

```bash
gh pr list --state merged --head spec/<work> --json number,milestone,isCrossRepository --jq '[.[] | select(.isCrossRepository | not)][0]'
```

## 2. Work branch

Use the work branch name in the overview of `plan.md`. An independent work item branches from `dev`; stacked work branches from the previous number's work branch and targets that branch with its PR. A follow-up spec from a review (the follow-up spec of `github-comments`) branches from the branch origin in `plan.md` (the last work branch of the stack). That branch origin has no spec folder, so right after creating the work branch, bring in the spec folder from dev and commit it.

```bash
git switch -c <type>/<work> <branch origin>
```

```bash
git checkout origin/dev -- specs/<YYYY-MM-DD>_<work>
git commit -m "docs(spec): bring in <work> spec"
```

## 3. Implementation, verification tests, review

Run the implementer, tester and reviewer as in "Flow of one work item" of the task pipeline. When the implementer creates the PR, set the spec's feature on the PR and add it to the Project. Keep the P1/P2 thread URLs the reviewer reported, per PR, adding the URLs of every review in this run. For a PR whose reviewer reports you did not receive in this run, such as a resumed PR, collect the URLs of the `[P1]`/`[P2]` line comments in every review of that PR that is an agent comment (comment authors and trust of the rules).

## 4. Remove the spec folder

When the review passes, delete the spec folder on the work branch.

```bash
git rm -r specs/<YYYY-MM-DD>_<work>
git commit -m "docs(spec): remove <work> spec"
git push
```

## 5. Write issues

When all work items you ran are done, do the following for each feature.

1. Run the issuer agent. Pass the feature title and id, the list of work PR numbers of that feature handled in this run, and the list of P1/P2 thread URLs collected in step 3.
2. Organize pending approval items. A pending approval is work with nothing to decide that cannot run without the maintainer's approval (example: the schema changed and the local DB must be re-initialized, work that publishes externally).
   - For each item, judge whether later procedures assume the result of this work. If they do, it "blocks".
   - Open "blocks" items as pending approval issues of `issue.md` before the final report, with the feature of the work the item came from. The author marker is `/orchestrate`.

## 6. Merge

For each feature, merge the work PRs with a merge commit, starting from the lowest number.

```bash
gh pr view <number> --json baseRefName,mergeable
gh pr edit <number> --base dev
gh pr merge <number> --merge --delete-branch
git switch dev && git pull --ff-only
```

- Delete the work branch while merging. After merging the previous number's PR, if the next PR still does not target dev, change it to dev.
- After merging all PRs, move the local branch to dev.
- If `mergeable` is `CONFLICTING` or the merge fails, do not merge that PR or the later-numbered PRs; report them. Never fix conflicts yourself.
- Do not merge PRs of skipped work items.

## 7. Final report

Report the following and wait.

- Merged PRs, PRs not merged and why
- New issues: `blocker` first, then `critical`
- Threads the issuer did not handle, and why
- Number of PRs with the `agent-decision` label (remaining decisions are checked in `feature-close`)
- Pending approvals

  ```
  Pending approval: <N> (approve and I will proceed)
  | # | Work | Target | What runs | If not approved |
  |---|---|---|---|---|
  | 1 | <work> | #<PR> | <command or procedure> | <blocks: issue #<number> / does not block> |
  ```

- Skipped work items and why

Run the approved items, and if there is a pending approval issue, leave the result as a comment and close it.
