---
name: feature-open
description: Creates a bundle of work (feature) as a repository Milestone and reports the feature title and id (Milestone number) to pass to other skills. Use only when the maintainer runs it directly. The arguments are <feature title> [goal].
metadata:
  rules: "github.md"
---

# Creating a feature

Arguments: `<feature title> [goal]`

Creates one feature. A feature is one Milestone of the repository (`github.md`, features and the Project). Does not create specs, branches, PRs or issues.

When you start, read the rules (in `.agents/rules/`) listed in `metadata.rules` of this skill's frontmatter (`.agents/skills/feature-open/SKILL.md`). If no rules are listed or a listed file does not exist, follow only the procedure in this document.

## 1. Check the input

- If there is no feature title, stop and ask the maintainer for it.
- The goal is optional. If received, put it in the Milestone description.

## 2. Check for the same title

Look it up with the feature list command of `github.md`. Include closed Milestones.

- If a feature with the same title exists, do not create one; report that feature's title, id and state, and finish.

## 3. Create it

```bash
gh api --method POST repos/<owner>/<repo>/milestones -f title=<feature title> -f description=<goal or empty string> --jq '{number, title, html_url}'
```

Do not set a due date (`due_on`).

## 4. Report

- Feature title, id (Milestone number), Milestone URL
- Next step: `/spec <feature id or title> [work]`
