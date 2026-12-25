**English** | [한국어](../ko/03-how-we-work.md)

# 03. How do I share work with AI?

In this project, the AI does everything from creating branches through implementation, testing and review to opening work PRs. You merge every PR, into `dev` and `main`. You decide what to do and only review the decisions the AI raises as issues. The order of work is defined as skills, so running the skills in order carries the work forward.

## What you do and what the AI does

| Stage | You | AI |
|---|---|---|
| feature | Choose a title for the work bundle (feature) and run `feature-open` | Creates the feature as a Milestone and tells you its title and id |
| Planning | Put a to-do document in `specs/` and settle open questions | Proposes work units, names, branches and order (`prepare-spec`) |
| Spec | Run `spec <feature>`, review the approach in the spec PR and merge it | Creates the spec branch, `plan.md` with how the code will change (approach) and spec changes, opens a PR and adds it to the feature (`spec`) |
| Implementation | Run `implement` | Implements (implementer) → runs use-case tests (tester) → reviews (reviewer) → writes issues (issuer), then reports the PRs to merge |
| Decisions | Read the issues, decide, then run `github-comments`. Answer pending approvals | Raises only what you must decide as issues and decides the rest by the rules' criteria, recording each decision. Turns decisions left on issues into follow-up specs (`github-comments`) |
| Wrap-up | Run `feature-close` | Shows the open decision and check issues and the decisions it made, cleans up what you confirmed, opens a PR that removes leftover spec folders, leaves a summary in the Project and closes the Milestone |
| Docs and rules changes | Decide how README, docs, rules or skills should change | Proposes the change and, once confirmed, applies it on a separate branch and opens a PR (`write-docs`) |

How you run a skill depends on the tool. In Claude Code, write the skill name after `/`, as in `/implement`. For other tools, see [chapter 08](08-skills-and-agents.md#running-skills).

Sometimes the AI stops and asks you for something: turning on the verification environment, approving a permission, or choosing between options ([chapter 07](07-troubleshooting.md)).

## The whole flow

This flow is defined in [.agents/workflows/feature-lifecycle.md](../../workflows/feature-lifecycle.md).

![The conversation between you and the AI, from opening a feature to closing it](../assets/workflow-chat.en.svg)

- Issues raised in a feature and their follow-up work are all finished in the same feature.
- Spec and implementation have separate branches and PRs. The branch rules are in [chapter 04](04-branches.md).
- Details for each stage are in [chapter 05](05-new-feature.md) (planning → implementation) and [chapter 06](06-review-issues.md) (reviewing issues and wrapping up).

## Why a verification environment is needed

The tester runs use-case tests in your local environment. What the use-case tests are and what they need is defined in the project rules ([chapter 12](12-extending.md#i-want-to-add-project-rules)). For example, if your project tests against a local database, turn the database on and load data before running `implement`.

---

Previous: [02. How are the agent documents managed?](02-architecture.md) · Next: [04. What is the branch strategy?](04-branches.md)
