**English** | [한국어](../ko/05-new-feature.md)

# 05. How do I build a new feature?

Create a feature, upload a to-do document, then run three skills in order: plan the work with `prepare-spec`, create the specs with `spec`, and hand over the implementation with `orchestrate`.

## 1. Create a feature

A feature is a bundle of work handled together. It is created as one Milestone in the repository. On the Milestone page (repository **Issues** → **Milestones**) you see each feature's spec PRs, work PRs, issues and progress together. The goal is written in the Milestone description.

1. Choose a feature title. You can add a one- or two-line goal.
2. Run `feature-open <feature title> [goal]`.
3. The AI tells you the feature title and id (Milestone number). Pass either one to the next step.

Skip this step when adding work to an existing feature.

## 2. Plan the work

1. Put documents describing the work (requirements, planning notes, etc.) in `specs/`. You do not need to commit them.
2. Say "plan the work". `prepare-spec` runs.
3. The AI shows a table with each work item's name, branch type, branch origin, target, spec changes and open questions.
4. Answer the open questions and confirm the work list.

No files or branches are created in this step. The criteria for splitting work are in [the work unit section of spec-folder.md](../../rules/spec-folder.md#work-units). Changes that must be released and rolled back together form one work item, with about 300 lines as a guide.

## 3. Create the specs

Run `spec <feature id or title>`. For each work item the AI creates the following and adds the spec PR to the feature. If you do not pass a feature, or it cannot be found, the AI stops and asks.

- Spec branch `spec/<work>`
- Spec folder `specs/<YYYY-MM-DD>_<work>/` with `plan.md`
- Spec changes, if the project keeps a specification
- Spec PR

`plan.md` is written from `specs/PLAN_TEMPLATE.md`. If that file does not exist, the AI copies [assets/PLAN_TEMPLATE.md](../../skills/spec/assets/PLAN_TEMPLATE.md) of the `spec` skill into `specs/`.

If a value or behaviour needs deciding while writing the spec, the AI stops and shows the options. Only decisions you made go into "Decisions" of `plan.md`, marked `(confirmed by maintainer)`. Check the decisions and spec changes in the spec PR, then merge it.

## 4. Hand over the implementation

Prepare the verification environment (as described in the project rules), then run `orchestrate`.

| Command | Target |
|---|---|
| `orchestrate` | The latest spec. For stacked work, the whole stack |
| `orchestrate <work>` | The given work item |
| `orchestrate all` | All remaining specs, oldest first |

Each work item goes through these steps. The order is defined in [.agents/workflows/task-pipeline.md](../../workflows/task-pipeline.md).

```text
Create the work branch
→ implementer  Implements and opens a work PR
→ tester       Runs verification tests and leaves the result as a PR comment
→ reviewer     Reviews against the spec, acceptance criteria and rules, and leaves a verdict
→ Remove the spec folder
```

When all work items are done, it continues like this.

```text
→ issuer           Groups what you must decide (P1/P2) into issues of the same feature
→ pending approval Items that block later work unless approved are also opened as issues
→ report
```

- If a test fails or the review verdict is "changes needed", the implementer fixes it, up to two times.
- At the end it reports the work PRs to merge (order and target branch), new issues, the number of PRs with AI decisions, and pending approvals. The AI never merges PRs.
- When running several work items, it reports once at the end. Work items it could not finish are skipped, with reasons.

After the report, review the issues as in [chapter 06](06-review-issues.md), then review the work PRs and merge them in the order of the report.

---

Previous: [04. What is the branch strategy?](04-branches.md) · Next: [06. How do I review issues raised by AI?](06-review-issues.md)
