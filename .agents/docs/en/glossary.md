**English** | [한국어](../ko/glossary.md)

# Appendix. What do the terms mean?

The terms used in the documentation.

## Way of working

| Term | Meaning |
|---|---|
| Decision criteria | The order the AI follows when deciding P3–P5: spec, correctness, compatibility, operational stability, performance, scope of change, maintainability |
| Maintainer (관리자) | The person who decides the work and reviews the decisions the AI raises as issues. Skill and agent documents call you this |
| Rules | The working rules in `.agents/rules/`. The AI follows them; you use them as review criteria |
| Agent account | The GitHub account the AI uses (`gh api user`). It may be the same as yours |
| Maintainer account | A GitHub account with `admin` permission on the repository |
| Skill | A procedure you run, by name or in words |
| Stacked work | Work that depends on the result of earlier work. Its branch name starts with a number |
| Spec | The document (`plan.md`) with a work item's goal, scope, acceptance criteria and decisions |
| Pending approval | Work with nothing to decide that the AI runs only with your approval, such as re-initializing a local database or publishing externally |
| Agent (subagent) | An AI worker a skill delegates to: implementer, tester, reviewer, issuer |
| Use-case test | The test that finally verifies each feature's use cases. The tester runs it for every PR, and it is the only test in CI. What to run is defined in the project rules |
| Acceptance criteria | The conditions for calling a work item done, written in `plan.md` |
| Workflow | An order in which several skills and agents follow one another, in `.agents/workflows/` |
| Priority (P1–P5) | How serious a review finding is. You handle P1/P2; the AI decides P3–P5 |
| Decision, Check | Kinds of review findings you handle as issues. A Decision needs your choice; a Check is a setting or check a deployment needs that only you can do |
| Approach | The section of `plan.md` with the software design of the work. You approve it by merging the spec PR |
| Follow-up spec | A spec that turns a review fix into a new work item when the fix overlaps later branches of a stack |
| `agent-decision`, `blocker`, `critical`, `needs-decision`, `needs-check`, `pending-approval` | Labels for PRs with AI decisions, P1 issues, P2 issues, decision issues, check issues and pending approval issues |
| allow, deny | A tool's permission rules. allow runs without a prompt; deny blocks |
| feature | A bundle of work handled together. One repository Milestone, created by you with `feature-open`. It has a title and an id (Milestone number) |
| Milestone | A GitHub unit that groups issues and PRs, with a title, description and progress, and can be opened or closed. Used as a feature here |
| Orchestrator | The main session that ran the `implement` skill. It runs the agents in turn and reports the work PRs to merge |
| issuer | The agent that groups findings the reviewer marked P1, P2, Decision or Check into issues |
| Iteration | The sprint period field of a GitHub Project. You set it yourself |
| stacked PR | A PR that targets the previous number's branch. Merged in order, starting from the first |

## Structure

| Term | Meaning |
|---|---|
| Common definitions (source) | `AGENTS.md` and `.agents/`. Kept once, independent of tools |
| Single source of truth | Writing something in one place only; other places import it or are generated from it |
| Sync | Regenerating the generated files from the source with `.agents/scripts/sync.py` |
| Generated file | A file created by the sync script. It starts with its source path and is never edited directly |
| Tool (platform) | A program that runs agents, such as Claude Code, Codex or Gemini CLI |
| Adapter | Code that converts common definitions into a tool's format, in `.agents/adapters/<tool>/` |
| Compatibility layer | The folders a tool reads (`.claude/`, `.codex/`, `.gemini/`) |
| `AGENTS.md` | A common instruction file name read by many AI tools. See [agents.md](https://agents.md/) |
| Agent Skills | The open specification for skill folders and `SKILL.md`. See [agentskills.io](https://agentskills.io/specification) |
| frontmatter | YAML properties between `---` lines at the top of a Markdown file |
| manifest | The record of files the sync script created and their hashes (`.<tool>/.sync-manifest.json`) |
| settings.json | The file with the tool that runs each agent and tool-only values (`.agents/settings.json`) |
| effort | How much a model reasons before it answers. A higher value takes more time and tokens |
| `metadata.rules` | The frontmatter field of a skill or agent that lists the rules it reads, as file names separated by spaces |
| Merged file | A file you own in which sync manages only one setting, such as `context.fileName` in `.gemini/settings.json` |

---

Previous: [12. I want to add rules or tools](12-extending.md) · Start: [README](../../../README.md)
