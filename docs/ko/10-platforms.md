[English](../en/10-platforms.md) | **한국어**

# 10. 실행 환경별 동작이 궁금해요

지원하는 실행 환경은 Claude Code, OpenAI Codex, Gemini CLI 세 가지예요. 셋 다 `AGENTS.md`와 `.agents/`를 공통 원본으로 쓰고, 실행 환경마다 네이티브 설정을 호환 계층(`.claude/`, `.codex/`, `.gemini/`)으로 둬요. 호환 계층의 생성 파일은 `adapters/<실행 환경>/`의 코드가 만들어요.

## 확인 결과

2026-11-28에 확인한 결과예요. 항목마다 다섯 상태 중 하나로 적었어요.

| 상태 | 뜻 |
|---|---|
| Verified | 실제 CLI로 동작을 봤어요 |
| Documented | 공식 문서에 설명이 있어요. 여기서 실행하지는 않았어요 |
| Partial | 동작하지만, 이름이 뜻하는 것의 일부만 해요 |
| Unsupported | 실행 환경에 그 기능이 없거나, 이 보일러플레이트가 쓰지 않아요 |
| Unverified | 확인하지 않았거나, 자료끼리 말이 달라요 |

Claude Code는 Claude Code 2.1.140으로 확인했어요. Codex와 Gemini CLI는 설치되어 있지 않아서 아무것도 실행하지 않았어요.

| 항목 | Claude Code | Codex | Gemini CLI |
|---|---|---|---|
| `AGENTS.md` 읽기 | Verified(`CLAUDE.md`의 `@AGENTS.md`) | Documented | Documented(`context.fileName`) |
| 에이전트 등록 | Verified(`.claude/agents/`) | Documented(`.codex/agents/*.toml`) | Unverified. `.gemini/agents/`는 문서에 있지만, `experimental.enableAgents`를 켜야 하는지 자료마다 달라요 |
| 스킬 찾기 | Verified(`.claude/skills/`) | Documented(`.agents/skills/`) | Documented(`.agents/skills/`) |
| 자동 실행 막기 | Verified(`disable-model-invocation`) | Documented(`agents/openai.yaml`) | Unsupported(문서화된 설정 없음) |
| 에이전트의 규칙 | Partial. hook 스크립트의 출력은 로컬에서 확인했지만, 실제 에이전트 시작 때 들어가는 것은 보지 않았어요 | Documented. 생성된 에이전트 파일에 읽을 규칙이 적혀 있어요 | Documented. 생성된 에이전트 파일에 읽을 규칙이 적혀 있어요 |
| 도구 제한 | Partial. `tools`로 reviewer, tester, issuer의 파일 편집 도구를 뺐지만 `Bash`는 남아 있어요 | Unsupported(아래 참고) | Unsupported. `tools`는 있지만 이 보일러플레이트는 설정하지 않아요 |
| 에이전트에 일 맡기기 | Documented | Documented | Unverified |
| 수정 요청 때 같은 에이전트 다시 쓰기 | Unverified | Unverified | Unverified |
| 결과와 실패 전달 | workflow에만 정해 두었어요(에이전트의 마지막 응답) | workflow에만 정해 두었어요 | workflow에만 정해 두었어요 |
| 생성 파일 동기화 | Verified | Verified(파일 생성, TOML 문법 확인) | Verified(파일 생성) |

- 작업 파이프라인(`.agents/workflows/task-pipeline.md`)은 서브에이전트를 실행할 수 있는 환경이면 어디서나 같아요. 끝난 에이전트를 다시 쓸 수 없는 환경이면, Orchestrator가 새 implementer를 실행해 PR 번호와 고칠 내용을 넘겨요.
- 다른 실행 환경의 에이전트끼리 함께 일하는 것(예: Claude Code implementer와 Codex reviewer)은 구현하지 않았어요.

## Claude Code

| 공통 정의 | Claude Code에서 |
|---|---|
| `AGENTS.md` | 루트 `CLAUDE.md`가 `@AGENTS.md`와 `@.agents/rules/git.md`를 불러와요 |
| 스킬 | `.claude/skills/<이름>/`로 복사해요. frontmatter에 `mapping.json`의 `disable-model-invocation`과 `argument-hint`를 더해요 |
| 에이전트 | `.claude/agents/<이름>.md`로 만들고, `tools`와 `model`, `metadata.rules`로 만든 "Rules" 절을 더해요 |
| 규칙 | `paths`가 있는 규칙은 `.claude/rules/`로 복사해서, 그 경로의 파일을 다룰 때 불러와요 |
| 에이전트의 규칙 | 에이전트가 시작될 때 `.claude/hooks/inject-rules.py`가 그 에이전트 정의의 `metadata.rules`를 읽어 규칙을 넣어요 |

- 공식 문서에 따르면 Claude Code 2.1.277부터는 `CLAUDE.md`가 없을 때 `AGENTS.md`를 직접 읽어요. 여기서 실행해 보지는 않았어요. 이 보일러플레이트는 이전 버전에서도 같게 동작하도록 `CLAUDE.md`를 둬요.
- hook 하나가 넣는 내용은 10,000자를 넘으면 뒷부분이 잘려요. `inject-rules.py`는 9,500자까지만 넣고, 나머지 규칙은 경로로 알려 에이전트가 직접 읽게 해요. 지금은 implementer, reviewer, issuer가 규칙 일부를 경로로 받아요. 검증 스크립트가 이것을 note로 알려 줘요.
- 에이전트 정의를 읽을 수 없으면 hook은 이유를 출력하고 1로 끝나요. Claude Code는 hook 오류로 보여 주고, 에이전트는 그대로 시작해요.
- 내가 직접 고치는 파일은 `CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/`예요. 동기화 스크립트는 이 파일들을 건드리지 않아요.

`.claude/settings.json`에는 어느 프로젝트에서나 쓸 만한 권한만 넣었어요.

| 구분 | 명령 | 이유 |
|---|---|---|
| deny(막음) | `.env` 읽기 | 비밀 값이 대화나 PR에 들어가지 않게 해요 |
| allow(확인 없이 실행) | `gh project list`, `view`, `field-list`, `item-list`, `item-add`, `gh auth status`, `git push` | 이슈와 PR을 Project에 바로 넣어요. 인자 없는 `git push`는 `orchestrate`가 스펙 폴더를 지운 뒤 실행하는 명령이에요 |
| allow(확인 없이 실행) | `python3 scripts/sync.py`, `--check`, `python3 scripts/validate.py` | 동기화와 검증을 바로 실행해요 |

- deny는 allow보다 먼저 적용되고, 다른 설정 파일의 allow로 풀 수 없어요.
- deny는 명령의 일반적인 형태를 막아요. 스크립트로 감싸 실행하는 것 같은 모든 우회를 막는 보안 경계는 아니에요.
- 검증 테스트 명령이나 위험한 정리 명령처럼 프로젝트에만 필요한 권한은 프로젝트에서 더해요([12장](12-extending.md#프로젝트-규칙을-더하고-싶어요)).

### 실제로 막는 것과 지침으로만 지키는 것

| 제약 | 지키는 방법 |
|---|---|
| reviewer, tester, issuer는 파일을 고치지 않아요 | 일부만 막아요. `tools`에 Write와 Edit 도구가 없어요. 하지만 `Bash`가 있어서 셸 명령으로는 파일을 바꿀 수 있어요. 나머지는 지침으로 지켜요 |
| 에이전트는 허용된 경우 말고는 커밋, push, 머지, 승인을 하지 않아요 | 지침으로만 지켜요. GitHub는 PR 작성자가 그 PR을 승인하지 못하게 해요 |
| `main`으로의 머지 | GitHub의 branch protection이나 ruleset으로 막으세요. GitHub에서 내가 직접 설정해요. AI는 저장소 보안 설정을 바꾸지 않아요 |

## OpenAI Codex

| 공통 정의 | Codex에서 |
|---|---|
| `AGENTS.md` | 직접 읽어요. 저장소 루트부터 현재 폴더까지의 `AGENTS.md`를 이어 붙여 읽어요(기본 32 KiB) |
| 스킬 | `.agents/skills/`를 직접 읽어요. 복사하지 않아요 |
| 자동 실행 막기 | `mapping.json`의 `skills`에 적은 스킬마다 `.agents/skills/<이름>/agents/openai.yaml`을 만들어요 |
| 에이전트 | `.codex/agents/<이름>.toml`로 만들어요. `name`, `description`, `developer_instructions`(본문과 `metadata.rules`로 만든 "Rules" 절)를 넣고, `mapping.json`에 적었으면 `model`과 `model_reasoning_effort`도 넣어요 |
| 규칙 | 스킬은 `metadata.rules`의 규칙을 읽어요. 에이전트는 "Rules" 절에 적힌 규칙을 읽어요 |

- `agents/openai.yaml`은 공통 스킬 폴더 안에 있지만 Codex 전용 파일이에요. Codex가 그 위치만 읽기 때문이에요. 다른 실행 환경으로는 복사하지 않고, 생성 파일로 관리해요.
- Codex 문서에는 에이전트 파일의 필드로 `sandbox_mode`가 있어요. 이 보일러플레이트는 설정하지 않아요. `read-only` 샌드박스는 이 에이전트들에게 필요한 `gh` 명령과 테스트 실행도 막고, Codex CLI 0.149부터 이 필드가 효과가 없다는 보고도 있기 때문이에요. 실제로 동작하는지는 확인하지 않았어요.
- Codex에도 hook이 있지만 이 보일러플레이트는 쓰지 않아요. 에이전트가 규칙을 직접 읽으므로 hook 없이도 같은 규칙을 받아요.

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
- Gemini CLI 문서에는 스킬별로 자동 실행을 막는 설정과 에이전트 시작 hook이 없어요. 저장소를 바꾸는 스킬은 스킬 설명과 `AGENTS.md`의 제약에 의존해요.
- Gemini CLI 문서에 따르면 무료 등급과 Google One 사용자의 Gemini CLI는 2026-06-18에 Antigravity CLI로 바뀌었어요. 이 보일러플레이트는 Antigravity CLI를 확인하지 않았어요.

## 앞으로 더할 실행 환경

Cursor, GitHub Copilot, OpenCode는 아직 지원하지 않아요. 실제로 지원할 때 어댑터와 설정을 더해요([12장](12-extending.md#새-실행-환경을-더하고-싶어요)). 공식 문서의 내용은 아래와 같아요.

| 실행 환경 | 문서 기준 | 더할 때 확인할 것 |
|---|---|---|
| Cursor | `AGENTS.md`와 `.agents/skills/`를 읽어요. `.claude/skills/`도 읽어요 | 같은 스킬이 `.agents/skills/`와 `.claude/skills/`에 모두 있을 때의 동작 |
| GitHub Copilot | 일부 Copilot 환경이 `AGENTS.md`를 지원해요 | 어느 환경인지, `.github/`의 어디에 설정을 두는지 |
| OpenCode | `AGENTS.md`, `.agents/skills/`, `.claude/skills/`를 읽어요. 에이전트는 `.opencode/agents/`에 둬요 | 스킬 이름이 겹칠 때의 우선순위 |

---

이전: [09. 공통 규칙이 궁금해요](09-rules.md) · 다음: [11. 설정을 동기화하는 방법이 궁금해요](11-sync.md)
