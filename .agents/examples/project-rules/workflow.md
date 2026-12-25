---
paths:
  - "<source directory>/**"
---

# Implementation order

> An example template. Copy it into `.agents/rules/`, replace `<...>` for your project, and add it to the rules table of `index.md` and to `metadata.rules` of `.agents/agents/implementer.md`.

The order followed when implementing one work item of a spec, by "Approach" of its `plan.md`. Do not follow this order in the spec step (writing plan.md).

Each commit keeps the build and features working (`git.md`, commits). Do not commit failing tests on their own.

1. **Interfaces and unit tests**: define input and output types and the interfaces of dependencies from the specification. Write unit tests with fake dependencies before the implementation.
2. **Implementation**: implement until the unit tests pass with `<unit test command>`, and commit the unit tests together with the implementation. Unit tests run only locally; do not add them to CI.
3. **Remaining layers**: write `<the project's layer order, such as the storage layer and handlers>` in turn, committing per layer. Commit generated code separately from the rest.
4. **Use-case tests**: write use-case tests as in `use-case-test.md`, taking the cases from "Tests" of `plan.md`. Do not run them; only check them with `<compile or static check command>`.
5. **Self-checks**: run all of the following.
   - `<format check command>`, `<static analysis command>`
   - Check with `git status` that you changed no file missing from "Files to change" in `plan.md`.

## Size of change

Count the size of change excluding generated code and `specs/`. The expected size of change in `plan.md` is only a guide, so do not stop even if it is exceeded. If it is exceeded by a lot, write the reason in the PR body.

```bash
git diff --numstat <PR target branch>...HEAD -- . ':(exclude)<generated code path>' ':(exclude)specs'
```
