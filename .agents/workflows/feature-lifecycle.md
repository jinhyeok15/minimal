# Feature lifecycle

The flow of the maintainer and skills from opening one feature until wrapping it up. The procedure of each step is in its skill; this document fixes only the order and what is handed over.

## Flow

| Order | Run | By | Result | Handed to the next step |
|---|---|---|---|---|
| 1 | `feature-open` | Run by the maintainer | Milestone | Feature title and id |
| 2 | `prepare-spec` | Requested by the maintainer | Confirmed work list (no file changes) | Work list |
| 3 | `spec` | Run by the maintainer | Spec branches, `plan.md`, spec PRs | Spec PRs. The maintainer reviews them and merges them into dev |
| 4 | `orchestrate` | Run by the maintainer | Work PRs, issues, pending approvals ([task pipeline](task-pipeline.md)) | Work PRs. The maintainer reviews them and merges them into dev, starting from the lowest number |
| 5 | `github-comments` | Run by the maintainer after commenting on issues or PRs | Replies, fixes, follow-up spec PRs | Follow-up spec PRs. Repeat 3–5 |
| 6 | `feature-close` | Run by the maintainer | Remaining decisions checked, Project status update, Milestone closed | Nothing |

## Rules

- Issues raised in a feature and their follow-up work are all finished in the same feature. Never move them to another feature.
- Skills that change branches, PRs, issues or repository settings (`feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close`, `github-setup`) are used only when the maintainer runs them explicitly. Where a tool supports a setting that blocks automatic invocation, block it (the tool sections of `.agents/settings.json`).
- Docs and rules changes are made separately from this flow with `write-docs` (`git.md`, docs and rules changes).
- Run `github-setup` once when you first use the repository.
