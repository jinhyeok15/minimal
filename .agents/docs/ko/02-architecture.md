[English](../en/02-architecture.md) | **한국어**

# 02. 에이전트 문서 관리 방식이 궁금해요

이 프로젝트의 에이전트 문서는 세 부분으로 나뉘어요. 모든 에이전트가 먼저 읽는 진입점 `AGENTS.md`, 에이전트 정의의 원본인 `.agents/`, 실행 환경마다 원본에서 만든 호환 계층(`.claude/`, `.codex/`, `.gemini/`)이에요. 에이전트가 무엇을 하는지는 `.agents/`에 한 번만 쓰고, Claude Code나 Codex 같은 실행 환경은 그 원본에서 만든 파일을 읽어요. 그래서 실행 환경을 바꾸거나 더해도 같은 규칙과 절차로 일해요.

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
│   ├── scripts/         동기화, 에이전트 실행 스크립트
│   ├── docs/            사용자 문서(en, ko)
│   ├── examples/        프로젝트 규칙과 스킬 템플릿
│   └── settings.json    실행 환경별 값과 에이전트마다 쓸 실행 환경
├── .claude/             Claude Code 호환 계층
├── .codex/              Codex 호환 계층
└── .gemini/             Gemini CLI 호환 계층
```

## AGENTS.md와 CLAUDE.md

`AGENTS.md`는 여러 AI 도구가 함께 읽는 지침 파일이에요([AGENTS.md](https://agents.md/) 형식). 대화 내용과 관계없이 항상 지키는 제약과, `.agents/`의 구성을 적어 둬요. 작업마다 읽는 기준은 `.agents/rules/`에 따로 둬요.

`CLAUDE.md`는 Claude Code가 읽는 진입점이에요. `AGENTS.md`와 `.agents/rules/git.md`를 불러오기만 해요.

## .agents/의 역할

`.agents/`는 에이전트에 관한 모든 정의의 원본이에요. 에이전트, 규칙, 스킬, 작업 흐름을 실행 환경과 관계없이 여기에 한 번만 써요. 실행 환경마다 다른 값은 `.agents/settings.json`에, 변환 코드는 `.agents/adapters/`에 둬요. 정의를 고친 뒤 동기화 스크립트를 실행하면, 실행 환경이 읽는 파일이 호환 계층에 만들어져요([11장](11-sync.md)).

### agents/

에이전트 정의를 둬요. 에이전트는 스킬이 일을 맡기는 AI 작업자예요. 파일 하나(`.agents/agents/<이름>.md`)가 에이전트 하나의 역할, 책임, 제약이에요. frontmatter에는 `name`, `description`, `metadata.rules`를 적어요. 지금은 implementer, tester, reviewer, issuer가 있어요([08장](08-skills-and-agents.md#에이전트)).

### rules/

작업 규칙을 둬요. 스킬과 에이전트는 자기 frontmatter의 `metadata.rules`에 적힌 규칙을 시작할 때 읽어요. `index.md`가 전체 규칙 목록이에요. 규칙은 범위에 따라 세 가지로 나뉘어요.

| 범위 | 예 |
|---|---|
| 공통 | `git.md`, `spec-folder.md`, `priority.md`, `docs.md` |
| GitHub | `github.md`, `issue.md` |
| 프로젝트 | 구현 순서, 유즈케이스 테스트처럼 프로젝트가 더하는 규칙 |

규칙 내용은 [09장](09-rules.md)에 정리했어요.

### skills/

스킬을 둬요. 스킬은 내가 실행하는 작업 순서예요. 폴더 하나(`.agents/skills/<이름>/`)가 스킬 하나이고, `SKILL.md`와 보조 파일이 들어 있어요. 형식은 [Agent Skills](https://agentskills.io/specification) 규격을 따라요([08장](08-skills-and-agents.md)).

### workflows/

여러 스킬과 에이전트가 이어지는 흐름을 둬요. 스킬 하나는 반복할 수 있는 단일 작업 절차이고, workflow는 그 절차와 에이전트가 이어지는 순서와 주고받는 내용을 정해요.

| 파일 | 내용 |
|---|---|
| `feature-lifecycle.md` | feature를 열 때부터 닫을 때까지 나와 스킬이 이어지는 순서 |
| `task-pipeline.md` | 스펙 하나를 머지할 수 있는 PR로 만드는 implementer → tester → reviewer 협업 순서 |

### adapters/

공통 정의를 실행 환경의 형식으로 바꾸고, 실행 환경으로 에이전트를 실행하는 코드를 둬요. 실행 환경 하나가 폴더 하나예요.

| 파일 | 내용 |
|---|---|
| `base.py` | 모든 어댑터가 함께 쓰는 정의와 설정 읽기, frontmatter 처리 |
| `<실행 환경>/adapter.py` | 그 실행 환경이 읽는 파일을 만들고, 그 실행 환경의 CLI로 에이전트를 실행하는 코드 |

새 실행 환경을 더하는 방법은 [12장](12-extending.md#새-실행-환경을-더하고-싶어요)에 있어요.

### scripts/

| 파일 | 하는 일 |
|---|---|
| `sync.py` | 어댑터를 실행해 호환 계층의 파일을 만들고 고쳐요([11장](11-sync.md)) |
| `run_agent.py` | `settings.json`에 정한 실행 환경, 모델, effort로 에이전트 하나를 실행해요([12장](12-extending.md#에이전트마다-실행-환경을-정하고-싶어요)) |
| `install.py` | minimal을 다른 프로젝트에 설치해요 |
| `validate.py` | 공통 정의와 생성 파일이 서로 맞는지 검사해요 |
| `check_docs.py` | README와 docs의 링크와 형식을 검사해요 |

`install.py`, `validate.py`, `check_docs.py`는 minimal 저장소용이라 다른 프로젝트에 설치할 때 복사하지 않아요.

### docs/

지금 읽는 사용자 문서예요. 언어마다 폴더(`en/`, `ko/`)가 있고, 파일 이름과 구조가 같아요. 그림은 `assets/`에 둬요.

### examples/

프로젝트마다 채워 쓰는 템플릿이에요. `.agents/rules/`나 `.agents/skills/`로 복사해 쓰고, 그대로는 읽히지 않아요([12장](12-extending.md)).

| 폴더 | 템플릿 |
|---|---|
| `project-rules/` | 구현 순서, 유즈케이스 테스트, 코드 설계, 인프라 규칙 |
| `project-skills/` | 로컬 환경 실행, 데이터 적재 같은 프로젝트 담당 스킬 |

### settings.json

프로젝트가 에이전트에 맞게 바꾸는 설정이에요. 세 종류의 항목이 있어요.

| 항목 | 내용 | 반영되는 때 |
|---|---|---|
| `language` | AI가 스펙, PR, 이슈, 코멘트, 리뷰를 쓰는 언어. `ko`, `en` 같은 언어 코드로 써요. 비어 있으면 AI가 내가 쓰는 언어로 써요 | 다음에 실행할 때 |
| `run` | 에이전트마다 실행할 실행 환경, 모델, effort. `run_agent.py`가 읽어요 | 다음에 에이전트를 실행할 때 |
| `claude`, `codex`, `gemini` | 그 실행 환경에만 있는 값. 에이전트의 도구 제한, 스킬의 자동 실행 막기 등. `sync.py`가 그 실행 환경의 생성 파일에 넣어요 | `sync.py`를 실행한 뒤 |

실행 환경마다 다른 값은 공통 정의가 아니라 여기에 둬요. 그래서 같은 정의로 실행 환경마다 가진 기능을 살릴 수 있어요. `run`을 정하는 방법은 [12장](12-extending.md#에이전트마다-실행-환경을-정하고-싶어요)에 있어요.

## 공통 핵심과 GitHub 업무 체계

`.agents/`의 정의는 두 층으로 나뉘어요.

| 층 | 들어 있는 것 | GitHub 필요 |
|---|---|---|
| 공통 핵심 | `AGENTS.md`, `git.md`, `spec-folder.md`, `priority.md`, `docs.md`, 어댑터, `sync.py` | 아니요 |
| GitHub 업무 체계 | `github.md`, `issue.md`, 스킬 `feature-open`, `spec`, `implement`, `github-comments`, `feature-close`, `github-setup`, 에이전트 tester, reviewer, issuer, workflow | 예(`gh`, PR, 이슈, Milestone, Project) |

GitHub 규칙은 `metadata.rules`에 그 규칙을 적은 스킬과 에이전트만 읽어요. 공통 핵심만 쓰려면 [12장](12-extending.md#github-없이-쓰고-싶어요)을 보세요.

## 호환 계층

호환 계층은 실행 환경마다 그 환경이 읽는 위치에 둔 설정이에요. 대부분은 `sync.py`가 `.agents/`에서 만든 생성 파일이에요. 생성 파일 맨 위에는 원본 경로와 "직접 고치지 말라"는 표시가 있어요. 생성 파일은 직접 고치지 않아요. 원본을 고친 뒤 동기화하세요.

| 호환 계층 | 들어 있는 것 |
|---|---|
| `.claude/` | `agents/`, `skills/`, `rules/`(생성 파일), `settings.json`(내가 고치는 권한 설정), `.sync-manifest.json` |
| `.codex/` | `agents/*.toml`(생성 파일), `.sync-manifest.json`. 스킬은 `.agents/skills/`를 직접 읽고, 자동 실행 막기는 `.agents/skills/<이름>/agents/openai.yaml`(생성 파일)에 있어요 |
| `.gemini/` | `agents/*.md`(생성 파일), `settings.json`(내 파일. 동기화는 `context.fileName`에 `AGENTS.md`만 더해요), `.sync-manifest.json` |

`.sync-manifest.json`은 동기화 스크립트가 만든 파일과 해시를 적은 기록이에요. 실행 환경별 자세한 내용은 [10장](10-platforms.md)에 있어요.

---

이전: [01. 시작 전에 준비할 것이 궁금해요](01-setup.md) · 다음: [03. AI와 일을 나누는 방법이 궁금해요](03-how-we-work.md)
