**English** | [한국어](../ko/03-how-we-work.md)

# 03. How do I share work with AI?

In a repository that uses this boilerplate, the AI does everything from creating branches to implementation, testing, review and merging into `dev`. You merge into `main`. You decide what to do and only review the decisions the AI raises as issues. The order of work is defined as skills, so running the skills in order carries the work forward.

## What you do and what the AI does

| Stage | You | AI |
|---|---|---|
| feature | Choose a title for the work bundle (feature) and run `feature-open` | Creates the feature as a Milestone and tells you its title and id |
| Planning | Put a to-do document in `specs/` and settle open questions | Proposes work units, names, branches and order (`prepare-spec`) |
| Spec | Run `spec <feature>`, review and merge the spec PR | Creates the spec branch, `plan.md` and spec changes, opens a PR and adds it to the feature (`spec`) |
| Implementation | Run `orchestrate` | Implements (implementer) → runs verification tests (tester) → reviews (reviewer) → writes issues (issuer) → merges and reports |
| Decisions | Read the issues, decide, then run `github-comments`. Answer pending approvals | Raises only what you must decide as issues and decides the rest by the rules' criteria, recording each decision. Turns decisions left on issues into follow-up specs (`github-comments`) |
| Wrap-up | Run `feature-close` | Shows the decisions it made, cleans up what you confirmed, leaves a summary in the Project and closes the Milestone |
| Docs and rules changes | Decide how README, docs, rules or skills should change | Proposes the change and, once confirmed, applies it on a separate branch and opens a PR (`write-docs`) |

How you run a skill depends on the tool. In Claude Code, write the skill name after `/`, as in `/orchestrate`. For other tools, see [chapter 08](08-skills-and-agents.md#running-skills).

Sometimes the AI stops and asks you for something: turning on the verification environment, approving a permission, or choosing between options ([chapter 07](07-troubleshooting.md)).

## The whole flow

This flow is defined in [.agents/workflows/feature-lifecycle.md](../../.agents/workflows/feature-lifecycle.md).

```text
You  feature-open <feature title>
AI   Create the feature as a Milestone → title and id
You  Put a to-do document in specs/ and say "plan the work"
AI   prepare-spec  Propose work units, names and order
You  Confirm
You  spec <feature id or title>
AI   spec/<work> branch, plan.md, spec changes → spec PR (added to the feature)
You  Review and merge the spec PR
You  orchestrate
AI   For each work item
       implementer  Implement → work PR
       tester       Verification tests → PR comment
       reviewer     Review → P1–P5 for each finding
     When all work items are done
       issuer       Group P1/P2 into issues of the same feature
       merge        In order, starting from the lowest number
       report       Merged PRs, new issues, pending approvals
You  Read the issues and decide, answer pending approvals
You  github-comments <issue number>
AI   Turn the decision into a follow-up spec PR in the same feature as the issue
You  feature-close <feature id or title>
AI   Show the decisions the AI made (P3–P5), clean up what you confirmed, leave a summary and close the Milestone
```

- Issues raised in a feature and their follow-up work are all finished in the same feature. They are never moved to another feature.
- Spec and implementation have separate branches and PRs. The branch rules are in [chapter 04](04-branches.md).
- Details for each stage are in [chapter 05](05-new-feature.md) (planning → implementation) and [chapter 06](06-review-issues.md) (reviewing issues and wrapping up).

## Why a verification environment is needed

The tester runs verification tests in your local environment. What the verification tests are and what they need is defined in the project rules ([chapter 12](12-extending.md#i-want-to-add-project-rules)). For example, if your project tests against a local database, turn the database on and load data before running `orchestrate`.

---

Previous: [02. How is the repository organized?](02-architecture.md) · Next: [04. What is the branch strategy?](04-branches.md)
