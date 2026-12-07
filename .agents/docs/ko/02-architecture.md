[English](../en/02-architecture.md) | **한국어**

# 02. 에이전트 문서 관리 방식이 궁금해요

이 프로젝트는 에이전트 문서(정의)와 실행 환경을 나눠서 관리해요. 에이전트가 무엇을 하는지는 `.agents/`에 한 번만 쓰고, Claude Code나 Codex 같은 실행 환경이 읽는 파일은 그 원본에서 만들어요. 그래서 실행 환경을 바꾸거나 더해도 같은 규칙과 절차로 일해요.

## 디렉터리

```text
.
├── AGENTS.md            모든 에이전트의 공통 지침과 진입점
├── CLAUDE.md            Claude Code용 진입점. AGENTS.md를 불러와요
├── .agents/             에이전트 정의와 그것을 다루는 코드, 문서
│   ├── agents/          에이전트의 역할, 책임, 제약
│   ├── rules/           규칙. index.md가 목록이에요
│   ├── skills/          스킬(Agent Skills 규격)
│   ├── workflows/       여러 스킬과 에이전트가 이어지는 흐름
│   ├── adapters/        공통 정의를 실행 환경 형식으로 바꾸는 코드와 설정
│   ├── scripts/         동기화 스크립트
│   ├── docs/            사용자 문서(en, ko)
│   └── examples/        프로젝트 규칙과 스킬 템플릿
├── .claude/             Claude Code 호환 계층
├── .codex/              Codex 호환 계층
└── .gemini/             Gemini CLI 호환 계층
```

## 공통 정의

| 종류 | 위치 | 형식 | 표준 |
|---|---|---|---|
| 지침 | `AGENTS.md` | Markdown | [AGENTS.md](https://agents.md/) |
| 스킬 | `.agents/skills/<이름>/SKILL.md` | Markdown + YAML frontmatter | [Agent Skills](https://agentskills.io/specification) |
| 에이전트 | `.agents/agents/<이름>.md` | Markdown + YAML frontmatter(`name`, `description`, `metadata.rules`) | 이 프로젝트의 형식 |
| 규칙 | `.agents/rules/<이름>.md` | Markdown. 선택으로 `paths` frontmatter | 이 프로젝트의 형식 |
| 작업 흐름 | `.agents/workflows/<이름>.md` | Markdown | 이 프로젝트의 형식 |

- 공통 정의에는 특정 모델이나 실행 환경 전용 값을 넣지 않아요. 도구 제한, 모델, 자동 호출 금지 같은 값은 `.agents/adapters/<실행 환경>/mapping.json`에 둬요.
- 반복할 수 있는 단일 작업 절차는 스킬로, 여러 작업과 에이전트가 이어지는 흐름은 workflow로 둬요. 예를 들어 `orchestrate` 스킬은 저장소 작업 절차를 맡고, implementer → tester → reviewer로 이어지는 협업 순서는 `task-pipeline` workflow가 정해요.
- 스킬과 에이전트가 읽을 규칙은 자기 frontmatter의 `metadata.rules`에 규칙 파일 이름을 공백으로 나눠 적어요(예: `"git.md spec-folder.md"`). Agent Skills는 문자열 값의 `metadata`를 허용하므로, 스킬은 규격 안에 있어요.
- 규칙(rules)은 `AGENTS.md`와 내용을 겹치지 않게 둬요. `AGENTS.md`는 항상 지키는 제약, 규칙은 작업마다 읽는 기준이에요.

## 파일의 세 가지 종류

| 종류 | 예 | 누가 고치나요 |
|---|---|---|
| 원본 | `AGENTS.md`, `.agents/**`, `.agents/adapters/*/mapping.json` | 나 |
| 직접 작성한 실행 환경 설정 | `CLAUDE.md`, `.claude/settings.json`, `.gemini/settings.json` | 나. 동기화는 `.gemini/settings.json`의 `context.fileName`에 `AGENTS.md`만 더해요 |
| 생성 파일 | `.claude/agents/`, `.claude/skills/`, `.claude/rules/`, `.codex/agents/`, `.agents/skills/*/agents/openai.yaml`, `.gemini/agents/` | `.agents/scripts/sync.py` |

생성 파일 맨 위에는 원본 경로와 "직접 고치지 말라"는 표시가 있어요. 동기화 스크립트는 자기가 만든 파일을 manifest(`.<실행 환경>/.sync-manifest.json`)에 해시와 함께 기록하고, 기록에 없거나 손으로 고친 파일은 덮어쓰지 않아요([11장](11-sync.md)).

## 자산을 어디에 두나요

에이전트와 관련된 내용은 성격에 따라 두는 곳이 정해져 있어요. 새 내용을 더할 때는 먼저 어느 분류인지 정하세요.

| 분류 | 예 | 두는 곳 |
|---|---|---|
| 공통(Universal) | 항상 지키는 제약, 작업 규칙, 에이전트의 역할, 스킬의 절차, 작업 방식 문서 | `AGENTS.md`, `.agents/`, `.agents/docs/` |
| 실행 환경 전용(Provider-specific) | 에이전트의 도구 제한과 모델, 스킬의 자동 호출 금지와 인자 안내, 권한 | `.agents/adapters/<실행 환경>/mapping.json`, `.claude/settings.json` 같은 직접 작성한 설정 |
| 프로젝트 전용 | 구현 순서, 유즈케이스 테스트 명령, 코드 설계, 인프라, 언어·DB·API 명세 규칙, 로컬 환경 작업 | 프로젝트 규칙(`.agents/rules/`, 범위 `Project`)과 프로젝트 스킬. 템플릿은 `.agents/examples/`에 있어요([12장](12-extending.md)) |
| 실행 기록(Runtime) | 대화 기록, 실행 상태, 접속 정보 | 저장소에 넣지 않아요. 실행 상태가 필요하면 `.runtime/`에 두고, Git에서는 빼요 |

같은 내용은 한 곳에만 둬요. 예를 들어 스킬이나 에이전트가 읽을 규칙 목록은 정의마다 `metadata.rules`에 한 번만 적어요.

## 실행 환경이 공통 정의를 읽는 방법

| 공통 정의 | Claude Code | Codex | Gemini CLI |
|---|---|---|---|
| `AGENTS.md` | `CLAUDE.md`의 `@AGENTS.md` | 직접 읽어요 | `.gemini/settings.json`의 `context.fileName` |
| 스킬 | `.claude/skills/`로 생성 | `.agents/skills/`를 직접 읽어요 | `.agents/skills/`를 직접 읽어요 |
| 에이전트 | `.claude/agents/*.md`로 생성 | `.codex/agents/*.toml`로 생성 | `.gemini/agents/*.md`로 생성 |
| 규칙 | `paths`가 있으면 `.claude/rules/`로 생성. 스킬·에이전트가 `metadata.rules`의 규칙을 읽어요 | 스킬·에이전트가 `metadata.rules`의 규칙을 읽어요 | 스킬·에이전트가 `metadata.rules`의 규칙을 읽어요 |

실행 환경별 자세한 내용과 확인 결과는 [10장](10-platforms.md)에 있어요.

## 공통 핵심과 GitHub 업무 체계

에이전트 문서는 두 층으로 나뉘어요.

| 층 | 들어 있는 것 | GitHub 필요 |
|---|---|---|
| 공통 핵심 | `AGENTS.md`, `git.md`, `spec-folder.md`, `priority.md`, `docs.md`, 어댑터, `sync.py` | 아니요 |
| GitHub 업무 체계 | `github.md`, `issue.md`, 스킬 `feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close`, `github-setup`, 에이전트 tester, reviewer, issuer, workflow | 예(`gh`, PR, 이슈, Milestone, Project) |

GitHub 규칙은 `metadata.rules`에 그 규칙을 적은 스킬과 에이전트만 읽어요. 공통 핵심만 쓰려면 [12장](12-extending.md#github-없이-쓰고-싶어요)을 보세요.

---

이전: [01. 시작 전에 준비할 것이 궁금해요](01-setup.md) · 다음: [03. AI와 일을 나누는 방법이 궁금해요](03-how-we-work.md)
