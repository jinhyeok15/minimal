---
paths:
  - "<verification test directory>/**"
---

# Verification test rules

> An example template. Copy it into `.agents/rules/`, replace `<...>` for your project, and add it to the rules table of `index.md` and to `metadata.rules` of the implementer, reviewer and tester definitions.

Verification tests connect to a real runtime environment (a local DB, an emulator, etc.) and verify externally visible behaviour end to end. Write them so that, when reviewing a PR, the verification tests alone show which input gives which result.

## Running

```bash
<verification test command>
```

- The tester runs this command as is, on its own. Put the same command in the tool's permission settings (allow) so it runs without a prompt.
- To rerun only failed tests, add `<option that selects test names>`.
- Before running, `<runtime environment>` must be on and the needed data prepared. If it cannot connect, a test fails instead of being skipped.
- Tests read connection details from `<location of secret values>` themselves. Never print secret values in the shell.
- If they do not run in CI, say so. The tester runs them locally for every work item and leaves the result on the PR.

## Writing rules

- One test verifies only one situation.
- Directly above every test, write four lines: `Situation:`, `Verifies:`, `Input:`, `Result:`. Do not write internal implementation names; write the names and values of the specification.
- If a test must create data, create it so it can be reverted (transaction rollback, etc.). Never change prepared data.
