**English** | [한국어](../ko/01-setup.md)

# 01. What do I need before I start?

Follow this chapter to get ready to work with AI in this project.

## Tools to install

| Tool | Used for | Check |
|---|---|---|
| Git | Everything | `git --version` |
| [GitHub CLI](https://cli.github.com/) (`gh`) | Branches, PRs and issues | `gh --version` |
| Python 3.9 or later | Sync and validation scripts, the Claude Code hook. Standard library only | `python3 --version` |
| At least one AI tool | Running skills and agents | See below |

| Tool | Check | Details |
|---|---|---|
| [Claude Code](https://code.claude.com/docs) | `claude --version` | [Chapter 10](10-platforms.md#claude-code) |
| [OpenAI Codex](https://developers.openai.com/codex) | `codex --version` | [Chapter 10](10-platforms.md#openai-codex) |
| [Gemini CLI](https://geminicli.com/docs/) | `gemini --version` | [Chapter 10](10-platforms.md#gemini-cli) |

## Trust the repository

Claude Code asks whether you trust the folder the first time you open it. The hooks and permission settings of this repository work only after you trust it. Other tools may also ask for trust before using a newly opened folder's settings. Follow the prompt on screen.

## Set up GitHub

The AI needs a few GitHub settings to open issues and merge PRs. You only need to set them once. Skip this section if you do not use the GitHub way of working ([chapter 12](12-extending.md#i-want-to-use-it-without-github)).

First, add the Project scope to GitHub CLI. It needs browser authentication, so run it yourself.

```bash
gh auth refresh -s project
```

For the rest, run the `github-setup` skill. The AI checks the settings and, after your approval, adds only what is missing.

| Setting | Why |
|---|---|
| Project | See features, issues and PRs in one place |
| Iteration field | Sets sprint periods. You enter the periods on GitHub yourself |
| Labels | `blocker`, `critical`, `agent-decision`, `pending-approval` |

If there is no `dev` branch, create it from `main`. Every work branch starts from `dev` ([chapter 04](04-branches.md)).

```bash
git switch -c dev && git push -u origin dev
```

## Check the installation

The validation script checks the common definitions, the rules they reference and the generated files at once. When it prints `ok`, you are ready. The documentation check script checks README and docs separately ([chapter 11](11-sync.md#validate)).

```bash
python3 scripts/validate.py
```

---

Next: [02. How are the agent documents managed?](02-architecture.md)
