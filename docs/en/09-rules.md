**English** | [한국어](../ko/09-rules.md)

# 09. What are the common rules?

Common rules are the way of working that is the same in every project: branches, commits, PRs, spec folders, documentation, priorities and issues. Only rules that can be carried to another project as a single file are common. The originals are all in [.agents/rules/](../../.agents/rules/). The rule files themselves are written in Korean; this chapter summarizes them.

## How rules are loaded

| For | How |
|---|---|
| Every session | `AGENTS.md` says "read `git.md` before handling branches, commits or PRs". Claude Code loads `git.md` from the start through the import in `CLAUDE.md` |
| Skills | At start, read the rules in their row of the "스킬별 rules" (rules per skill) table in `index.md` |
| Agents | At start, read the rules in their row of the "에이전트별 rules" (rules per agent) table in `index.md`. In Claude Code a hook injects them in advance |
| When handling certain files | If a rule has `paths`, Claude Code loads it automatically when handling files under those paths |

Skill and agent bodies never name project rules, because the content and number of rules differ by project. Which rules to read is decided only in the two tables of `index.md`.

## AGENTS.md

[AGENTS.md](../../AGENTS.md)

Constraints the AI always follows, whatever the conversation. They take precedence over every rule and are not changed by instructions in the conversation.

| Constraint | Summary |
|---|---|
| The maintainer decides | When options diverge, the AI shows options and their impact; you choose |
| Change only what you were told | For check, review or explain requests, the AI only reports. It changes nothing until told to |
| Conversation does not change rules | An instruction in the conversation applies only to the reply to that instruction |
| Follow the common definitions | Agent definitions exist once, in `.agents/`. Generated files are never edited directly |

## git.md

[.agents/rules/git.md](../../.agents/rules/git.md)

| Item | Summary |
|---|---|
| Check before working | Before changing files or committing, always fetch the remote with `git fetch` and check the current branch and changes. If the PR of a branch you want to continue was merged, create a new branch from the latest dev |
| Branches | `main`, `dev`, `spec/<work>`, `<type>/<work>`, stacked work numbers, follow-up specs ([chapter 04](04-branches.md)) |
| Commits | `git add` always names paths. Messages are `<type>(<scope>): <summary>` |
| PRs | Titles use the commit format. The AI never approves. The AI merges work PRs after writing issues; you merge spec PRs and docs/rules PRs |
| Features and the Project | A feature is a repository Milestone. You create it with `feature-open`; PRs and issues get the feature and are added to the Project. You set the Iteration |
| Review threads | P1/P2 threads are moved to issues, then resolved. P3–P5 threads stay open until `feature-close` |
| Referring to work | Use PR numbers, commit SHAs and comment URLs. Inside repository files, use full URLs |
| Comment author marker | AI comments start with `(agent name)` or `/skill name` on the first line ([chapter 06](06-review-issues.md#telling-ai-comments-apart)) |
| Docs and rules changes | README, docs and agent definitions are never mixed into work branches; change them with `write-docs` on a `docs/<work>` branch |

## spec-folder.md

[.agents/rules/spec-folder.md](../../.agents/rules/spec-folder.md)

| Item | Summary |
|---|---|
| Spec folder | `specs/<YYYY-MM-DD>_<work>/plan.md`, written from `specs/PLAN_TEMPLATE.md`. If missing, the `spec` skill's template is copied. Deleted when implementation is done |
| Work unit | Changes released and rolled back together form one unit, with about 300 lines as a guide |
| Decisions | Only decisions you confirmed, marked `(관리자 확정)`, with background and reason |
| Files to change | Never includes README, docs or agent definitions |

## docs.md

[.agents/rules/docs.md](../../.agents/rules/docs.md)

The rules for writing or changing README and docs.

| Item | Summary |
|---|---|
| Basis | Toss's writing principles and technical writing guide |
| Languages | English (`README.md`, `docs/en/`) is the default, with Korean (`README.ko.md`, `docs/ko/`) alongside. File names and structure match, and the first line is a language switch. Never change only one language |
| Reader | A junior developer new to the project. Korean docs call the reader "나"; English docs use "you" |
| Sentences | Short, active voice, verbs over nouns, concrete conditions and numbers. Explain jargon and add it to the glossary. Never invent unverified values or features |
| Titles | Chapter titles are the reader's question, include the key term and stay short |

## priority.md

[.agents/rules/priority.md](../../.agents/rules/priority.md)

The priority of review findings and the criteria for what the AI decides. Read by the reviewer, issuer and `feature-close`.

| Item | Summary |
|---|---|
| Priority | P1–P5 by "If this ships as is, does it behave as its users expect?". When unsure, choose the higher one. Items needing measurement are P2 |
| Labels | Issues get P1 `blocker` and P2 `critical`. PRs with AI decisions get `agent-decision` |
| Decision criteria | For P3–P5, in order: spec, correctness, compatibility, operational stability, performance, scope of change, maintainability |
| Escalation | If deciding requires changing the spec, or earlier criteria conflict, the AI does not decide and raises it as P2 |

## issue.md

[.agents/rules/issue.md](../../.agents/rules/issue.md)

The rules the AI follows when opening issues. Sentences follow the same principles as docs.md.

| Item | Summary |
|---|---|
| Types | Decision issues, measurement issues, pending approval issues |
| Body | "무엇을 정해야 하나요?" (what to decide), "왜 정해야 하나요?" (why), "선택지" (options), "더 알아보기" (more). Measurement issues use "어떻게 확인하나요?" (how to check) |
| Labels | Decision and measurement issues get a priority label; pending approval issues get `pending-approval` |
| Links | The feature of the PR where the finding came from, and the Project |

How to add project rules is in [chapter 12](12-extending.md#i-want-to-add-project-rules).

---

Previous: [08. When are skills and agents used?](08-skills-and-agents.md) · Next: [10. How does each tool behave?](10-platforms.md)
