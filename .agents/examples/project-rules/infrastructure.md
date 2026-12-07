---
paths:
  - "<infrastructure code directory>/**"
---

# Infrastructure rules

> An example template. Copy it into `.agents/rules/`, replace `<...>` for your project, and add it to the rules table of `index.md` and to `metadata.rules` of the implementer and reviewer definitions.

Apply when changing infrastructure.

- **Infrastructure as code**: manage infrastructure as code in `<infrastructure code directory>` with `<infrastructure tool>`. Do not change it by hand in a console.
- **Traceable deployment**: deploy infrastructure changes only through a flow whose history can be traced, such as `<deployment flow, such as a PR merge running the pipeline>`.
