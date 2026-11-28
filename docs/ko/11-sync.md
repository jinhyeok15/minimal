[English](../en/11-sync.md) | **한국어**

# 11. 설정을 동기화하는 방법이 궁금해요

공통 정의(`.agents/`)나 `adapters/*/mapping.json`을 고친 뒤에는 동기화 스크립트를 실행해야 실행 환경별 파일에 반영돼요. 스크립트는 여러 번 실행해도 결과가 같고, 내가 직접 만든 파일은 덮어쓰지 않아요.

## 동기화하기

```bash
python3 scripts/sync.py
```

| 옵션 | 하는 일 |
|---|---|
| (없음) | 모든 어댑터의 생성 파일을 만들거나 고치거나 지워요 |
| `--provider claude` | 지정한 어댑터만 동기화해요. 여러 번 쓸 수 있어요 |
| `--check` | 아무것도 바꾸지 않고, 바뀔 것이 있으면 목록을 보여 준 뒤 1로 끝나요 |
| `--force` | 손으로 고친 생성 파일도 원본대로 다시 써요 |

출력은 어댑터마다 바뀐 파일과 건너뛴 파일을 보여 줘요.

```text
[claude] <N> change(s), 0 conflict(s)
  update .claude/agents/reviewer.md
[codex] 0 change(s), 0 conflict(s)
[gemini] 0 change(s), 0 conflict(s)
```

## 내 파일을 지키는 방법

`sync.py`는 만든 파일을 어댑터마다 manifest에 해시와 함께 기록해요.

| 어댑터 | manifest |
|---|---|
| claude | `.claude/.sync-manifest.json` |
| codex | `.codex/.sync-manifest.json` |
| gemini | `.gemini/.sync-manifest.json` |

| 상황 | 동작 |
|---|---|
| 생성할 파일이 없음 | 만들어요 |
| 파일 내용이 이미 같음 | 다시 쓰지 않아요 |
| manifest에 있고, 기록한 해시와 같음 | 원본대로 고쳐요 |
| manifest에 없는 파일이 그 자리에 있음 | 건너뛰고 `not created by sync`로 알려요 |
| manifest에 있지만 손으로 고쳤음 | 건너뛰고 `edited by hand`로 알려요. `--force`를 붙이면 다시 써요 |
| 원본이 사라짐 | manifest에 있고 고치지 않은 파일만 지워요. 빈 폴더도 지워요 |

두 어댑터가 같은 경로를 만들려고 하면 아무것도 쓰지 않고 멈춰요.

## 검증하기

검증 스크립트는 동기화 상태를 포함해 저장소 전체를 확인해요. PR을 열기 전과 CI(`.github/workflows/validate.yml`)에서 실행해요.

```bash
python3 scripts/validate.py
```

| 확인 항목 | 내용 |
|---|---|
| 공통 정의 | frontmatter 형식, 스킬 이름과 폴더 이름, 설명 길이(1~1,024자), `SKILL.md` 500줄 이하, 공통 정의에 실행 환경 전용 필드가 없는지 |
| 규칙 목록 | `index.md`에 모든 규칙이 있는지, 표의 규칙·스킬·에이전트가 실제로 있는지 |
| mapping | `mapping.json`이 있는 스킬과 에이전트만 가리키는지 |
| 링크 | Markdown 상대 링크와 `#앵커`가 실제로 있는지 |
| 언어 | 모든 문서가 모든 언어에 있는지, 첫 줄의 언어 전환 링크, 본문 링크가 같은 언어 안에 있는지 |
| hook | 에이전트마다 넣는 규칙이 10,000자 이하인지 |
| 동기화 | 생성 파일이 원본과 같은지(`sync.py --check`) |

---

이전: [10. 실행 환경별 동작이 궁금해요](10-platforms.md) · 다음: [12. 규칙이나 실행 환경을 더하고 싶어요](12-extending.md)
