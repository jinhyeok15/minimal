# Priority and decision rules

The kinds of decision items raised in reviews, the labels of their issues, and the criteria for choosing what the agent decides. The same criteria are used in every project.

How serious a problem is and who must handle an item are two separate questions. Never give an item a priority only because the maintainer must decide or check it.

## Kinds

Ask the questions in this order and take the first that is yes.

| Question | Kind | Marker | Handling |
|---|---|---|---|
| Is there a problem now, on `dev` or in this PR, that makes it impossible to deploy? | P1 | `[P1]` | Issue |
| Can it be deployed, but may deploying it cause a fatal problem: a function fails, a wrong result is shown as if correct, data is lost or corrupted, a security or privacy problem? | P2 | `[P2]` | Issue |
| Must the maintainer choose? | Decision | `[Decision]` | Issue |
| Does a deployment need a setting or a check that only the maintainer can do? | Check | `[Check]` | Issue |
| Is it an internal decision that changes nothing users experience and nothing in the approach of the spec, such as duplication, names and structure? | P3 | `[P3]` | The agent decides by the decision criteria |
| Is it an improvement suggestion with no deadline? | P4 | `[P4]` | The agent records it |
| Is it for the record only: differences in document notation, things already resolved? | P5 | `[P5]` | The agent records it |

- P1 and P2 are only for problems. Write the condition in which the problem happens (the input or situation). Without one, it is not P1 or P2.
- A problem that can be fixed within the PR's files to change is a required fix, not a decision item. P1 and P2 are for problems the PR cannot fix.
- Decision: specs disagree, the work needs a different plan, a promise to users or a result users experience that neither the specification nor the spec defines, or a choice hard to reverse. There are options to choose from.
- Check: nothing to choose, only something a deployment needs, such as a setting in the hosting account or a look at the deployed environment. If the check finds a problem, open a new P1 or P2 issue for it.
- Something that was not checked is not an item by itself. The implementer writes it in the PR body.
- Work does not stop for a Decision or a Check.
- An implementation that disagrees with the spec or with what the maintainer confirmed is not a decision item but a required fix.

## Labels

| Issue | Label |
|---|---|
| P1 | `blocker` |
| P2 | `critical` |
| Decision | `needs-decision` |
| Check | `needs-check` |

- An issue gets exactly one of these four labels.
- P3–P5 do not open issues. A PR with at least one P3–P5 decision item gets the `agent-decision` label.

## Decision criteria

When options conflict in deciding P3–P5, keep the lower number first.

1. The spec and what the maintainer confirmed
2. Correctness: reporting an error rather than silently giving a wrong result
3. Compatibility: keeping the behaviour users already expect
4. Operational stability: fewer failures and false alerts
5. Performance
6. Scope of change: changing less
7. Maintainability: less duplication, consistent names and structure

If the criteria above do not decide it, choose in this order: easier to reverse, the existing way, simpler.

When recording a decision, write the number and name of the criterion you applied (example: decision criterion 6 (scope of change)).

## When to escalate

Even for P3–P5, do not decide and raise it as a Decision in these cases.

- Deciding requires changing the spec or what the maintainer confirmed.
- It changes a promise to users or a result users experience.
- Two of decision criteria 1–3 conflict with each other.
- Reversing it requires a change on the users' side.
