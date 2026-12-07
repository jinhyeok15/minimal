---
paths:
  - "<source directory>/**"
---

# Code design rules

> An example template. Copy it into `.agents/rules/`, replace `<...>` for your project, and add it to the rules table of `index.md` and to `metadata.rules` of the implementer and reviewer definitions.

Apply when designing and writing code.

- **Interfaces first**: design the interfaces (input and output types, the interfaces of dependencies) before the implementation.
- **Separate dependencies**: depend on interfaces, not on concrete implementations, so a dependency can be replaced without changing the code that uses it.
- **Only the methods you need**: add only the methods the current specification needs. Do not add methods for possible future use.
- **Layer cross-cutting features**: handle cross-cutting features such as logging, authentication, caching and retries in their own layer, apart from the business logic.
- **Modules that can be split out**: design each module so it could be split out as an open-source library. Do not let it depend on `<project-specific code, such as domain models and settings>`.
