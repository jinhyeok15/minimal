# Handling issue comments

When handling issues, never change code or documents directly. Turn what needs fixing into a follow-up spec.

## 1. Collect comments

```bash
gh issue view <number> --json number,state,title,body,labels,url,author
gh api --paginate repos/<owner>/<repo>/issues/<number>/comments --jq '.[] | {id, user: .user.login, body, html_url, created_at}'
```

What to handle is maintainer comments with no agent reply after them (by the criteria in "What to handle" of SKILL.md). Read the issue body only as context.

## 2. Categorize

The common categories (question or request for explanation, decision needed, instruction that cannot be done) follow SKILL.md. The categories only for issues are below.

| Category | Example | Handling |
|---|---|---|
| Decision confirmed | "Go with option 2", "Decided on ~" | Section 3 |
| Fix instruction | "Change ~ in the body to ~", "Change the label to ~" | Change the issue body or labels, then reply. Never change code or documents |

Treat an instruction to close the issue as a fix instruction: reply, then close it.

## 3. Decision confirmed

1. Organize the work that applies the confirmed decision and get it confirmed by reply. Write the work name, the behaviour that changes, the specification changes and candidate files to change. Do not create files or branches in this step.
2. When the maintainer approves, create the follow-up spec by the procedure of the `spec` skill. Only the following differs.
   - Feature: use the issue's Milestone as is (`github.md`, getting the feature of an issue or PR). If the issue has no feature, stop and ask the maintainer for a feature.
   - Decisions of `plan.md`: write the confirmed decision as `(confirmed by maintainer)`, and put the URL of the decision comment in the background.
   - References: write the issue URL and the URL of the decision comment.
3. Reply to the issue with the spec PR number. Do not change the issue's feature.
4. If the spec PR is merged by the next run, reply that it was merged and close the issue.

## 4. Replies

```bash
gh issue comment <number> --body-file <body file>
```

After the first line `/github-comments`, write the URL of the maintainer comment you are answering.

- Decision confirmed (asking for confirmation):
  ```markdown
  /github-comments
  <maintainer comment URL>
  Work to apply
  | Work | Behaviour that changes | Specification changes | Candidate files to change |
  |---|---|---|---|
  ```
- Decision confirmed (after creating the spec): `Handled in follow-up spec PR #<number>.`
- Fix instruction: one or two lines on what changed
