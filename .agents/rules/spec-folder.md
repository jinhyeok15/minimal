---
paths:
  - "specs/**"
---

# Spec folder rules

Rules for the `specs/` folder that holds work specs. Implementation is always based on the documents in this folder.

## Layout

```text
specs/
  PLAN_TEMPLATE.md              # plan.md template
  <YYYY-MM-DD>_<work>/          # spec folder of a work item
    plan.md                     # required
    (reference documents)       # optional
```

- If `specs/PLAN_TEMPLATE.md` does not exist, copy `assets/PLAN_TEMPLATE.md` of the `spec` skill into `specs/`. After copying, adapt it to the project.
- If the project has contract files managed together with specs, such as an API specification (hereafter the specification), put them in `specs/`; their writing rules go in project rules.

## Spec folders

- The name is `<YYYY-MM-DD>_<work>`. The date is the date the spec was written. `<work>` is the same as in the branch rules of `git.md`.
- `plan.md` is required and is the first document to read when starting work. Write it from `specs/PLAN_TEMPLATE.md`.
- More reference documents needed for the work may be placed in the same folder. List reference documents under "References" in `plan.md`.
- When the work is done, delete its spec folder on the work branch. A spec folder that remains is work not implemented yet.

## Work units

- Group changes that must be released together and rolled back together into one work item.
- If the expected size of change is around 300 lines and there is one concern, it is one work item. 300 lines is only a guide. Which files are excluded from the size (generated code, etc.) follows project rules.
- Work that depends on the result of earlier work is stacked work (`git.md`, work branches).
- Do not put the docs and rules change targets of `git.md` (README, `.agents/docs/`, agent definitions) in "Files to change" of `plan.md`. Those files are changed separately through the docs and rules change procedure.

## Decisions in plan.md

Write the values and behaviours decided while writing the spec because the specification does not have them. It must be possible to tell later why they were decided that way.

- Write only decisions the maintainer confirmed. Mark each decision `(confirmed by maintainer)`.
- The spec writer does not decide on their own. When a value or behaviour needs deciding, present the options and their impact to the maintainer and get it confirmed before opening the spec PR.
- For each decision, write the background (in what situation it matters) and the reason. If there were other options, write them too. If it was confirmed in a comment, put the comment URL in the background.
- "Implementation notes" are reference notes only on how to implement confirmed decisions and rules, so they carry no source. Do not put new decisions in implementation notes.

```markdown
- Lists are sorted by creation date, newest first. (confirmed by maintainer)
  - Background: the specification does not define the order of the list response.
  - Reason: a fixed order gives the same response to the same request.
```
