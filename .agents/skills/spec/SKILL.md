---
name: spec
description: Puts the work list confirmed in prepare-spec into the feature the maintainer passed, creates a spec branch, spec folder (plan.md) and specification changes for each work item, and opens PRs. Use only when the maintainer runs it directly. The arguments are <feature id or title> [work].
metadata:
  rules: "git.md github.md spec-folder.md issue.md"
---

# Writing specs

Arguments: `<feature id or title> [work]`

Writes a spec for each confirmed work item. Handles only spec documents and the specification, and writes no implementation code.

When you start, read the rules (in `.agents/rules/`) listed in `metadata.rules` of this skill's frontmatter (`.agents/skills/spec/SKILL.md`). If no rules are listed or a listed file does not exist, follow only the procedure in this document.

If the conversation has no confirmed work list, first organize the work with `prepare-spec` and get it confirmed.

## 1. Check the uploaded files

```bash
git status --porcelain --untracked-files=all specs/
```

Match the uncommitted files, except `specs/PLAN_TEMPLATE.md`, specification files and existing spec folders, to the confirmed work items. If the match is unclear, check with the maintainer.

## 2. Find the feature

Find the feature from the first value of the request, in the way the rules give for finding a feature (`github.md`, features and the Project). Do not create a feature.

- If there is no feature value, stop and ask the maintainer for it. The maintainer creates features with `feature-open`.
- If the feature is closed, stop and tell the maintainer.

## 3. Write a spec for each work item

Repeat for each work item in the confirmed order. Do stacked work in number order.

1. **Branch**: an independent work item branches from `dev`; stacked work branches from the previous number's spec branch.
   ```bash
   git switch dev && git pull --ff-only
   git switch -c spec/<work> <branch origin>
   ```
2. **Spec folder**: create `specs/<YYYY-MM-DD>_<work>/`. The date is the writing date; use the same date within one run.
3. **Move the uploaded files**: move the files that match this work item into the spec folder. If needed, edit or split their content, and create new reference documents.
4. **plan.md**: write it from `specs/PLAN_TEMPLATE.md`. Write only what is confirmed; put decided values and behaviours under "Decisions" and reference documents under "References". Under "Approach", write the software design of the change, as the rules say (approach in plan.md), after reading the specification and the current code. Under "Decisions", write only decisions the maintainer confirmed, as the rules say, with background and reason. If a value or behaviour needs deciding while writing, collect it over all work items, stop before opening any spec PR, present the options and their impact to the maintainer at once, get it confirmed, then continue. A promise to users or a result users experience is never decided by the agent (approach in plan.md). If the work rewrites logic in existing code that the rules mark for extraction (duplicate logic extraction in the rules), put the extraction in this work item's "Scope" and "Files to change".
5. **Specification**: in a project with a specification, if the work changes the specification, add or change the target items and the parts they refer to. Follow the rules for writing it. If open questions remain, check with the maintainer.
6. **Commit and PR**: an independent work item targets `dev`; stacked work targets the previous number's spec branch.
   ```bash
   git add specs/<YYYY-MM-DD>_<work> <changed specification files>
   git commit -m "docs(spec): add <work> spec"
   git push -u origin spec/<work>
   gh pr create --base <PR target> --title "docs(spec): <summary of the spec>" --body-file <body file>
   ```
   In the PR body, write the spec folder path, the goal of the work, the summary at the start of the approach, a summary of the specification changes and the stack order. Set the feature from step 2 on the PR and add it to the Project.

## 4. Report

- Feature title and id
- For each work item: spec branch, spec folder, PR URL
- Stack order
- Files left over because they match no work item
