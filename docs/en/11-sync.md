**English** | [한국어](../ko/11-sync.md)

# 11. How do I sync the settings?

After changing the common definitions (`.agents/`) or `adapters/*/mapping.json`, run the sync script to apply the change to each tool's files. The script gives the same result however often you run it, and never overwrites files you created yourself.

## Sync

```bash
python3 scripts/sync.py
```

| Option | What it does |
|---|---|
| (none) | Creates, updates or deletes the generated files of every adapter |
| `--provider claude` | Syncs only the given adapter. Can be repeated |
| `--check` | Changes nothing. If anything would change, lists it and exits with 1 |
| `--force` | Also rewrites generated files that were edited by hand |

The output lists changed and skipped files per adapter.

```text
[claude] <N> change(s), 0 conflict(s)
  update .claude/agents/reviewer.md
[codex] 0 change(s), 0 conflict(s)
[gemini] 0 change(s), 0 conflict(s)
```

| Exit code | Meaning |
|---|---|
| 0 | Done. With `--check`, everything is up to date |
| 1 | A conflict left some files untouched. With `--check`, something is out of date |
| 2 | Bad input: an unknown adapter, a definition whose frontmatter cannot be read, or two adapters generating the same path |

## How your files are protected

`sync.py` records the files it creates, with their hashes, in a manifest per adapter.

| Adapter | Manifest |
|---|---|
| claude | `.claude/.sync-manifest.json` |
| codex | `.codex/.sync-manifest.json` |
| gemini | `.gemini/.sync-manifest.json` |

| Situation | Behaviour |
|---|---|
| The file does not exist | Creates it |
| The content is already the same | Does not rewrite it |
| In the manifest, with the recorded hash | Updates it from the source |
| A file not in the manifest is in the way | Skips it and reports `not created by sync` |
| In the manifest, but edited by hand | Skips it and reports `edited by hand`. `--force` rewrites it |
| The source was removed | Deletes the file only if it is in the manifest and unchanged. Empty folders are removed too |

If two adapters try to generate the same path, it stops without writing anything.

One file is managed differently: `.gemini/settings.json` stays your file. Sync only adds `AGENTS.md` to its `context.fileName` when that is safe. The file is never listed in a manifest, never deleted, and never rewritten by `--force`. If it cannot be changed safely, sync reports `not merged` with what to add by hand ([chapter 10](10-platforms.md#gemini-cli)).

## Frontmatter it can read

Common definitions are read with a small parser, not a full YAML parser. It reads the forms below and stops with the file path, line and reason for anything else, so nothing is dropped or changed silently.

| Form | Example |
|---|---|
| `key: value` | `name: spec` |
| Quoted values | `description: "Use when: ..."` |
| Lists | `paths:` followed by `  - "specs/**"` |
| One-level maps | `metadata:` followed by `  rules: "git.md"` |
| Block text | `description: >` or `|`, also `>-` and `|-`, followed by indented lines |

Flow collections (`[a, b]`, `{a: b}`), anchors, tags, comments after a value, and maps deeper than one level are not supported. Quote a plain value that contains `: ` or ` #`.

## Validate

The validation script checks the common definitions and the generated files. It runs in this boilerplate and in every project it is installed into. It does not look at your README or docs.

```bash
python3 scripts/validate.py
```

| Check | What it covers |
|---|---|
| Common definitions | Frontmatter format, skill name equals folder name, description length (1–1,024 characters), `SKILL.md` at most 500 lines, `metadata` values are strings, no tool-only fields in common definitions |
| Rule assignment | Every name in `metadata.rules` of agents and skills is an existing file in `.agents/rules/` |
| Rule list | `index.md` mentions every rule; every rule in its tables exists |
| Mappings | `mapping.json` names only existing skills and agents |
| File references | Relative links and `#anchors` inside `AGENTS.md` and `.agents/`, and `@` imports in `CLAUDE.md` |
| Hook | Rules injected per agent are at most 10,000 characters. Rules listed by path instead are reported as a note |
| Syntax | Generated JSON and Markdown frontmatter parse. TOML is parsed with Python 3.11 or later; with older Python it is reported as skipped. This checks syntax only, not whether a tool accepts the fields |
| Sync | Generated files match the source (`sync.py --check`) |

This boilerplate also checks its own documentation. This script is not installed into other projects.

```bash
python3 scripts/check_docs.py
```

| Check | What it covers |
|---|---|
| Links | Relative Markdown links and `#anchors` in `README*.md`, `docs/` and `examples/` |
| Languages | Every document exists in every language, the first-line language switch, body links stay in the same language |

Run both before opening a PR; CI (`.github/workflows/validate.yml`) runs `sync.py --check`, `validate.py` and `check_docs.py`.

---

Previous: [10. How does each tool behave?](10-platforms.md) · Next: [12. I want to add rules or tools](12-extending.md)
