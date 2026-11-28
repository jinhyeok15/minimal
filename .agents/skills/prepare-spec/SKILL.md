---
name: prepare-spec
description: The work discussion step before writing specs. Organizes the work to do from uncommitted documents uploaded to specs/ and the maintainer's request, and confirms work units, names, branches, stack order and specification changes with the maintainer. Use when the maintainer asks to organize work, discuss work or prepare specs.
metadata:
  rules: "git.md spec-folder.md"
---

# Work discussion

Before writing specs (`/spec`), organize the work to do and confirm it with the maintainer.

When you start, read the rules (in `.agents/rules/`) listed in `metadata.rules` of this skill's frontmatter (`.agents/skills/prepare-spec/SKILL.md`). If no rules are listed or a listed file does not exist, follow only the procedure in this document.

In this step, do not create or change files, and do not create branches.

## 1. Check the material

```bash
git status --porcelain --untracked-files=all specs/
ls -d specs/*_*/ 2>/dev/null
```

- Read the uncommitted files in `specs/`.
- Check that no work overlaps with existing spec folders.
- In a project with a specification, if the work changes the specification, check the current specification.

## 2. Organize the work

Split the work by the work unit criteria of the rules. Work that depends on the result of earlier work is stacked work and gets a two-digit number in front of `<work>`.

## 3. Present and confirm

For each work item, present the following in a table.

- `<work>` name (kebab-case, with an `<NN>-` prefix for stacked work)
- Work branch `<type>`
- Branch origin (`dev` or the previous number's work)
- Targets (target items of the specification, or modules)
- The matching uploaded files
- Specification changes and open questions (sort order, whether boundaries are inclusive, missing responses, etc.)

Ask the maintainer about open questions and get them confirmed. Specs contain only decisions the maintainer confirmed, so do not confirm the work while open questions remain. When all work items are confirmed, tell the maintainer that specs can be written with `/spec`.
