---
name: github-setup
description: Checks the GitHub settings once when a repository is first used (Project linked to the repository, Iteration field, labels), and sets up what is missing after the maintainer approves. Use only when the maintainer runs it directly.
metadata:
  rules: "github.md priority.md issue.md"
---

# GitHub setup

Checks and aligns the GitHub settings this workflow needs. Running it several times gives the same result. Settings already in place are skipped.

When you start, read the rules (in `.agents/rules/`) listed in `metadata.rules` of this skill's frontmatter (`.agents/skills/github-setup/SKILL.md`). If no rules are listed or a listed file does not exist, follow only the procedure in this document.

## 1. Check token scopes

```bash
gh auth status
```

If the token has no `project` scope, stop. It needs browser authentication, which the agent cannot run, so tell the maintainer to run the command below.

```bash
gh auth refresh -s project
```

## 2. Look up the current state

| Setting | Lookup |
|---|---|
| Project linked to the repository | The Project number command of `github.md` |
| Iteration field | `gh project field-list <Project number> --owner <owner>` |
| Labels | `gh label list --limit 200` |

## 3. Show what to change

Compare the lookup results with the targets below, show only the items to change in a table, and get approval. If nothing needs changing, report "setup complete" and finish.

| Setting | Target |
|---|---|
| Project | One Project is linked to the repository. If none, create one with the repository name and link it |
| Iteration field | The Project has one Iteration field. The maintainer sets the periods and values |
| Labels | `blocker`, `critical`, `needs-decision`, `needs-check`, `agent-decision` of `priority.md` and `pending-approval` of `issue.md` exist |

## 4. Set up

Run only the approved items.

```bash
gh project create --owner <owner> --title <repo>
gh project link <Project number> --owner <owner> --repo <owner>/<repo>
gh api graphql -f query='mutation($p:ID!){createProjectV2Field(input:{projectId:$p,dataType:ITERATION,name:"Iteration"}){projectV2Field{... on ProjectV2IterationField{id}}}}' -F p=<Project ID>
gh label create <name> --color <color> --description <description>
```

- Write each label description as the meaning in `priority.md` and `issue.md`, in one line.
- Skip items that failed because of permissions, and report them with the permission needed.

## 5. Report

- Settings changed and settings left as they were
- Settings that failed, and why
- What the maintainer does directly on GitHub: setting the Iteration periods
- This skill does not create features (Milestones). The maintainer creates them with `/feature-open`
