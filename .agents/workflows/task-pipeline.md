# Task pipeline

The agent collaboration flow that turns one spec into a mergeable PR. The `implement` skill runs this flow. It does not prescribe a tool: each agent runs with the tool set for it in `.agents/settings.json` ("Running an agent" below).

## Participants

| Participant | Definition | Receives | Returns |
|---|---|---|---|
| Orchestrator | The main session (`implement` skill) | The maintainer's request to run | Final report |
| implementer | `.agents/agents/implementer.md` | Work branch, PR target branch, spec folder path. For a fix request, the PR number and what to fix | PR URL, unit test results, size of change, items for the maintainer to decide |
| tester | `.agents/agents/tester.md` | PR number, work branch | Verdict (pass, fail, stopped), counts, comment URL |
| reviewer | `.agents/agents/reviewer.md` | PR number, spec folder path | Verdict, number of required fixes, number of decision items by kind, issue thread URLs (P1, P2, Decision and Check) |
| issuer | `.agents/agents/issuer.md` | Feature title and id, list of work PR numbers, list of issue thread URLs the reviewer reported | Opened issues, items added to existing issues, threads not handled |

- Agents are started fresh for each work item. Do not hand over the whole conversation; pass only what they "receive" and the limits of the environment, such as what must not be touched. Never add checks that the spec and the rules do not have.
- The reviewer never reuses the agent used for implementation, because it must review with a fresh context.
- Send fix requests to the same implementer. If the environment cannot reuse an agent that has finished, or the work was resumed, pass a new implementer what it "receives" plus the PR number and what to fix.

## Running an agent

Before running an agent, read its run setting.

```bash
python3 .agents/scripts/run_agent.py --show <agent>
```

- **`tool` is the tool the Orchestrator runs in**: run the agent as a subagent. If `model` or `effort` is set, run it with those values where the tool lets a subagent take them.
- **`tool` is another tool**: write what the agent receives to `.runtime/<agent>-input.md` and run the agent with the script. Take `report` of its output as what the agent returns. If `ok` is false, running the agent failed ("Stopping and skipping").

  ```bash
  python3 .agents/scripts/run_agent.py <agent> --input .runtime/<agent>-input.md
  ```

An agent run with the script finishes after one reply and cannot be reused. Pass a fix request to a new implementer, as below.

## Flow of one work item

```text
implementer ──PR──> tester ──pass──> reviewer ──pass──> remove spec folder
     ^                 │                 │
     └────fail─────────┘                 │
     └────changes needed────────────────┘
          (required fixes, P3 fix requested)
```

1. When the implementer creates the PR, the Orchestrator sets the feature on the PR and adds it to the Project.
2. The tester runs the use-case tests. If they fail, pass the failure to the implementer, receive the fix commit, then run the tester again.
3. The reviewer reviews. If the verdict is "changes needed", pass the required fixes to the implementer, receive the fix commit, then run the tester and the reviewer again in turn.
4. Fix requests are at most 2 each for use-case tests and for review. Count them per work item. For resumed work, start counting from the failed tester comments and "changes needed" reviews (agent comments only) already on the PR.

## Resuming

When `implement` continues an open work PR, decide the step to start from by the PR's current head commit. Look only at agent comments (`github.md`, comment authors and trust) among the PR's comments and reviews.

| PR state | Start from |
|---|---|
| No tester result for the head commit | tester |
| The tester result for the head commit is a failure | Fix request to the implementer |
| The tester result for the head commit is a pass, and there is no reviewer review | reviewer |
| The reviewer verdict for the head commit is "changes needed" | Fix request to the implementer |
| The reviewer verdict for the head commit is "pass" | Remove spec folder |

- A tester result is a tester comment whose "Commit run" is the head commit. A reviewer review is a review whose `commit_id` is the head commit. These results count as checked agent results (`github.md`, the exception for resuming work).
- If the local working tree has uncommitted changes, do not resume; pause and tell the maintainer.

## After all work items are done

```text
issuer (per feature) → pending approval issues → final report
```

## Progress rules

- When you receive an agent's report, run the next step right away in the same turn. Never end the turn after only receiving a report.
- Whether you ran one work item or several, give the final report to the maintainer and wait only after the last work item is done.
- The only cases for stopping before then are those in "Stopping and skipping" below.
- While running, announce the current work number and step in one line whenever the step changes.

## Stopping and skipping

Handle failures by their cause as below. The Orchestrator never fixes code, specs, the specification or merge conflicts itself.

| Cause | Handling |
|---|---|
| Running the agent itself failed (timeout, lost connection, etc.), and the local working tree has no leftover changes | Run that agent once more with the same input. If it fails again, handle it as "did not pass" |
| The PR's feature, Project or target branch is missing or wrong | The Orchestrator fixes it with the commands in `github.md` |
| Did not pass: the implementer or tester stopped and reported, it still did not pass after more than 2 fix requests, or the spec or the specification must change | Handle it as in "Single work item" and "Stacked work, full run" below |

- **Single work item**: pass the reason to the maintainer and wait for instructions.
- **Stacked work, full run**: do not stop. Skip that work item and the later-numbered work items that continue it, then continue with the next spec. Gather the skipped work items and reasons in the final report. Leave the branches and PRs of skipped work items as they are.

The cases below are exceptions. Whether a single work item or a full run, do not skip; pause the work and ask the maintainer, and continue once you receive approval or action.

- When the verification environment, such as a local DB, is off or unreachable. Do not turn it on yourself; ask for it to be started.
- When a pending approval item must be run before the next work item can proceed
- When a command is denied by permissions, or the GitHub API returns 403 or 429 (`github.md`, stopping and reporting).

## Human approval

- The maintainer merges the work PRs listed in the final report (`github.md`, PRs).
- Work with nothing to decide that cannot run without the maintainer's approval (publishing externally, deleting data, etc.) is gathered as pending approval in the final report.
