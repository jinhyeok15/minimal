# Priority and decision rules

The priority of decision items raised in reviews, and the criteria for choosing what the agent decides. The same criteria are used in every project.

Decide the priority with the question below.

> If this change ships as is, does it behave as its users expect?

Who the users are differs by project: clients that call an API, users of a screen, developers who call a library, operators who run a tool, and so on.

## Priority

| Level | Criterion | Decided by | Handling |
|---|---|---|---|
| P1 | It does not work correctly if shipped. A function fails or hangs, a wrong result is shown as if correct, data is lost or corrupted, a security problem | Maintainer | Issue |
| P2 | It works, but the maintainer must decide. A behaviour or format users see was decided without a basis, specs disagree and one must be chosen, a decision hard to reverse, an item that needs verification or measurement | Maintainer | Issue |
| P3 | An internal decision invisible to users. Duplication, names, structural exceptions, test gaps, log formats | Agent | Decided by the decision criteria |
| P4 | An improvement suggestion. No deadline | Agent | Recorded |
| P5 | Recorded only. Differences in document notation, things already resolved | Agent | Recorded |

- When unsure between two levels, choose the higher one.
- Attach P1 only when there is a reproduction condition (the input or situation in which it fails).
- An item that needs verification or measurement is P2. Work does not stop even if it cannot be measured.
- An implementation that disagrees with the spec or with what the maintainer confirmed is not a decision item but a required fix.

## Labels

Issues get a priority label.

| Level | Label |
|---|---|
| P1 | `blocker` |
| P2 | `critical` |

P3–P5 do not open issues, so they have no priority label. A PR with at least one P3–P5 decision item gets the `agent-decision` label.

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

Even for P3–P5, do not decide and raise it to P2 in these cases.

- Deciding requires changing the spec or what the maintainer confirmed.
- Two of decision criteria 1–3 conflict with each other.
- Reversing it requires a change on the users' side.
