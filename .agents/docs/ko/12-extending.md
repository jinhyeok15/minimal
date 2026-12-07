[English](../en/12-extending.md) | **한국어**

# 12. 규칙이나 실행 환경을 더하고 싶어요

이 프로젝트의 에이전트 문서는 공통 정의를 거의 바꾸지 않고 넓힐 수 있게 나눠 두었어요. 무엇을 더하든 원본만 고치고 `python3 .agents/scripts/sync.py`를 실행하세요. 문서·규칙 변경이라 `write-docs` 스킬로 `docs/<작업>` 브랜치에서 바꿔요([04장](04-branches.md#문서와-규칙을-바꿀-때)).

## 프로젝트 규칙을 더하고 싶어요

implementer는 구현 순서가, tester는 유즈케이스 테스트 명령이 규칙에 있어야 일할 수 있어요. 이 두 규칙은 프로젝트마다 달라서 템플릿으로만 둬요.

1. [.agents/examples/project-rules/](../../examples/project-rules/)의 템플릿을 `.agents/rules/`로 복사해요.
   - `workflow.md`: 구현 순서, 자체 점검, 변경량
   - `use-case-test.md`: 유즈케이스 테스트 실행 명령과 작성 규칙
   - `code-design.md`: 코드 설계 규칙(인터페이스 먼저 설계, 의존성 분리, 부가 기능의 계층 분리 등)
   - `infrastructure.md`: 코드로 관리하는 인프라와 이력을 추적할 수 있는 배포
2. `<...>` 자리표시를 프로젝트에 맞게 바꿔요. 코드 규칙, 명세 작성 규칙처럼 필요한 규칙을 더 만들어도 돼요.
3. [.agents/rules/index.md](../../rules/index.md)의 rules 표에 `Project` 범위로 규칙마다 행을 더해요.
4. 그 규칙이 필요한 정의의 `metadata.rules`에 규칙 이름을 더해요.
   - `.agents/agents/implementer.md`: 구현 순서, 코드 설계, 인프라, 코드·테스트 규칙
   - `.agents/agents/reviewer.md`: 코드 설계, 인프라, 코드·테스트 규칙
   - `.agents/agents/tester.md`: 유즈케이스 테스트 규칙
   - 규칙이 필요한 스킬: 그 스킬의 `SKILL.md`

   ```yaml
   metadata:
     rules: "git.md github.md spec-folder.md workflow.md"
   ```
5. 특정 경로의 파일을 다룰 때 자동으로 읽게 하려면 규칙 맨 위에 `paths`를 적어요. Claude Code에서는 `.claude/rules/`로 복사돼 그 경로를 다룰 때 들어와요. Codex와 Gemini CLI는 `paths`를 쓰지 않으므로, 꼭 필요한 규칙은 `metadata.rules`(4번)에도 넣어요.

```markdown
---
paths:
  - "src/**"
---
```

유즈케이스 테스트 명령은 실행 환경의 권한 설정에도 더해야 tester가 확인 없이 실행해요. Claude Code라면 `.claude/settings.json`의 `permissions.allow`에 더해요. 위험한 명령(데이터 삭제, DB 직접 접속 등)은 `permissions.deny`에 더해요.

## 프로젝트 스킬을 더하고 싶어요

로컬 환경 실행, 데이터 적재처럼 프로젝트에만 필요한 작업은 프로젝트 스킬로 둬요. [.agents/examples/project-skills/project-ops/SKILL.md](../../examples/project-skills/project-ops/SKILL.md)는 작업을 읽기·일반·위험 세 단계로 나눠 실행 여부를 정하는 템플릿이에요.

1. 템플릿을 `.agents/skills/project-ops/`로 복사하고 상황 표를 채운 뒤, 읽을 규칙을 `metadata.rules`에 적어요.
2. 상황마다 보조 파일을 `references/`에 둬요. `SKILL.md`는 500줄 이하로 둬요.
3. 저장소를 바꾸는 스킬이면 `.agents/adapters/claude/mapping.json`과 `.agents/adapters/codex/mapping.json`의 `skills`에 자동 실행 막기를 더해요.

## 공통 스킬이나 에이전트를 더하고 싶어요

| 더할 것 | 원본 | 함께 고칠 곳 |
|---|---|---|
| 스킬 | `.agents/skills/<이름>/SKILL.md`. `name`은 폴더 이름과 같고, 영문 소문자·숫자·`-`만 써요. 읽을 규칙은 `metadata.rules`에 적어요 | 필요하면 `mapping.json` |
| 에이전트 | `.agents/agents/<이름>.md`. frontmatter에는 `name`, `description`, `metadata.rules`만 둬요 | 도구 제한은 `mapping.json`의 `agents` |
| 작업 흐름 | `.agents/workflows/<이름>.md` | 그 흐름을 실행하는 스킬 |

- 공통 정의에는 실행 환경 전용 값(도구 이름, 모델, `$ARGUMENTS` 같은 치환 문법)을 넣지 않아요.
- 스킬의 인자는 본문에 글로 설명해요. Claude Code는 받은 인자를 `ARGUMENTS: <값>`으로 붙여 줘요.
- 스킬에서 다른 파일을 가리킬 때는 스킬 폴더 기준 상대 경로(`references/pr.md`)나 저장소 루트 기준 경로(`.agents/workflows/task-pipeline.md`)를 써요. 스킬 폴더 밖을 가리키는 상대 링크는 Claude Code로 복사되면 깨져요.

## 새 실행 환경을 더하고 싶어요

실행 환경 하나는 어댑터 하나예요. 공통 정의는 바꾸지 않아요.

1. `.agents/adapters/<이름>/adapter.py`를 만들어요. 아래 세 가지를 정의해요.

   ```python
   NAME = "<이름>"                         # 폴더 이름과 같아요
   MANIFEST = ".<이름>/.sync-manifest.json"

   def generate(repo):                    # adapters.base.Repo
       return {"<저장소 기준 경로>": b"<내용>"}
   ```

   - `generate`는 파일을 쓰지 않고, 만들 파일의 경로와 내용만 돌려줘요. 같은 입력에는 항상 같은 결과를 돌려줘요.
   - `repo.agents`, `repo.skills`, `repo.rules`에 공통 정의가 들어 있어요. frontmatter 읽기와 쓰기는 `.agents/adapters/base.py`의 함수를 써요.
   - 실행 환경 전용 값은 `.agents/adapters/<이름>/mapping.json`에 둬요.
   - 에이전트 본문은 `adapters.base.with_preamble(agent)`로 만들어요. 그래야 생성 파일에 에이전트의 규칙 목록이 들어가요.
   - 사용자가 가진 파일 안의 설정 하나만 필요하면 파일 전체를 만들지 않아요. `MERGED`(경로)와 `merge(rel, current)`를 정의해요. `merge`는 합친 내용이나, 직접 더할 내용을 알려 주는 문제를 돌려줘요. `.agents/adapters/gemini/adapter.py`의 `.gemini/settings.json`이 예예요.
2. `python3 .agents/scripts/sync.py`를 실행해요. `sync.py`는 `.agents/adapters/*/adapter.py`를 모두 찾아 실행해요. 파일 쓰기, manifest, 내 파일 보호는 `sync.py`가 맡아요.
3. 실행 환경이 네이티브로 읽는 것은 만들지 않아요. 예를 들어 `.agents/skills/`를 직접 읽는 환경이면 스킬을 복사하지 않아요.
4. 그 실행 환경의 CLI로 실제로 읽는지 확인한 뒤 [10장](10-platforms.md)의 확인 결과 표에 더해요. 확인하지 않은 기능은 지원한다고 쓰지 않아요.

어댑터의 책임은 아래와 같아요.

| 책임 | 지금 | 앞으로 |
|---|---|---|
| 설정 매핑 | `mapping.json` | |
| 에이전트 정의 변환 | `generate()` | |
| 스킬 찾기 호환 | 네이티브 경로를 쓰거나 복사해요 | |
| CLI 실행 | 구현하지 않았어요 | 어댑터가 실행 환경의 CLI나 SDK를 불러 에이전트에 일을 맡겨요 |
| 결과 정리 | 구현하지 않았어요 | 실행 결과를 공통 형식으로 바꿔요 |

## 오케스트레이션을 넓히고 싶어요

지금은 메인 세션이 Orchestrator가 되어, 실행 환경의 서브에이전트 기능으로 implementer, tester, reviewer, issuer를 차례로 실행해요. 흐름은 [.agents/workflows/task-pipeline.md](../../workflows/task-pipeline.md)에 있어요.

- workflow는 특정 실행 환경을 정하지 않아요. 예를 들어 reviewer만 다른 실행 환경으로 돌리려면, 어댑터에 CLI 실행 책임을 구현한 뒤 workflow의 "참여자" 표에 실행 환경 대신 받는 것과 돌려주는 것만 지키면 돼요.
- 실행 상태, 결과, 로그를 남겨야 하면 `.runtime/`에 둬요. `.gitignore`에서 빼 두었어요.
- 스케줄러, DB, 메시지 큐, MCP 서버는 넣지 않았어요. 필요할 때 선택으로 더해요.

## GitHub 없이 쓰고 싶어요

공통 정의, 동기화, 검증은 GitHub가 필요 없어요. GitHub 업무 방식은 지울 수 있는 별도 층이에요([02장](02-architecture.md#공통-핵심과-github-업무-체계)).

1. GitHub 스킬을 지워요: `feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close`, `github-setup`.
2. 에이전트 tester, reviewer, issuer와 `.agents/workflows/`의 workflow, 규칙 `github.md`, `issue.md`를 지워요. 다른 곳에서 쓰지 않으면 `priority.md`도 지워요.
3. 지운 이름을 `index.md`, `.agents/adapters/claude/mapping.json`과 `.agents/adapters/codex/mapping.json`의 `skills`·`agents`, 남은 정의의 `metadata.rules`에서 빼요.
4. implementer와 `write-docs`는 `gh`로 PR을 열어요. 그 단계를 바꾸거나 함께 지워요.
5. `python3 .agents/scripts/sync.py`를 실행해요. 동기화가 지운 정의의 생성 파일을 지워요.

## 새 언어를 더하고 싶어요

1. [.agents/rules/docs.md](../../rules/docs.md)의 언어 표에 행을 더해요.
2. `README.<코드>.md`와 `.agents/docs/<코드>/`를 만들고, 모든 문서를 같은 파일 이름으로 옮겨요.
3. 모든 문서의 첫 줄(언어 전환 줄)에 새 언어를 더해요.

---

이전: [11. 설정을 동기화하는 방법이 궁금해요](11-sync.md) · 다음: [부록. 용어의 뜻이 궁금해요](glossary.md)
