**English** | [한국어](../ko/01-setup.md)

# 01. What do I need before I start?

Follow this chapter to create a new repository from this boilerplate, or install it into an existing project, and get ready to work with AI.

## Tools to install

| Tool | Used for | Check |
|---|---|---|
| Git | Everything | `git --version` |
| [GitHub CLI](https://cli.github.com/) (`gh`) | Branches, PRs and issues | `gh --version` |
| Python 3.9 or later | Sync, validation and install scripts, the Claude Code hook. Standard library only | `python3 --version` |
| At least one AI tool | Running skills and agents | See below |

| Tool | Check | Details |
|---|---|---|
| [Claude Code](https://code.claude.com/docs) | `claude --version` | [Chapter 10](10-platforms.md#claude-code) |
| [OpenAI Codex](https://developers.openai.com/codex) | `codex --version` | [Chapter 10](10-platforms.md#openai-codex) |
| [Gemini CLI](https://geminicli.com/docs/) | `gemini --version` | [Chapter 10](10-platforms.md#gemini-cli) |

## Start a new repository

You can use this repository as a GitHub Template Repository. Click **Use this template** on the repository page to create a new repository with the same structure. The template already contains the generated files, so Claude Code, Codex and Gemini CLI read the common definitions right after you create it.

After creating the repository, replace the files that describe this boilerplate with your project's own.

- `README.md`, `README.ko.md`, `docs/`: replace them with your project's documentation.
- `LICENSE`: replace it with your project's license.
- `examples/`: move the templates you need, then you can delete it ([chapter 12](12-extending.md)).

## Install into an existing project

The install script copies only the agent definitions and the compatibility layer. If your project already has a file with the same name, it does not overwrite it and reports it as `skip`. Merge those files yourself.

```bash
git clone https://github.com/jinhyeok15/minimal.git
python3 minimal/scripts/install.py <path to your project> --dry-run
python3 minimal/scripts/install.py <path to your project>
```

- With `--dry-run`, it only lists the files it would copy or skip, and changes nothing.
- Copied: `AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/settings.json`, `.claude/hooks/`, `adapters/`, `scripts/`
- Not copied: README, `docs/`, `examples/`, `LICENSE`, CI, `scripts/install.py`, `scripts/check_docs.py` and the documentation rule `.agents/rules/docs.md`. They serve only this boilerplate, so your README and docs keep their own rules.
- If your project has `.gemini/settings.json`, sync adds `AGENTS.md` to `context.fileName` and keeps every other setting. If the file has comments or cannot be read, sync leaves it untouched and tells you what to add ([chapter 10](10-platforms.md#gemini-cli)).
- After copying, it runs `scripts/sync.py` in your project to create the generated files ([chapter 11](11-sync.md)).

If `AGENTS.md`, `CLAUDE.md` or `.claude/settings.json` already exists, it is skipped, and the script prints what to merge. Add the two lines below to your existing `CLAUDE.md`, merge the content of this boilerplate's `AGENTS.md` into your `AGENTS.md`, and merge `hooks.SubagentStart` and the `permissions` entries into your `.claude/settings.json`.

```text
@AGENTS.md
@.agents/rules/git.md
```

Updating is not automatic. Running `install.py` again copies only files your project does not have yet, and never changes existing files. Compare changed files with the new boilerplate yourself, for example with `diff -r`.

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

The validation script checks the common definitions, the rules they reference and the generated files at once. It does not check your README or docs. When it prints `ok`, you are ready.

```bash
python3 scripts/validate.py
```

---

Next: [02. How is the repository organized?](02-architecture.md)
