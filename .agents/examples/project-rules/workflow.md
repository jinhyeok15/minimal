---
paths:
  - "<source directory>/**"
---

# Implementation order

> An example template. Copy it into `.agents/rules/`, replace `<...>` for your project, and add it to the rules table of `index.md` and to `metadata.rules` of `.agents/agents/implementer.md`.

The order followed when implementing one work item of a spec. Do not follow this order in the spec step (writing plan.md).

The first commit of a work branch is a failing unit test (red). Commit at each step so the commit history alone shows the order red → green → implementation.

1. **Red**: define input and output types and the interfaces of dependencies from the specification, and make the target function return only a zero value or a not-implemented error. Write unit tests with fake dependencies. Take the cases from "Tests" of `plan.md`. Check the failure with `<unit test command>` and commit. Write the names of the failing tests in the body of the commit message.
2. **Green**: implement until the unit tests pass, and commit.
3. **Remaining layers**: write `<the project's layer order, such as the storage layer and handlers>` in turn, committing per layer. Commit generated code separately from the rest.
4. **Verification tests**: write verification tests as in `verification-test.md`. Do not run them; only check them with `<compile or static check command>`.
5. **Self-checks**: run all of the following.
   - `<format check command>`, `<static analysis command>`
   - Check with `git status` that you changed no file missing from "Files to change" in `plan.md`.

## Size of change

Count the size of change excluding generated code and `specs/`. The expected size of change in `plan.md` is only a guide, so do not stop even if it is exceeded. If it is exceeded by a lot, write the reason in the PR body.

```bash
git diff --numstat <PR target branch>...HEAD -- . ':(exclude)<generated code path>' ':(exclude)specs'
```
