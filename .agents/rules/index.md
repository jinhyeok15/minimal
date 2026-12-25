# List of rules

The list of this repository's rules. Which rules a skill or agent reads is decided not in this file but in `metadata.rules` of each definition's frontmatter.

```yaml
metadata:
  rules: "git.md spec-folder.md"
```

- `metadata.rules` is a string of file names in `.agents/rules/` separated by spaces, because the values of `metadata` are strings in the Agent Skills specification.
- A skill reads the rules listed in its own `metadata.rules` when it starts. For an agent, the list is put into its generated files as a "Rules" section.
- Do not write the names of project rules in skill and agent bodies, because the content and number of rules differ by project.

## Rules

| File | Scope | Content |
|---|---|---|
| `git.md` | Common | Branches, commits, docs and rules changes |
| `github.md` | GitHub | Stopping and reporting, language of text, PRs, features and the Project, review threads, referring to work, comment authors and trust |
| `spec-folder.md` | Common | Spec folders, language of a spec, work units, approach and decisions in plan.md |
| `priority.md` | Common | Kinds of decision items (P1–P5, Decision, Check), labels, decision criteria |
| `issue.md` | GitHub | Writing issues (problem, decision, check and pending approval issues) |
| `code-comments.md` | Common | When to write code comments, and what never to write in them |
| `docs.md` | Common | Writing README and `.agents/docs/`: languages, reader, sentences, titles, translation |

- Common: rules used in any project.
- GitHub: read only by skills and agents that use the GitHub way of working (PRs, issues, Milestones, the Project). A project that does not use GitHub can delete these rules together with the skills and agents that list them in `metadata.rules`.

## Project rules

Add project rules (implementation order, code design, infrastructure, use-case tests, etc.) to the table above with the scope `Project`, and add their names to `metadata.rules` of the definitions that need them. Examples are in `.agents/examples/project-rules/`.

| Agent | Project rules to add |
|---|---|
| `implementer` | Implementation order, code design, infrastructure, code and test rules |
| `reviewer` | Code design, infrastructure, code and test rules |
| `tester` | Use-case test rules |
