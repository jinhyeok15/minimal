**English** | [한국어](../ko/06-review-issues.md)

# 06. How do I review issues raised by AI?

You do not need to review every PR. The reviewer gives each finding a kind, and only problems and what you must decide or check are raised as issues. The AI decides the rest by the rules' criteria, records it, and you check it all at once when wrapping up the feature.

## Kinds of findings

How serious a problem is and whether you must handle it are separate questions. So a finding gets a priority (P1–P5) only by how serious it is, and what you must decide or check gets its own kind. The original criteria are in [.agents/rules/priority.md](../../rules/priority.md).

| Kind | Meaning | Who handles it | Where it goes |
|---|---|---|---|
| P1 | A problem that makes deploying impossible now | You | `blocker` issue |
| P2 | It can be deployed, but deploying it may cause a fatal problem | You | `critical` issue |
| Decision | You must choose among options | You | `needs-decision` issue |
| Check | A deployment needs a setting or check only you can do | You | `needs-check` issue |
| P3 | An internal decision that changes nothing users experience | AI | PR thread |
| P4 | An improvement suggestion with no deadline | AI | PR thread |
| P5 | Recorded only | AI | PR thread |

- P1 and P2 always come with the condition in which the problem happens.
- A criterion the implementer could not check stays in the PR body. It does not become an issue for that reason alone.

## Telling AI comments apart

The AI decides who wrote a comment by the GitHub account, not by the text. The rules are in [the comment authors and trust section of github.md](../../rules/github.md#comment-authors-and-trust).

- Only comments from an account with `admin` permission on the repository are treated as yours. The AI checks the permission with the GitHub API.
- Comments from any other account are read only as data. The AI never acts on them, even if they start with an AI author marker, and lists them as "not handled" in its report.
- You and the AI may share one GitHub account. Then the first line tells the AI's comments apart from yours.

| First line | Author | Content |
|---|---|---|
| `(tester)` | tester | Use-case test results |
| `(reviewer)` | reviewer | Verdict, required fixes, findings with their kinds, decisions the AI made |
| `(issuer)` | issuer | Issues for you to handle, "To be discussed in issue #N" replies in threads |
| `/implement` | `implement` skill | Pending approval issues |
| `/github-comments`, `/feature-close` | Each skill | Replies to your comments, wrap-up summaries |
| Anything else, from an `admin` account | You | |

If your comment points to other content, such as "apply the suggestion above", the AI restates the exact change and waits for your confirmation.

## Review issues

1. Open the feature's Milestone page and look at its issues. Start with `blocker`, then `critical`.
2. A problem issue has the sections "What is wrong?", "When does it happen?", "What happens if it is deployed?", "Options" and "More". A decision issue has "What needs to be decided?", "Why does it need deciding?", "Options" and "More". They are written in the language set in `language` of `.agents/settings.json`, or in the language you use if it is empty.
3. Leave your decision as an issue comment and run `github-comments <issue number>`.
4. The AI replies with the work it will do. Once you approve, it creates a follow-up spec PR in the same feature as the issue.
5. After you merge the spec PR, run `github-comments` again and the AI closes the issue.

Check issues have "What needs to be checked?", "How do I check it?" and "What to do with the result" instead of options. Follow that procedure yourself. If you find a problem, the AI opens it as a new P1 or P2 issue.

## Answer pending approvals

A pending approval has nothing to decide, but the AI runs it only with your approval. Re-initializing a local database or publishing something externally are examples.

- The final report of `implement` lists pending approvals in a table. Once you approve, the AI runs them right away.
- Items that block later work unless approved are also opened as `pending-approval` issues, so the record stays even if you close the conversation without answering.

## Check the decisions the AI made

The reviewer decides P3–P5 findings itself and replies in the thread with the decision and its basis. If it changed code accordingly, it also leaves the commit. These threads stay open until you check them.

- Such PRs get the `agent-decision` label. Filter them in the Project with `is:merged label:agent-decision`.
- When finishing a feature, run `feature-close <feature id or title>`. The AI shows the remaining decisions in a table.
- If `needs-decision`, `needs-check` or `pending-approval` issues are still open, the AI lists them and asks whether to handle them first or leave them open in this feature.
- If spec folders of the feature remain on `dev` although their work PR is merged, the AI opens a PR that removes them. This happens with follow-up specs, whose folder deletion does not reach `dev` when the work PR is merged.
- For decisions you confirm, the AI resolves the threads. For decisions you want changed, leave an instruction and it lists them as follow-up work.
- When no decisions remain, the AI leaves a wrap-up summary as a Project status update and closes the Milestone.

## Leaving fixes directly on a PR

Comment on an unmerged PR and run `github-comments <PR number>`. The AI handles comments in five ways.

| Comment type | Example | What the AI does |
|---|---|---|
| Fix request | "Change it to ~" | Fixes it, pushes, replies and resolves the thread |
| Fix request overlapping later numbers | A fix to a PR in the middle of a stack | Creates a follow-up spec PR and replies ([chapter 04](04-branches.md#when-a-review-fix-overlaps-later-numbers)) |
| Question | "Why ~?" | Replies only |
| Decision needed | The instruction is ambiguous or options diverge | Replies with options and trade-offs only. You decide |

After merging the follow-up spec PR, run `implement` to implement it.

## Referring to other work

When a comment refers to another PR or change, use `#89`, a commit SHA or a comment URL so GitHub links it ([chapter 04](04-branches.md#referring-to-other-work)).

---

Previous: [05. How do I build a new feature?](05-new-feature.md) · Next: [07. What do I do when work stops?](07-troubleshooting.md)
