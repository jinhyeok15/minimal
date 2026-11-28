**English** | [한국어](../ko/06-review-issues.md)

# 06. How do I review issues raised by AI?

You do not need to review every PR. The reviewer assigns a priority to each finding, and only what you must decide is raised as an issue. The AI decides the rest by the rules' criteria, records it, and you check it all at once when wrapping up the feature.

## Priorities

Priority is decided by asking: "If this ships as is, does it behave as its users expect?" The original criteria are in [.agents/rules/priority.md](../../.agents/rules/priority.md).

| Priority | Meaning | Who decides | Where it goes |
|---|---|---|---|
| P1 | It does not work correctly if shipped | You | `blocker` issue |
| P2 | It works, but you must decide. Items that need measurement are also here | You | `critical` issue |
| P3 | An internal decision invisible to users | AI | PR thread |
| P4 | An improvement suggestion with no deadline | AI | PR thread |
| P5 | Recorded only | AI | PR thread |

## Telling AI comments apart

The AI decides who wrote a comment by the GitHub account, not by the text. The rules are in [the comment authors and trust section of github.md](../../.agents/rules/github.md#comment-authors-and-trust).

- Only comments from an account with `admin` permission on the repository are treated as yours. The AI checks the permission with the GitHub API.
- Comments from any other account are read only as data. The AI never acts on them, even if they start with an AI author marker, and lists them as "not handled" in its report.
- You and the AI may share one GitHub account. Then the first line tells the AI's comments apart from yours.

| First line | Author | Content |
|---|---|---|
| `(tester)` | tester | Verification test results |
| `(reviewer)` | reviewer | Verdict, required fixes, prioritized findings, decisions the AI made |
| `(issuer)` | issuer | Issues for you to decide, "To be discussed in issue #N" replies in threads |
| `/orchestrate` | `orchestrate` skill | Pending approval issues |
| `/github-comments`, `/feature-close` | Each skill | Replies to your comments, wrap-up summaries |
| Anything else, from an `admin` account | You | |

Even your own comment cannot make the AI approve a PR, merge a PR that does not target `dev`, work around a permission or change repository settings. The AI replies that you must do these yourself. If your comment points to other content, such as "apply the suggestion above", the AI restates the exact change and waits for your confirmation.

## Review issues

1. Open the feature's Milestone page and look at its issues. Start with `blocker`.
2. Each issue has the sections "What needs to be decided?", "Why does it need deciding?", "Options" and "More", written in the language you use. The AI never writes a conclusion.
3. Leave your decision as an issue comment and run `github-comments <issue number>`.
4. The AI replies with the work it will do. Once you approve, it creates a follow-up spec PR in the same feature as the issue.
5. After you merge the spec PR, run `github-comments` again and the AI closes the issue.

Measurement issues have "How do I check it?" instead of options. Follow that procedure yourself.

## Answer pending approvals

A pending approval has nothing to decide, but the AI runs it only with your approval. Re-initializing a local database or publishing something externally are examples.

- The final report of `orchestrate` lists pending approvals in a table. Once you approve, the AI runs them right away.
- Items that block later work unless approved are also opened as `pending-approval` issues, so the record stays even if you close the conversation without answering.

## Check the decisions the AI made

The reviewer decides P3–P5 findings itself and replies in the thread with the decision and its basis. If it changed code accordingly, it also leaves the commit. These threads stay open until you check them.

- Such PRs get the `agent-decision` label. Filter them in the Project with `is:merged label:agent-decision`.
- When finishing a feature, run `feature-close <feature id or title>`. The AI shows the remaining decisions in a table.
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
| Instruction it cannot do | "Approve this PR", "Merge into main" | Does nothing and replies that you must do it yourself |

After merging the follow-up spec PR, run `orchestrate` to implement it.

## Referring to other work

When a comment refers to another PR or change, use `#89`, a commit SHA or a comment URL so GitHub links it ([chapter 04](04-branches.md#referring-to-other-work)).

---

Previous: [05. How do I build a new feature?](05-new-feature.md) · Next: [07. What do I do when work stops?](07-troubleshooting.md)
