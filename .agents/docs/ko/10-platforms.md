[English](../en/10-platforms.md) | **한국어**

# 10. 실행 환경별 동작이 궁금해요

지원하는 실행 환경은 Claude Code, OpenAI Codex, Gemini CLI 세 가지예요. 셋 다 `AGENTS.md`와 `.agents/`를 공통 원본으로 쓰고, 실행 환경마다 네이티브 설정을 호환 계층(`.claude/`, `.codex/`, `.gemini/`)으로 둬요. 호환 계층의 생성 파일은 `.agents/adapters/<실행 환경>/`의 코드가 만들어요.

- 작업 파이프라인(`.agents/workflows/task-pipeline.md`)은 서브에이전트를 실행할 수 있는 환경이면 어디서나 같아요. 끝난 에이전트를 다시 쓸 수 없는 환경이면, Orchestrator가 새 implementer를 실행해 PR 번호와 고칠 내용을 넘겨요.
- 다른 실행 환경의 에이전트끼리 함께 일하는 것(예: Claude Code implementer와 Codex reviewer)은 구현하지 않았어요.

## Claude Code

| 공통 정의 | Claude Code에서 |
|---|---|
| `AGENTS.md` | 루트 `CLAUDE.md`가 `@AGENTS.md`와 `@.agents/rules/git.md`를 불러와요 |
| 스킬 | `.claude/skills/<이름>/`로 복사해요. frontmatter에 `mapping.json`의 `disable-model-invocation`과 `argument-hint`를 더해요 |
| 에이전트 | `.claude/agents/<이름>.md`로 만들고, `tools`와 `model`, `metadata.rules`로 만든 "Rules" 절을 더해요 |
| 규칙 | `paths`가 있는 규칙은 `.claude/rules/`로 복사해서, 그 경로의 파일을 다룰 때 불러와요 |

- 공식 문서에 따르면 Claude Code 2.1.277부터는 `CLAUDE.md`가 없을 때 `AGENTS.md`를 직접 읽어요. 이 프로젝트는 이전 버전에서도 같게 동작하도록 `CLAUDE.md`를 둬요.
- 내가 직접 고치는 파일은 `CLAUDE.md`, `.claude/settings.json`이에요. 동기화 스크립트는 이 파일들을 건드리지 않아요.

`.claude/settings.json`에는 어느 프로젝트에서나 쓸 만한 권한만 넣었어요.

| 구분 | 명령 | 이유 |
|---|---|---|
| deny(막음) | `.env` 읽기 | 비밀 값이 대화나 PR에 들어가지 않게 해요 |
| allow(확인 없이 실행) | `gh project list`, `view`, `field-list`, `item-list`, `item-add`, `gh auth status`, `git push` | 이슈와 PR을 Project에 바로 넣어요. 인자 없는 `git push`는 `orchestrate`가 스펙 폴더를 지운 뒤 실행하는 명령이에요 |
| allow(확인 없이 실행) | `python3 .agents/scripts/sync.py` | 동기화를 바로 실행해요 |

- deny는 allow보다 먼저 적용되고, 다른 설정 파일의 allow로 풀 수 없어요.
- deny는 명령의 일반적인 형태를 막아요. 스크립트로 감싸 실행하는 것 같은 모든 우회를 막는 보안 경계는 아니에요.
- 유즈케이스 테스트 명령이나 위험한 정리 명령처럼 프로젝트에만 필요한 권한은 프로젝트에서 더해요([12장](12-extending.md#프로젝트-규칙을-더하고-싶어요)).

### stage와 main 보호하기

`stage`와 `main`은 GitHub의 branch protection이나 ruleset으로 내가 직접 보호해요.

## OpenAI Codex

| 공통 정의 | Codex에서 |
|---|---|
| `AGENTS.md` | 직접 읽어요. 저장소 루트부터 현재 폴더까지의 `AGENTS.md`를 이어 붙여 읽어요(기본 32 KiB) |
| 스킬 | `.agents/skills/`를 직접 읽어요. 복사하지 않아요 |
| 자동 실행 막기 | `mapping.json`의 `skills`에 적은 스킬마다 `.agents/skills/<이름>/agents/openai.yaml`을 만들어요 |
| 에이전트 | `.codex/agents/<이름>.toml`로 만들어요. `name`, `description`, `developer_instructions`(본문과 `metadata.rules`로 만든 "Rules" 절)를 넣고, `mapping.json`에 적었으면 `model`과 `model_reasoning_effort`도 넣어요 |
| 규칙 | 스킬은 `metadata.rules`의 규칙을 읽어요. 에이전트는 "Rules" 절에 적힌 규칙을 읽어요 |

- `agents/openai.yaml`은 공통 스킬 폴더 안에 있지만 Codex 전용 파일이에요. Codex가 그 위치만 읽기 때문이에요. 다른 실행 환경으로는 복사하지 않고, 생성 파일로 관리해요.
- Codex 문서에는 에이전트 파일의 필드로 `sandbox_mode`가 있어요. 이 프로젝트는 설정하지 않아요. `read-only` 샌드박스는 이 에이전트들에게 필요한 `gh` 명령과 테스트 실행도 막고, Codex CLI 0.149부터 이 필드가 효과가 없다는 보고도 있기 때문이에요.

## Gemini CLI

| 공통 정의 | Gemini CLI에서 |
|---|---|
| `AGENTS.md` | `.gemini/settings.json`은 내 파일이에요. 동기화는 `context.fileName`에 `AGENTS.md`가 있는지만 맞춰요 |
| 스킬 | `.agents/skills/`를 직접 읽어요(`.gemini/skills/`의 별칭). 복사하지 않아요 |
| 에이전트 | `.gemini/agents/<이름>.md`로 만들고, `mapping.json`의 `agents`에 적은 필드(`tools`, `model` 등)와 `metadata.rules`로 만든 "Rules" 절을 더해요 |
| 규칙 | 스킬은 `metadata.rules`의 규칙을 읽어요. 에이전트는 "Rules" 절에 적힌 규칙을 읽어요 |

동기화가 `.gemini/settings.json`을 다루는 방법:

| 상황 | 동기화가 하는 일 |
|---|---|
| 파일이 없음 | `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}`로 만들어요. `GEMINI.md`는 Gemini CLI의 기본 컨텍스트 파일이라 그대로 동작해요 |
| `context.fileName`이 없음 | `["AGENTS.md", "GEMINI.md"]`를 더하고, MCP 서버나 모델 같은 다른 설정은 모두 그대로 둬요 |
| `context.fileName`에 `AGENTS.md`가 없음 | 내 항목 뒤에 `AGENTS.md`를 더해요 |
| 이미 `AGENTS.md`가 있음 | 아무것도 바꾸지 않아요 |
| 주석이 있음, 읽을 수 없음, 값의 형식이 다름 | 아무것도 바꾸지 않고 충돌로 알리면서, 직접 더할 내용을 보여 줘요 |

- 설정을 더할 때 동기화는 파일을 2칸 들여쓰기 JSON으로 다시 써요.
- Gemini CLI 문서에는 스킬별로 자동 실행을 막는 설정이 없어요. 저장소를 바꾸는 스킬은 스킬 설명과 `AGENTS.md`의 제약에 의존해요.
- Gemini CLI 문서에 따르면 무료 등급과 Google One 사용자의 Gemini CLI는 2026-06-18에 Antigravity CLI로 바뀌었어요.

## 앞으로 더할 실행 환경

Cursor, GitHub Copilot, OpenCode는 아직 지원하지 않아요. 실제로 지원할 때 어댑터와 설정을 더해요([12장](12-extending.md#새-실행-환경을-더하고-싶어요)). 공식 문서의 내용은 아래와 같아요.

| 실행 환경 | 문서 기준 | 더할 때 확인할 것 |
|---|---|---|
| Cursor | `AGENTS.md`와 `.agents/skills/`를 읽어요. `.claude/skills/`도 읽어요 | 같은 스킬이 `.agents/skills/`와 `.claude/skills/`에 모두 있을 때의 동작 |
| GitHub Copilot | 일부 Copilot 환경이 `AGENTS.md`를 지원해요 | 어느 환경인지, `.github/`의 어디에 설정을 두는지 |
| OpenCode | `AGENTS.md`, `.agents/skills/`, `.claude/skills/`를 읽어요. 에이전트는 `.opencode/agents/`에 둬요 | 스킬 이름이 겹칠 때의 우선순위 |

---

이전: [09. 공통 규칙이 궁금해요](09-rules.md) · 다음: [11. 설정을 동기화하는 방법이 궁금해요](11-sync.md)
