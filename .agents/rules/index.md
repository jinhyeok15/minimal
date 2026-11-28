# List of rules

The list of this repository's rules. Which rules a skill or agent reads is decided not in this file but in `metadata.rules` of each definition's frontmatter.

```yaml
metadata:
  rules: "git.md spec-folder.md"
```

- `metadata.rules` is a string of file names in `.agents/rules/` separated by spaces, because the values of `metadata` are strings in the Agent Skills specification.
- A skill reads the rules listed in its own `metadata.rules` when it starts. For an agent, the list is put into its generated files as a "Rules" section, and in Claude Code a hook (`.claude/hooks/inject-rules.py`) injects their content.
- Do not write the names of project rules in skill and agent bodies, because the content and number of rules differ by project.
- `python3 scripts/validate.py` checks the format of `metadata.rules`, missing files, and rules missing from this list.

## Rules

| File | Scope | Content |
|---|---|---|
| `git.md` | Common | Branches, commits, docs and rules changes |
| `github.md` | GitHub | PRs, features and the Project, review threads, referring to work, comment authors and trust |
| `spec-folder.md` | Common | Spec folders, work units, decisions in plan.md |
| `priority.md` | Common | Priority of decision items (P1–P5), labels, decision criteria |
| `issue.md` | GitHub | Writing issues (decision, measurement and pending approval issues) |

- Common: rules used in any project.
- GitHub: read only by skills and agents that use the GitHub way of working (PRs, issues, Milestones, the Project). A project that does not use GitHub can delete these rules together with the skills and agents that list them in `metadata.rules`.

`docs.md` is the documentation rule that applies only to the README and `docs/` of this boilerplate repository. It is not put in `metadata.rules` and is not installed into other projects.

## Project rules

Add project rules (implementation order, code rules, verification tests, etc.) to the table above with the scope `Project`, and add their names to `metadata.rules` of the definitions that need them. Examples are in `examples/project-rules/`.

| Agent | Project rules to add |
|---|---|
| `implementer` | Implementation order, code and test rules |
| `reviewer` | Code and test rules |
| `tester` | Verification test rules |
