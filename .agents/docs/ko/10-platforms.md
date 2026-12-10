[English](../en/10-platforms.md) | **한국어**

# 10. 실행 환경별 동작이 궁금해요

지원하는 실행 환경은 Claude Code, OpenAI Codex, Gemini CLI 세 가지예요. 셋 다 `AGENTS.md`와 `.agents/`를 공통 원본으로 쓰고, 실행 환경마다 네이티브 설정을 호환 계층(`.claude/`, `.codex/`, `.gemini/`)으로 둬요. 호환 계층의 생성 파일은 `.agents/adapters/<실행 환경>/`의 코드가 만들어요.

- 작업 파이프라인(`.agents/workflows/task-pipeline.md`)은 서브에이전트를 실행할 수 있는 환경이면 어디서나 같아요. 끝난 에이전트를 다시 쓸 수 없는 환경이면, Orchestrator가 새 implementer를 실행해 PR 번호와 고칠 내용을 넘겨요.
- 에이전트는 `.agents/settings.json`에 정한 실행 환경으로 실행해요. Orchestrator는 자기와 같은 실행 환경으로 정한 에이전트를 서브에이전트로, 다른 실행 환경으로 정한 에이전트를 `.agents/scripts/run_agent.py`로 실행해요([12장](12-extending.md#에이전트마다-실행-환경을-정하고-싶어요)).

## Claude Code

| 공통 정의 | Claude Code에서 |
|---|---|
| `AGENTS.md` | 루트 `CLAUDE.md`가 `@AGENTS.md`와 `@.agents/rules/git.md`를 불러와요 |
| 스킬 | `.claude/skills/<이름>/`로 복사해요. frontmatter에 `.agents/settings.json`의 `claude` 항목에 적은 `disable-model-invocation`과 `argument-hint`를 더해요 |
| 에이전트 | `.claude/agents/<이름>.md`로 만들고, `tools`와 `metadata.rules`로 만든 "Rules" 절을 더해요 |
| 규칙 | `paths`가 있는 규칙은 `.claude/rules/`로 복사해서, 그 경로의 파일을 다룰 때 불러와요 |
| `run_agent.py`로 실행 | `claude -p --agent <이름>`을 `--permission-mode dontAsk`로 실행해요. `.claude/settings.json`의 `permissions.allow`에 있는 명령만 실행되고, 나머지 명령은 거부돼요. 에이전트는 거부된 명령을 보고해요 |

- 내가 직접 고치는 파일은 `CLAUDE.md`, `.claude/settings.json`이에요. 동기화 스크립트는 이 파일들을 건드리지 않아요.

`.claude/settings.json`에는 어느 프로젝트에서나 쓸 만한 권한만 넣었어요.

| 구분 | 명령 | 이유 |
|---|---|---|
| deny(막음) | `.env` 읽기 | 비밀 값이 대화나 PR에 들어가지 않게 해요 |
| allow(확인 없이 실행) | `gh project list`, `view`, `field-list`, `item-list`, `item-add`, `gh auth status`, `git push` | 이슈와 PR을 Project에 바로 넣어요. 인자 없는 `git push`는 `orchestrate`가 스펙 폴더를 지운 뒤 실행하는 명령이에요 |
| allow(확인 없이 실행) | `python3 .agents/scripts/sync.py` | 동기화를 바로 실행해요 |
| allow(확인 없이 실행) | `python3 .agents/scripts/run_agent.py` | 다른 실행 환경으로 정한 에이전트를 바로 실행해요 |

- deny는 allow보다 먼저 적용되고, 다른 설정 파일의 allow로 풀 수 없어요.
- deny는 명령의 일반적인 형태를 막아요. 스크립트로 감싸 실행하는 것 같은 모든 우회를 막는 보안 경계는 아니에요.
- Claude Code는 아직 신뢰하지 않은 폴더의 `permissions.allow`를 무시해요. 저장소에서 Claude Code를 한 번 실행해 신뢰 확인 창에서 허용해요.
- 유즈케이스 테스트 명령이나 위험한 정리 명령처럼 프로젝트에만 필요한 권한은 프로젝트에서 더해요([12장](12-extending.md#프로젝트-규칙을-더하고-싶어요)).

### stage와 main 보호하기

`stage`와 `main`은 GitHub의 branch protection이나 ruleset으로 내가 직접 보호해요.

## OpenAI Codex

| 공통 정의 | Codex에서 |
|---|---|
| `AGENTS.md` | 직접 읽어요. 저장소 루트부터 현재 폴더까지의 `AGENTS.md`를 이어 붙여 읽어요(기본 32 KiB) |
| 스킬 | `.agents/skills/`를 직접 읽어요. 복사하지 않아요 |
| 자동 실행 막기 | `.agents/settings.json`의 `codex` > `skills`에 적은 스킬마다 `.agents/skills/<이름>/agents/openai.yaml`을 만들어요 |
| 에이전트 | `.codex/agents/<이름>.toml`로 만들어요. `name`, `description`, `developer_instructions`(본문과 `metadata.rules`로 만든 "Rules" 절)를 넣어요 |
| 규칙 | 스킬은 `metadata.rules`의 규칙을 읽어요. 에이전트는 "Rules" 절에 적힌 규칙을 읽어요 |
| `run_agent.py`로 실행 | 에이전트 정의와 받을 내용을 프롬프트로 `codex exec`를 실행해요. 샌드박스는 네트워크를 허용한 `workspace-write`라서, 에이전트가 저장소의 파일을 고치고 `git push`와 `gh`를 실행할 수 있어요 |

- `agents/openai.yaml`은 공통 스킬 폴더 안에 있지만 Codex 전용 파일이에요. Codex가 그 위치만 읽기 때문이에요. 다른 실행 환경으로는 복사하지 않고, 생성 파일로 관리해요.

## Gemini CLI

| 공통 정의 | Gemini CLI에서 |
|---|---|
| `AGENTS.md` | `.gemini/settings.json`은 내 파일이에요. 동기화는 `context.fileName`에 `AGENTS.md`가 있는지만 맞춰요 |
| 스킬 | `.agents/skills/`를 직접 읽어요(`.gemini/skills/`의 별칭). 복사하지 않아요 |
| 에이전트 | `.gemini/agents/<이름>.md`로 만들고, `.agents/settings.json`의 `gemini` > `agents`에 적은 필드(`tools`, `temperature` 등)와 `metadata.rules`로 만든 "Rules" 절을 더해요 |
| 규칙 | 스킬은 `metadata.rules`의 규칙을 읽어요. 에이전트는 "Rules" 절에 적힌 규칙을 읽어요 |
| `run_agent.py`로 실행 | 에이전트 정의와 받을 내용을 프롬프트로 `gemini -p`를 실행해요. 권한은 Gemini CLI 설정을 따라요 |

동기화가 `.gemini/settings.json`을 다루는 방법:

| 상황 | 동기화가 하는 일 |
|---|---|
| 파일이 없음 | `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}`로 만들어요. `GEMINI.md`는 Gemini CLI의 기본 컨텍스트 파일이라 그대로 동작해요 |
| `context.fileName`이 없음 | `["AGENTS.md", "GEMINI.md"]`를 더하고, MCP 서버나 모델 같은 다른 설정은 모두 그대로 둬요 |
| `context.fileName`에 `AGENTS.md`가 없음 | 내 항목 뒤에 `AGENTS.md`를 더해요 |
| 이미 `AGENTS.md`가 있음 | 아무것도 바꾸지 않아요 |
| 주석이 있음, 읽을 수 없음, 값의 형식이 다름 | 아무것도 바꾸지 않고 충돌로 알리면서, 직접 더할 내용을 보여 줘요 |

- 설정을 더할 때 동기화는 파일을 2칸 들여쓰기 JSON으로 다시 써요.

---

이전: [09. 공통 규칙이 궁금해요](09-rules.md) · 다음: [11. 설정을 동기화하는 방법이 궁금해요](11-sync.md)
