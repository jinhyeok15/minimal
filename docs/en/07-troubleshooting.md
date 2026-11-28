**English** | [한국어](../ko/07-troubleshooting.md)

# 07. What do I do when work stops?

The AI stops and tells you when it hits a situation it must not resolve on its own. Check the reason and handle it as below.

## When the verification environment is unreachable

If the tester or implementer cannot reach the verification environment (a local database, etc.), it stops instead of turning the environment on itself. Turn it on and ask it to continue. Document how to turn the environment on in the project docs or a project skill ([chapter 12](12-extending.md#i-want-to-add-a-project-skill)).

In this case it waits instead of skipping, even when running several work items at once.

## When a permission prompt appears or a command is denied

The AI never works around a command denied by permissions; it stops.

- When a prompt appears, read the command and approve or deny it.
- Commands such as reading `.env` are blocked in the settings ([chapter 10](10-platforms.md#claude-code)). If you need them, run them in your terminal yourself.

## When implementation stops

The implementer stops and reports in these cases.

| Reason | What to do |
|---|---|
| The project rules have no implementation order | Add an implementation order rule ([chapter 12](12-extending.md#i-want-to-add-project-rules)) |
| It can only be implemented by changing the spec or `plan.md` | Decide whether to change the spec. If so, update the spec PR and run again |
| A file not listed in "수정할 파일" (files to change) of `plan.md` must change | Decide whether to add it to the files to change |
| A situation the rules say to stop at | Read the report and decide |

If the tester stops saying "the rules define no command for the verification tests", add a verification test rule.

## When orchestrate finds an existing work branch

If a work branch of the same name is already on GitHub, `orchestrate` checks its state instead of skipping it forever. It never deletes or overwrites the branch or the PR.

| State | What happens |
|---|---|
| An open PR opened by the AI's account | It continues from the step the PR has reached, judged from the tester and reviewer results for the latest commit |
| An open PR opened by another account | It is skipped and reported. It is someone else's work |
| The PR was merged | It is not run again |
| The PR was closed, or there is only a branch | It is skipped, and the AI asks you whether to continue on the branch or stop |

## When tests or review still fail after two fixes

- If you ran a single work item, it reports the reason and waits for your instruction.
- If you ran several, it skips that item and the items after it, then continues with the next spec. Skipped items and reasons are gathered in the final report. Their branches and PRs are kept.
- If only running the agent failed, such as a timeout, the AI runs it once more with the same input before treating it as a failure.

## When it says a decision is needed

When options diverge, the AI shows options and trade-offs without concluding. Pick one or suggest another way.

## When sync or validation fails

| Message | Cause | What to do |
|---|---|---|
| `skip ... (edited by hand)` | A generated file was edited by hand | Move the edit into the source (`.agents/` or `mapping.json`), then run `python3 scripts/sync.py --force` |
| `skip ... (not created by sync)` | A file you created is where a generated file should go | Move it into the source or rename it, then sync again |
| `skip .gemini/settings.json (not merged: ...)` | The file has comments, cannot be parsed, or has an unexpected type | Add `AGENTS.md` to `context.fileName` by hand, as the message shows |
| `metadata.rules: ... does not exist` | A definition lists a rule file that is not in `.agents/rules/` | Fix the name, or add the rule |
| `frontmatter: line <N>: ...` | The frontmatter uses a form the parser does not read | Rewrite it in a supported form ([chapter 11](11-sync.md#frontmatter-it-can-read)) |
| `out of date` | The source changed but was not synced | Run `python3 scripts/sync.py` |
| `missing translation` | A document of this boilerplate exists in only one language (`check_docs.py`) | Create it in the other languages too ([chapter 09](09-rules.md#docsmd)) |

When there is a conflict, `sync.py` exits with 1 and leaves the files untouched. Details are in [chapter 11](11-sync.md).

---

Previous: [06. How do I review issues raised by AI?](06-review-issues.md) · Next: [08. When are skills and agents used?](08-skills-and-agents.md)
