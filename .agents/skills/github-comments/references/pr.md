# Handling PR comments

## 1. Collect comments

```bash
gh pr view <number> --json number,state,headRefName,baseRefName,url
gh api --paginate repos/<owner>/<repo>/issues/<number>/comments --jq '.[] | {id, user: .user.login, body, html_url, created_at}'
gh api --paginate repos/<owner>/<repo>/pulls/<number>/reviews --jq '.[] | {id, user: .user.login, body, html_url, submitted_at}'
```

Collect review threads with the review thread command of the rules (including author accounts).

What to handle is the following (maintainer comments by the criteria in "What to handle" of SKILL.md).

- Unresolved review threads that contain a maintainer comment with no agent reply after it. Ignore untrusted comments when deciding this, and report them as not handled
- The maintainer's PR comments and review bodies with no agent reply after them

## 2. Categorize

The common categories (question or request for explanation, decision needed, instruction that cannot be done) follow SKILL.md, and threads that are questions or requests for explanation are not resolved. The categories only for PRs are below.

| Category | Example | Handling |
|---|---|---|
| Fix instruction | "Change it to ~", "Make it ~" | Apply → push → reply → resolve |
| Fix instruction (stack conflict risk) | A fix to a branch in the middle of stacked PRs overlaps later-numbered branches | Follow-up spec of section 4 → reply. Do not resolve |

### Judging stack conflicts

Check whether later-numbered work branches also changed the files to fix.

```bash
gh pr list --state open --json number,headRefName,baseRefName
git diff --name-only <this PR's work branch>...<last work branch of the stack>
```

If they overlap, categorize it as "stack conflict risk". If this PR is the last of the stack, is independent work, or no files overlap, categorize it as "fix instruction". If it is not decided whether to apply it to other work of the same shape too, answer as "decision needed".

## 3. Apply fix instructions

1. Move to the PR's work branch and bring it up to date.
   ```bash
   git switch <headRefName> && git pull --ff-only
   ```
2. For a spec PR (`spec/*`), fix the spec documents and the specification as the rules say. Write what the review instructed under the decisions of `plan.md` as `(confirmed by maintainer)` and put the comment URL in the background.
3. For a work PR, also read the rules listed in `metadata.rules` of `.agents/agents/implementer.md`, and follow the procedure of `.agents/agents/implementer.md`. After fixing, run the self-checks and unit tests of the rules, and if code changed, run the verification tests again with the tester.
4. Commit and push as the rules say.

## 4. Follow-up spec (stack conflict risk)

Changing a PR in the middle of a stack directly conflicts with later-numbered branches, so turn the fix instruction into a new spec with the next number. Branch the spec work from dev, and stack only the implementation at the end of the stack. Do not write implementation code. The implementation is done with `/orchestrate` after the maintainer merges the spec PR.

- **Number**: the number of the last work branch of the stack (among open PRs, the work branch with the highest number in the same stack) + 1. If there are several follow-up items, continue the numbers after it and make them a stack.
- **Spec branch**: branches from dev like any other spec. If there are several follow-up items, branch from the previous number's spec branch by the stack rules of the rules.
  ```bash
  git switch dev && git pull --ff-only
  git switch -c spec/<NN>-<work> <dev or the previous number's spec branch>
  ```
- **Writing the spec**: the same as step 3 "Write a spec for each work item" of the `spec` skill, except for the following.
  - Overview of `plan.md`: the work branch is `<type>/<NN>-<work>`, and the branch origin is the last work branch of the stack. `/orchestrate` does the branching.
  - Decisions: write what the review comment instructed as `(confirmed by maintainer)`, and put the comment URL in the background.
  - References: write the URL of the review comment that is the basis.
  - If the specification must change, change it too. Follow the rules for writing it.
  - Feature: use the Milestone of the original PR as is (`github.md`, getting the feature of an issue or PR). If the original PR has no feature, stop and ask the maintainer for a feature.
- **PR**: the target is dev, or the previous number's spec branch if there are several follow-up items. In the body, write the spec folder, the goal, the link of the review comment that is the basis, the specification changes and the stack position (on which work branch the implementation is stacked).
- **Reply**: reply to the original comment with the follow-up spec PR number (format of section 5).

## 5. Replies

For a review thread, reply to the thread's first comment (the thread reply command of the rules).

For PR comments and review bodies, answer with a PR comment and put the link of the original comment after the first line.

```bash
gh pr comment <number> --body-file <body file>
```

- Fix instruction:
  ```markdown
  /github-comments
  Fixed.
  - Change: <one or two lines on what changed and how>
  - Commit: <SHA>
  - Check: <check and test results>
  ```
- Stack conflict risk: `Handled in follow-up spec PR #<number>.` and one line on the reason (the overlapping branches). Do not write the branch stack structure (behind which branch it is stacked) in the reply.

### Resolve

Resolve only threads where you applied the fix instruction and left a reply (the resolve command of the rules).

## 6. Summary comment

If you handled any comments, leave one summary comment on the PR.

```markdown
/github-comments
Review response summary
- Resolved after fixing: <N> (<thread links>)
- Follow-up specs: <N> (<PR links>)
- Answers: <N> (<thread links>)
- Decisions needed: <N> (<thread links>)
- Instructions that cannot be done: <N> (<thread links>)
```
