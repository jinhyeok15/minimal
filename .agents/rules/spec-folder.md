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
    assets/                     # optional, SVG images shown in plan.md
    (reference documents)       # optional
```

- If `specs/PLAN_TEMPLATE.md` does not exist, copy `assets/PLAN_TEMPLATE.md` of the `spec` skill into `specs/`. After copying, adapt it to the project.
- If the project has contract files managed together with specs, such as an API specification (hereafter the specification), put them in `specs/`; their writing rules go in project rules.

## Spec folders

- The name is `<YYYY-MM-DD>_<work>`. The date is the date the spec was written. `<work>` is the same as in the branch rules of `git.md`.
- `plan.md` is required and is the first document to read when starting work. Write it from `specs/PLAN_TEMPLATE.md`.
- More reference documents needed for the work may be placed in the same folder. List reference documents under "References" in `plan.md`.
- When the work is done, delete its spec folder on the work branch. A spec folder that remains is work not implemented yet, except that of a follow-up spec: its deletion does not reach dev when the work PR is merged, so `feature-close` deletes it.

## Language of a spec

Write `plan.md` in the language set in `language` of `.agents/settings.json`. If the value is empty or missing, write in the language the maintainer uses. In Korean, use the 해요체 style.

- Keep the headings, labels and fixed values of `specs/PLAN_TEMPLATE.md` in English in every language, so that rules, skills and agents find the sections by the same names in every spec: headings such as `## Approach`, labels such as `Work branch:`, the mark `(confirmed by maintainer)` and the value `None`.
- Write everything else in that language, including the subheadings of "Approach", which are not in the template. Do not translate the title (`<work>`), code, branch names or file paths.

## Work units

- Group changes that must be released together and rolled back together into one work item.
- If the expected size of change is around 300 lines and there is one concern, it is one work item. 300 lines is only a guide. Which files are excluded from the size (generated code, etc.) follows project rules.
- Work that depends on the result of earlier work is stacked work (`git.md`, work branches).
- Do not put the docs and rules change targets of `git.md` (README, `.agents/docs/`, agent definitions) in "Files to change" of `plan.md`. Those files are changed separately through the docs and rules change procedure.

## Approach in plan.md

"Approach" is the software design of the work: how the code of this repository will change, and why. The maintainer approves it by merging the spec PR, before any code is written.

- Start with a summary of one short paragraph, before any subheading. Say in plain sentences how it is now, what the work changes, what becomes a problem and why, and what is fixed. Leave functions, conditions and values to the subheadings.
  - Example: "Only an administrator can create users now, and this work lets people sign up themselves. Two things in user creation then become a problem: the same email can be registered twice, because only the administrator screen checks for duplicates, and a failed welcome email cancels the whole signup. So the duplicate check and the sending of the email are both fixed."
- Only the heading "Approach" is fixed. Take the subheadings from the summary: what a reviewer asks after reading it, in the order the questions come up.
  - Example: for the summary above, the subheadings are how users are created now and why that breaks with signup, where duplicate emails are checked, and what happens when the welcome email fails.
  - Explain every change in the summary under a subheading, down to the code: the files, functions, conditions and values that are there now, what causes the problem, and what changes.
  - Give the reason and the alternatives of a change where the change is explained.
- Read the specification and the current code before writing it. Start from the code as it is now.
- Do not summarize the specification. What the work does for its users stays in the specification; mention it only where it explains a design choice.
- Explain the design: what each module is responsible for and what it does not know about, the direction of dependencies, where state lives and what changes it, how data and failures pass between modules, what is shared or extracted, and what else uses the code that changes.
- Name the files and the existing features, functions and components that change, and say how each one changes. Do not write implementation code. Names of new functions and variables are up to the implementer.
- Give the reason for each design choice, and the alternatives that were not chosen.
- Under the subheadings, write for a developer. Use the usual development terms and the real names of functions, APIs, events, states and fields. Do not replace them with everyday words or explain them. The style guides of `docs.md` do not apply here.
  - Bad: "It checks whether someone already uses the email, and refuses if so."
  - Good: "`POST /users` returns 409 when the `INSERT` violates the unique constraint on `users.email`."
- Write in sentences. Do not use tables in "Approach" and "Files to change": they shorten the content too much.
- Show as an image what is easier to see than to read. Leave images out of simple work.
  - A diagram, when three or more modules are connected, a state changes, or a request passes through several modules
  - A drawing of a part of a screen, when the work changes its layout or its states
  - Write the image as an SVG file in `assets/` of the spec folder, and show it in `plan.md` by its relative path, with alternative text that says what it shows. Do not draw in `text` code blocks or Mermaid.
    - Example: `![Order of a signup request](assets/signup-request.svg)`
  - Fill the background, so that the image is readable in dark mode too. Do not use scripts, external images or external fonts: GitHub does not load them. Write the text inside in the language of the spec, except names from the code.
  - Sentences that explain it always follow. Never leave a design choice only in the image: terminals do not show it.
- When what this spec says depends on other work, treat that work as a reference: this work uses or changes its code, starts from the state it leaves, or leaves a part to it. If there is no such work, write nothing.
  - Write two things for every reference:
    1. What that work changes, in which file and how, so that it is understood from this spec alone
    2. A link to its PR or commit
  - Link the PR by default. Link a commit merged into `dev` when only a part of the PR is meant or there is no PR. Never link a branch or a spec folder: they are removed later. If the PR is not open yet, add the link once it is.
  - Stacked work names the work whose code it starts from right after the summary.
  - Bad: "02 handles it."
  - Good: "`02-user-signup` (PR link) adds the duplicate email check to `users/service.ts` and returns 409 for it, so this work only calls that check from the new handler."
- "Approach" does not replace the specification. The implementer and the reviewer start from `plan.md` and read the specification and the code with it.
- What the specification does not define comes up here, not during the implementation. Collect it and present it to the maintainer before opening the spec PR.
  - A promise to users, or a result users experience: never decide or propose it as decided. Present the situation; the maintainer confirms a value or takes it to whoever owns the specification. Write what the maintainer confirms under "Decisions", and leave out of the work what is not confirmed.
  - Anything else the approach needs: present the options and their impact, and write the answer under "Decisions".
- The implementer follows the merged approach. A change to it needs the maintainer's approval first.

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
