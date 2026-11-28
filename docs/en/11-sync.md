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

## Validate

The validation script checks the whole repository, including sync state. Run it before opening a PR; CI (`.github/workflows/validate.yml`) runs it too.

```bash
python3 scripts/validate.py
```

| Check | What it covers |
|---|---|
| Common definitions | Frontmatter format, skill name equals folder name, description length (1–1,024 characters), `SKILL.md` at most 500 lines, no tool-only fields in common definitions |
| Rule tables | Every rule is listed in `index.md`; every rule, skill and agent in the tables exists |
| Mappings | `mapping.json` names only existing skills and agents |
| Links | Relative Markdown links and `#anchors` exist |
| Languages | Every document exists in every language, the first-line language switch, body links stay in the same language |
| Hook | Rules injected per agent are at most 10,000 characters |
| Sync | Generated files match the source (`sync.py --check`) |

---

Previous: [10. How does each tool behave?](10-platforms.md) · Next: [12. I want to add rules or tools](12-extending.md)
