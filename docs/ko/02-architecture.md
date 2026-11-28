[English](../en/02-architecture.md) | **한국어**

# 02. 저장소 구조가 궁금해요

이 보일러플레이트는 에이전트 정의와 실행 환경을 나눠요. 에이전트가 무엇을 하는지는 `.agents/`에 한 번만 쓰고, Claude Code나 Codex 같은 실행 환경이 읽는 파일은 그 원본에서 만들어요. 그래서 실행 환경을 바꾸거나 더해도 같은 규칙과 절차로 일해요.

## 디렉터리

```text
.
├── AGENTS.md            모든 에이전트의 공통 지침과 진입점
├── CLAUDE.md            Claude Code용 진입점. AGENTS.md를 불러와요
├── .agents/             공통 정의(단일 원본)
│   ├── agents/          에이전트의 역할, 책임, 제약
│   ├── rules/           규칙. index.md가 목록이에요
│   ├── skills/          스킬(Agent Skills 규격)
│   └── workflows/       여러 스킬과 에이전트가 이어지는 흐름
├── .claude/             Claude Code 호환 계층
├── .codex/              Codex 호환 계층
├── .gemini/             Gemini CLI 호환 계층
├── adapters/            공통 정의를 실행 환경 형식으로 바꾸는 코드와 설정
├── scripts/             동기화, 검증, 설치 스크립트
├── examples/            프로젝트 규칙과 스킬 템플릿
└── docs/                사용자 문서(en, ko)
```

## 공통 정의

| 종류 | 위치 | 형식 | 표준 |
|---|---|---|---|
| 지침 | `AGENTS.md` | Markdown | [AGENTS.md](https://agents.md/) |
| 스킬 | `.agents/skills/<이름>/SKILL.md` | Markdown + YAML frontmatter | [Agent Skills](https://agentskills.io/specification) |
| 에이전트 | `.agents/agents/<이름>.md` | Markdown + YAML frontmatter(`name`, `description`, `metadata.rules`) | 이 보일러플레이트의 구조 |
| 규칙 | `.agents/rules/<이름>.md` | Markdown. 선택으로 `paths` frontmatter | 이 보일러플레이트의 구조 |
| 작업 흐름 | `.agents/workflows/<이름>.md` | Markdown | 이 보일러플레이트의 구조 |

- 공통 정의에는 특정 모델이나 실행 환경 전용 값을 넣지 않아요. 도구 제한, 모델, 자동 호출 금지 같은 값은 `adapters/<실행 환경>/mapping.json`에 둬요.
- 반복할 수 있는 단일 작업 절차는 스킬로, 여러 작업과 에이전트가 이어지는 흐름은 workflow로 둬요. 예를 들어 `orchestrate` 스킬은 저장소 작업 절차를 맡고, implementer → tester → reviewer로 이어지는 협업 순서는 `task-pipeline` workflow가 정해요.
- 스킬과 에이전트가 읽을 규칙은 자기 frontmatter의 `metadata.rules`에 규칙 파일 이름을 공백으로 나눠 적어요(예: `"git.md spec-folder.md"`). Agent Skills는 문자열 값의 `metadata`를 허용하므로, 스킬은 규격 안에 있어요.
- 규칙(rules)은 `AGENTS.md`와 내용을 겹치지 않게 둬요. `AGENTS.md`는 항상 지키는 제약, 규칙은 작업마다 읽는 기준이에요.

## 파일의 세 가지 종류

| 종류 | 예 | 누가 고치나요 |
|---|---|---|
| 원본 | `AGENTS.md`, `.agents/**`, `adapters/*/mapping.json` | 나 |
| 직접 작성한 실행 환경 설정 | `CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/`, `.gemini/settings.json` | 나. 동기화는 `.gemini/settings.json`의 `context.fileName`에 `AGENTS.md`만 더해요 |
| 생성 파일 | `.claude/agents/`, `.claude/skills/`, `.claude/rules/`, `.codex/agents/`, `.agents/skills/*/agents/openai.yaml`, `.gemini/agents/` | `scripts/sync.py` |

생성 파일 맨 위에는 원본 경로와 "직접 고치지 말라"는 표시가 있어요. 동기화 스크립트는 자기가 만든 파일을 manifest(`.<실행 환경>/.sync-manifest.json`)에 해시와 함께 기록하고, 기록에 없거나 손으로 고친 파일은 덮어쓰지 않아요([11장](11-sync.md)).

## 원래 구성에서 무엇을 가져왔나요

이 보일러플레이트는 한 프로젝트에서 쓰던 Claude Code 구성(`.claude/`, `AGENTS.md`, docs)을 나눠서 만들었어요.

| 분류 | 원래 자산 | 이 보일러플레이트에서 |
|---|---|---|
| 공통(Universal) | `AGENTS.md`의 제약, 공통 규칙 5개(`git`, `spec-folder`, `docs`, `priority`, `issue`), 에이전트 4개, 스킬 8개, 작업 방식 문서 | `.agents/`와 `docs/`로 옮겼어요. 도메인 예시는 일반 예시로 바꿨어요 |
| 실행 환경 전용(Provider-specific) | 에이전트의 `tools`·`model`, 스킬의 `disable-model-invocation`·`argument-hint`, `settings.json`의 권한과 hook | `adapters/claude/mapping.json`과 `.claude/`로 나눴어요 |
| 프로젝트 전용 | 언어·DB·API 명세 규칙, 로컬 DB 작업 스킬, 프로젝트 데이터 | 가져오지 않았어요. 규칙과 스킬의 형태만 `examples/`에 템플릿으로 남겼어요 |
| 실행 기록(Runtime) | 대화 기록, 접속 정보 | 가져오지 않았어요. 실행 상태가 필요하면 `.runtime/`에 두고, Git에서는 빼요 |
| 중복(Redundant) | 에이전트마다 hook 인자로 적던 규칙 목록, `.claude/CLAUDE.md`의 한 줄 import | 규칙 목록은 정의마다 `metadata.rules`로 합쳤어요. import는 루트 `CLAUDE.md`로 옮겼어요 |

## 실행 환경이 공통 정의를 읽는 방법

| 공통 정의 | Claude Code | Codex | Gemini CLI |
|---|---|---|---|
| `AGENTS.md` | `CLAUDE.md`의 `@AGENTS.md` | 직접 읽어요 | `.gemini/settings.json`의 `context.fileName` |
| 스킬 | `.claude/skills/`로 생성 | `.agents/skills/`를 직접 읽어요 | `.agents/skills/`를 직접 읽어요 |
| 에이전트 | `.claude/agents/*.md`로 생성 | `.codex/agents/*.toml`로 생성 | `.gemini/agents/*.md`로 생성 |
| 규칙 | `paths`가 있으면 `.claude/rules/`로 생성. 에이전트의 규칙은 hook이 넣어요 | 스킬·에이전트가 `metadata.rules`의 규칙을 읽어요 | 스킬·에이전트가 `metadata.rules`의 규칙을 읽어요 |

실행 환경별 자세한 내용과 확인 결과는 [10장](10-platforms.md)에 있어요.

## 공통 핵심과 GitHub 업무 체계

이 보일러플레이트는 두 층으로 나뉘어요.

| 층 | 들어 있는 것 | GitHub 필요 |
|---|---|---|
| 공통 핵심 | `AGENTS.md`, `git.md`, `spec-folder.md`, `priority.md`, 어댑터, `sync.py`, `validate.py` | 아니요 |
| GitHub 업무 체계 | `github.md`, `issue.md`, 스킬 `feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close`, `github-setup`, 에이전트 tester, reviewer, issuer, workflow | 예(`gh`, PR, 이슈, Milestone, Project) |

GitHub 규칙은 `metadata.rules`에 그 규칙을 적은 스킬과 에이전트만 읽어요. 공통 핵심만 쓰려면 [12장](12-extending.md#github-없이-쓰고-싶어요)을 보세요.

---

이전: [01. 시작 전에 준비할 것이 궁금해요](01-setup.md) · 다음: [03. AI와 일을 나누는 방법이 궁금해요](03-how-we-work.md)
