**English** | [한국어](../ko/08-skills-and-agents.md)

# 08. When are skills and agents used?

A skill is a procedure you run; an agent is an AI worker a skill delegates to. The sources are in `.agents/skills/` for skills and `.agents/agents/` for agents.

## Skills

| Skill | How to run | What it does | When |
|---|---|---|---|
| `prepare-spec` | Ask in words, e.g. "plan the work" | Splits the work into work units and confirms them. Creates no files | After uploading a to-do document |
| `feature-open` | `feature-open <feature title> [goal]` | Creates the feature as a Milestone and tells you its title and id (Milestone number) | When starting a new bundle of work ([chapter 05](05-new-feature.md#1-create-a-feature)) |
| `spec` | `spec <feature id or title> [work]` | Creates spec branches, `plan.md`, spec changes and spec PRs, and adds them to the feature | After confirming the work list |
| `orchestrate` | `orchestrate [work \| all]` | Implements via implementer → tester → reviewer, raises issues via issuer, merges and reports | After merging spec PRs |
| `github-comments` | `github-comments <PR or issue number>` | Answers your comments. On a PR it applies fixes; on an issue it turns the confirmed decision into a follow-up spec PR. The AI tells PRs and issues apart from the number alone | After commenting on a PR or issue ([chapter 06](06-review-issues.md#review-issues)) |
| `feature-close` | `feature-close <feature id or title>` | Shows the decisions the AI made, cleans up what you confirmed, leaves a summary in the Project and closes the Milestone | When finishing a feature ([chapter 06](06-review-issues.md#check-the-decisions-the-ai-made)) |
| `github-setup` | `github-setup` | Checks and fixes the GitHub settings this workflow needs | Once, at the start ([chapter 01](01-setup.md#set-up-github)) |
| `write-docs` | Ask in words, e.g. "fix the README" | Discusses changes to README, docs, rules, skills, agents and settings, and once confirmed applies them on a `docs/<work>` branch and opens a PR | When you want to change docs or rules ([chapter 04](04-branches.md#when-changing-docs-and-rules)) |

`feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close` and `github-setup` change branches, PRs, issues or repository settings. So the AI is blocked from running them on its own based on the conversation. You must run them yourself by name.

The order of use is in [chapter 05](05-new-feature.md) and [chapter 06](06-review-issues.md).

## Running skills

| Tool | Run directly | Blocking automatic invocation |
|---|---|---|
| Claude Code | Write the name and arguments after `/`, e.g. `/orchestrate all` | `disable-model-invocation: true`. The AI does not see these skills in its list (verified) |
| Codex | Ask with the skill name and arguments | `policy.allow_implicit_invocation: false` in `agents/openai.yaml` (per official docs, not run) |
| Gemini CLI | Ask with the skill name and arguments | No documented per-skill setting. Relies on the skill description "Use only when the maintainer runs it directly" |

## Agents

`orchestrate` runs the agents. The implementer, tester and reviewer run for every work item; the issuer runs after all work items are done. You never call them directly.

| Agent | What it does | What it does not do |
|---|---|---|
| implementer | Implements one spec work item in the rules' implementation order, then commits, pushes and opens a PR | Work outside the spec, changing the spec, changing README, docs or agent definitions, approving or merging |
| tester | Runs the verification tests and leaves the result as a PR comment | Changing files, fixing failures |
| reviewer | Reviews against the spec, acceptance criteria and rules, and leaves a verdict. Gives each finding a priority and decides P3–P5 itself in replies | Changing files, running tests, approving or merging |
| issuer | Groups findings the reviewer marked P1/P2 into issues of the same feature | Changing files, changing priorities, approving or merging |

The rules each agent reads at start are in `metadata.rules` of its definition in `.agents/agents/`. Sync turns that list into a "Rules" section of every generated agent file, so agents read the same rules in every tool. In Claude Code, a hook also injects them in advance ([chapter 10](10-platforms.md#claude-code)). The list of all rules is [.agents/rules/index.md](../../rules/index.md).

## Project skills

Work needed only by one project (starting the local environment, loading data, etc.) belongs in a project skill. A template is in [.agents/examples/project-skills/project-ops/SKILL.md](../../examples/project-skills/project-ops/SKILL.md) ([chapter 12](12-extending.md#i-want-to-add-a-project-skill)).

---

Previous: [07. What do I do when work stops?](07-troubleshooting.md) · Next: [09. What are the common rules?](09-rules.md)
