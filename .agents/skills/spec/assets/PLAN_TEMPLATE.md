# <work>

## Overview

- Work branch: `<type>/<work>`
- Branch origin: `dev` or the previous number's work branch
- Written: YYYY-MM-DD

## Goal

Write what is done and why, in 2–3 sentences.

## Scope

- Included:
- Excluded:

## Targets

- Work with a specification: list of target items of the specification (API operations, etc.)
- Otherwise: target modules or features

## Approach

The software design of the work: how the code of this repository changes, and why ("Approach in plan.md" of `.agents/rules/spec-folder.md`). Not a summary of the specification. Write in sentences, not tables, and add a diagram where the rules call for one. Leave out a part the work does not have.

### Current structure

What the code this work touches does today, by file and feature, and what it lacks.

### Modules and responsibilities

What each module is responsible for after the change, what it does not know about, and which modules it depends on.

### State and flow

The states and what moves one to another, and the order of a request through the modules, including failures.

### Data and API

New or changed endpoints and stored data: what each request, response and field is for, and when data is deleted.

### Changes to existing code

Which feature of which file changes, how, and what else uses it.

### Alternatives considered

Other designs, and why they were not chosen.

## Files to change

- `path`: what is added, changed or removed

## Acceptance criteria

- [ ]

## Tests

Test writing rules follow the project rules. Write only the situations to test below. For use-case tests, write the input and expected result of each situation.

- Use-case tests:

## Decisions

Write the values and behaviours decided while writing the spec because the specification does not have them. Write only decisions the maintainer confirmed, each with `(confirmed by maintainer)`, background and reason. The format follows "Decisions in plan.md" of `.agents/rules/spec-folder.md`. If none, write "None".

## Expected size of change

Number of lines, excluding generated code and the specification. It is only a guide.

## References

List of additional documents in the same folder. If none, write "None".
