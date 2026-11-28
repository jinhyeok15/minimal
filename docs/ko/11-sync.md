[English](../en/11-sync.md) | **한국어**

# 11. 설정을 동기화하는 방법이 궁금해요

공통 정의(`.agents/`)나 `adapters/*/mapping.json`을 고친 뒤에는 동기화 스크립트를 실행해야 실행 환경별 파일에 반영돼요. 이 스크립트는 여러 번 실행해도 결과가 같고, 내가 직접 만든 파일은 덮어쓰지 않아요.

## 동기화하기

```bash
python3 scripts/sync.py
```

| 옵션 | 하는 일 |
|---|---|
| (없음) | 모든 어댑터의 생성 파일을 만들거나, 고치거나, 지워요 |
| `--provider claude` | 지정한 어댑터만 동기화해요. 여러 번 쓸 수 있어요 |
| `--check` | 아무것도 바꾸지 않아요. 바뀔 것이 있으면 목록을 보여 주고 1로 끝나요 |
| `--force` | 손으로 고친 생성 파일도 다시 써요 |

출력은 어댑터마다 바뀐 파일과 건너뛴 파일을 보여 줘요.

```text
[claude] <N> change(s), 0 conflict(s)
  update .claude/agents/reviewer.md
[codex] 0 change(s), 0 conflict(s)
[gemini] 0 change(s), 0 conflict(s)
```

| 종료 코드 | 뜻 |
|---|---|
| 0 | 끝났어요. `--check`면 모두 최신이에요 |
| 1 | 충돌이 있어 일부 파일을 건드리지 않았어요. `--check`면 최신이 아닌 것이 있어요 |
| 2 | 입력이 잘못됐어요. 모르는 어댑터, frontmatter를 읽을 수 없는 정의, 같은 경로를 만드는 두 어댑터예요 |

## 내 파일을 지키는 방법

`sync.py`는 자기가 만든 파일을 해시와 함께 어댑터마다 manifest에 기록해요.

| 어댑터 | manifest |
|---|---|
| claude | `.claude/.sync-manifest.json` |
| codex | `.codex/.sync-manifest.json` |
| gemini | `.gemini/.sync-manifest.json` |

| 상황 | 동작 |
|---|---|
| 파일이 없음 | 새로 만들어요 |
| 내용이 이미 같음 | 다시 쓰지 않아요 |
| manifest에 있고 기록한 해시와 같음 | 원본 내용으로 고쳐요 |
| manifest에 없는 파일이 이미 있음 | 건너뛰고 `not created by sync`로 알려요 |
| manifest에 있지만 손으로 고침 | 건너뛰고 `edited by hand`로 알려요. `--force`를 붙이면 다시 써요 |
| 원본이 사라짐 | manifest에 있고 바뀌지 않은 파일만 지워요. 빈 폴더도 정리해요 |

두 어댑터가 같은 경로의 파일을 만들려고 하면 아무것도 쓰지 않고 멈춰요.

`.gemini/settings.json` 하나는 다르게 다뤄요. 이 파일은 내 파일로 남아요. 동기화는 안전할 때만 `context.fileName`에 `AGENTS.md`를 더해요. manifest에 기록하지 않고, 지우지 않고, `--force`로도 다시 쓰지 않아요. 안전하게 바꿀 수 없으면 `not merged`로 알리면서 직접 더할 내용을 보여 줘요([10장](10-platforms.md#gemini-cli)).

## 읽을 수 있는 frontmatter

공통 정의는 전체 YAML 파서가 아니라 작은 파서로 읽어요. 아래 형식을 읽고, 그 밖의 형식은 파일 경로, 줄, 이유를 알리며 멈춰요. 그래서 내용이 조용히 빠지거나 바뀌지 않아요.

| 형식 | 예 |
|---|---|
| `key: value` | `name: spec` |
| 따옴표로 감싼 값 | `description: "Use when: ..."` |
| 목록 | `paths:` 다음 줄에 `  - "specs/**"` |
| 한 단계 맵 | `metadata:` 다음 줄에 `  rules: "git.md"` |
| 블록 문자열 | `description: >`나 `|`, `>-`, `|-` 다음 줄에 들여 쓴 내용 |

`[a, b]`, `{a: b}` 같은 흐름 형식, 앵커, 태그, 값 뒤의 주석, 두 단계 이상의 맵은 읽지 않아요. `: `나 ` #`가 들어간 값은 따옴표로 감싸세요.

## 검증하기

검증 스크립트는 공통 정의와 생성 파일을 확인해요. 이 보일러플레이트에서도, 설치한 모든 프로젝트에서도 실행돼요. 내 README와 docs는 보지 않아요.

```bash
python3 scripts/validate.py
```

| 검사 | 확인하는 것 |
|---|---|
| 공통 정의 | frontmatter 형식, 스킬 이름과 폴더 이름 일치, 설명 길이(1~1,024자), `SKILL.md` 500줄 이하, `metadata` 값이 문자열인지, 공통 정의에 실행 환경 전용 필드가 없는지 |
| 규칙 배정 | 에이전트와 스킬의 `metadata.rules`에 적힌 이름이 모두 `.agents/rules/`에 있는 파일인지 |
| 규칙 목록 | `index.md`가 모든 규칙을 적었는지, 표에 적힌 규칙이 모두 있는지 |
| 매핑 | `mapping.json`이 있는 스킬과 에이전트만 가리키는지 |
| 파일 참조 | `AGENTS.md`와 `.agents/` 안의 상대 링크와 `#앵커`, `CLAUDE.md`의 `@` import |
| hook | 에이전트마다 넣는 규칙이 10,000자 이하인지. 경로로 대신 알리는 규칙은 note로 알려요 |
| 문법 | 생성된 JSON과 Markdown frontmatter를 읽을 수 있는지. TOML은 Python 3.11 이상에서 읽고, 그보다 낮으면 건너뛰었다고 알려요. 문법만 보고, 실행 환경이 그 필드를 받아들이는지는 보지 않아요 |
| 동기화 | 생성 파일이 원본과 같은지(`sync.py --check`) |

이 보일러플레이트는 자기 문서도 확인해요. 이 스크립트는 다른 프로젝트에 설치하지 않아요.

```bash
python3 scripts/check_docs.py
```

| 검사 | 확인하는 것 |
|---|---|
| 링크 | `README*.md`, `docs/`, `examples/`의 상대 링크와 `#앵커` |
| 언어 | 모든 문서가 모든 언어로 있는지, 첫 줄의 언어 전환 링크, 본문 링크가 같은 언어를 가리키는지 |

PR을 열기 전에 둘 다 실행하세요. CI(`.github/workflows/validate.yml`)도 `sync.py --check`, `validate.py`, `check_docs.py`를 실행해요.

---

이전: [10. 실행 환경별 동작이 궁금해요](10-platforms.md) · 다음: [12. 규칙이나 실행 환경을 더하고 싶어요](12-extending.md)
