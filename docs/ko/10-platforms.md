[English](../en/10-platforms.md) | **한국어**

# 10. 실행 환경별 동작이 궁금해요

공식 지원하는 실행 환경은 Claude Code, OpenAI Codex, Gemini CLI 세 가지예요. 세 환경 모두 `AGENTS.md`와 `.agents/`를 공통 원본으로 쓰고, 각 환경의 네이티브 설정은 호환 계층(`.claude/`, `.codex/`, `.gemini/`)으로 둬요. 호환 계층의 생성 파일은 `adapters/<환경>/`의 코드가 만들어요.

## 확인 결과

이 표는 2026-11-28에 확인한 결과예요. "실행 확인"은 실제 CLI로 동작을 본 것이고, "문서 확인"은 공식 문서로만 확인한 거예요.

| 항목 | Claude Code | Codex | Gemini CLI |
|---|---|---|---|
| 확인 방법 | 실행 확인(Claude Code 2.1.140) | 문서 확인. CLI를 설치하지 않았어요 | 문서 확인. CLI를 설치하지 않았어요 |
| `AGENTS.md` 읽기 | 확인함(`CLAUDE.md`의 `@AGENTS.md`) | 문서: 직접 읽어요 | 문서: `context.fileName` |
| 스킬 | 확인함(`.claude/skills/`) | 문서: `.agents/skills/` | 문서: `.agents/skills/` |
| 자동 실행 막기 | 확인함(`disable-model-invocation`) | 문서: `agents/openai.yaml` | 문서화된 방법 없음 |
| 에이전트 | 확인함(`.claude/agents/`) | 문서: `.codex/agents/*.toml` | 문서: `.gemini/agents/*.md` |
| 에이전트 도구 제한 | 확인함(`tools`, `disallowedTools`) | 에이전트 파일로 바꿀 수 없어요(문서) | `tools`가 있지만 이 보일러플레이트는 쓰지 않아요 |
| 에이전트에 규칙 넣기 | 확인함(SubagentStart hook) | 에이전트가 직접 읽어요 | 에이전트가 직접 읽어요 |
| 생성 파일 동기화 | 확인함 | 확인함(파일 생성까지) | 확인함(파일 생성까지) |

동기화 스크립트가 만드는 파일의 형식과 반복 실행 결과는 세 환경 모두 `scripts/validate.py`로 확인해요. Codex와 Gemini CLI가 그 파일을 실제로 읽는지는 CLI를 설치한 환경에서 확인해야 해요.

## Claude Code

| 공통 정의 | Claude Code에서 |
|---|---|
| `AGENTS.md` | 루트 `CLAUDE.md`가 `@AGENTS.md`와 `@.agents/rules/git.md`를 불러와요 |
| 스킬 | `.claude/skills/<이름>/`으로 복사해요. `mapping.json`의 `disable-model-invocation`, `argument-hint`를 frontmatter에 더해요 |
| 에이전트 | `.claude/agents/<이름>.md`로 만들어요. `tools`, `disallowedTools`, `model`을 더해요 |
| 규칙 | `paths`가 있는 규칙은 `.claude/rules/`로 복사해요. 그 경로의 파일을 다룰 때 자동으로 들어와요 |
| 에이전트의 규칙 | `.claude/hooks/inject-rules.py`가 에이전트가 시작될 때 `index.md`의 "에이전트별 rules" 표를 읽어 넣어요 |

- Claude Code 2.1.277부터는 `CLAUDE.md`가 없을 때 `AGENTS.md`를 직접 읽어요. 이 보일러플레이트는 그보다 오래된 버전과도 같게 동작하도록 `CLAUDE.md`를 둬요.
- hook 하나가 넣는 내용은 10,000자를 넘으면 잘려요. `inject-rules.py`는 9,500자까지만 넣고, 넘는 규칙은 경로만 알려 줘서 에이전트가 직접 읽게 해요. 검증 스크립트가 에이전트마다 글자 수를 확인해요.
- 내가 직접 고치는 파일은 `CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/`예요. 동기화 스크립트는 이 파일을 건드리지 않아요.

`.claude/settings.json`에는 공통으로 쓸 만한 권한만 넣었어요.

| 구분 | 명령 | 이유 |
|---|---|---|
| deny(막음) | `.env` 읽기 | 접속 정보가 대화나 PR에 남지 않게 해요 |
| allow(확인 없이 실행) | `gh project list`, `view`, `field-list`, `item-list`, `item-add`, `gh auth status`, `git push` | 이슈와 PR을 Project에 바로 모아요 |
| allow(확인 없이 실행) | `python3 scripts/sync.py`, `--check`, `python3 scripts/validate.py` | 동기화와 검증을 바로 실행해요 |

- deny는 allow보다 먼저 적용되고, 다른 설정 파일의 allow로 풀 수 없어요.
- deny는 AI가 보통 쓰는 형태의 명령을 막아요. 스크립트 파일로 감싸는 식의 모든 우회까지 막는 보안 장치는 아니에요.
- 검증 테스트 명령, 위험한 정리 명령처럼 프로젝트에만 있는 권한은 프로젝트에서 더해요([12장](12-extending.md#프로젝트-규칙을-더하고-싶어요)).

## OpenAI Codex

| 공통 정의 | Codex에서 |
|---|---|
| `AGENTS.md` | 직접 읽어요. 저장소 루트부터 현재 폴더까지의 `AGENTS.md`를 합쳐요(기본 32 KiB까지) |
| 스킬 | `.agents/skills/`를 직접 읽어요. 복사하지 않아요 |
| 자동 실행 막기 | `mapping.json`의 `skills`에 적은 스킬마다 `.agents/skills/<이름>/agents/openai.yaml`을 만들어요 |
| 에이전트 | `.codex/agents/<이름>.toml`을 만들어요. 필드는 `name`, `description`, `developer_instructions`이고, `mapping.json`에 적으면 `model`, `model_reasoning_effort`도 넣어요 |
| 규칙 | 스킬과 에이전트 본문의 지시대로 `index.md`를 보고 직접 읽어요 |

- `agents/openai.yaml`은 공통 스킬 폴더 안에 있지만 Codex 전용 파일이에요. Codex가 이 위치만 읽기 때문이에요. 다른 실행 환경으로 복사하지 않고, 생성 파일로 관리해요.
- Codex 문서에 따르면 에이전트 파일로는 `sandbox_mode` 같은 권한 설정을 바꿀 수 없어요. reviewer, tester, issuer가 파일을 고치지 않는다는 제약은 에이전트 본문의 지시로만 지켜요.
- Codex에도 hook이 있지만 이 보일러플레이트는 쓰지 않아요. 에이전트가 규칙을 직접 읽어서 hook 없이도 같은 규칙을 받아요.

## Gemini CLI

| 공통 정의 | Gemini CLI에서 |
|---|---|
| `AGENTS.md` | `.gemini/settings.json`의 `context.fileName`을 `["AGENTS.md"]`로 만들어요 |
| 스킬 | `.agents/skills/`를 직접 읽어요(`.gemini/skills/`의 별칭). 복사하지 않아요 |
| 에이전트 | `.gemini/agents/<이름>.md`를 만들어요. `mapping.json`의 `agents`에 적은 필드(`tools`, `model` 등)를 더해요 |
| 규칙 | 스킬과 에이전트 본문의 지시대로 `index.md`를 보고 직접 읽어요 |

- `.gemini/settings.json`은 생성 파일이에요. Gemini CLI 설정을 바꾸려면 `adapters/gemini/mapping.json`의 `settings`를 고친 뒤 동기화하세요.
- Gemini CLI 문서에는 스킬마다 자동 실행을 막는 설정과, 에이전트 시작 시점의 hook이 없어요. 저장소를 바꾸는 스킬은 스킬 설명과 `AGENTS.md`의 제약에 의존해요.
- Gemini CLI 문서에는 "무료 등급과 Google One 사용자는 2026-06-18에 Antigravity CLI로 바뀌었다"는 안내가 있어요. 이 보일러플레이트는 Antigravity CLI를 확인하지 않았어요.

## 앞으로 더할 실행 환경

Cursor, GitHub Copilot, OpenCode는 아직 지원하지 않아요. 실제로 지원할 때 어댑터와 설정을 더해요([12장](12-extending.md#새-실행-환경을-더하고-싶어요)). 공식 문서로 본 내용은 아래와 같아요.

| 실행 환경 | 문서로 본 내용 | 더할 때 확인할 것 |
|---|---|---|
| Cursor | `AGENTS.md`, `.agents/skills/`를 읽어요. `.claude/skills/`도 함께 읽어요 | `.agents/skills/`와 `.claude/skills/`에 같은 스킬이 있을 때의 동작 |
| GitHub Copilot | `AGENTS.md`를 지원하는 실행 환경이 있어요 | 지원하는 실행 환경과 `.github/`의 설정 위치 |
| OpenCode | `AGENTS.md`, `.agents/skills/`, `.claude/skills/`를 읽어요. 에이전트는 `.opencode/agents/`에 둬요 | 스킬 이름이 겹칠 때 우선순위 |

---

이전: [09. 공통 규칙이 궁금해요](09-rules.md) · 다음: [11. 설정을 동기화하는 방법이 궁금해요](11-sync.md)
