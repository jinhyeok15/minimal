[English](../en/08-skills-and-agents.md) | **한국어**

# 08. 스킬과 에이전트를 언제 쓰는지 궁금해요

스킬은 내가 실행하는 작업 순서이고, 에이전트는 스킬이 일을 맡기는 AI 작업자예요. 원본은 스킬이 `.agents/skills/`, 에이전트가 `.agents/agents/`에 있어요.

## 스킬

| 스킬 | 실행 방법 | 하는 일 | 언제 쓰나요 |
|---|---|---|---|
| `prepare-spec` | "작업 정리해 줘"처럼 말로 요청 | 할 일을 작업 단위로 나누고 확정해요. 파일을 만들지 않아요 | 할 일 문서를 올린 뒤 |
| `feature-open` | `feature-open <feature 제목> [목표]` | feature를 Milestone으로 만들고 제목과 id(Milestone 번호)를 알려 줘요 | 새 작업 묶음을 시작할 때([05장](05-new-feature.md#1-feature-만들기)) |
| `spec` | `spec <feature id 또는 제목> [작업]` | 스펙 브랜치, `plan.md`, 명세 변경, 스펙 PR을 만들어 feature에 넣어요 | 작업 목록을 확정한 뒤 |
| `orchestrate` | `orchestrate [작업 \| all]` | implementer → tester → reviewer로 구현하고, issuer로 이슈를 올린 뒤 머지하고 보고해요 | 스펙 PR을 머지한 뒤 |
| `github-comments` | `github-comments <PR 또는 이슈 번호>` | 내 코멘트에 답해요. PR이면 수정을 반영하고, 이슈면 확정한 결정을 후속 스펙 PR로 만들어요. 번호만 넘기면 PR인지 이슈인지 AI가 구분해요 | PR이나 이슈에 코멘트를 남긴 뒤([06장](06-review-issues.md#이슈-확인하기)) |
| `feature-close` | `feature-close <feature id 또는 제목>` | AI가 정한 사항을 보여 주고, 확인한 것을 정리한 뒤 Project에 마무리 요약을 남기고 Milestone을 닫아요 | feature를 끝낼 때([06장](06-review-issues.md#ai가-정한-사항-확인하기)) |
| `github-setup` | `github-setup` | 이 워크플로우에 필요한 GitHub 설정을 확인하고 맞춰요 | 처음 한 번([01장](01-setup.md#github-설정-맞추기)) |
| `write-docs` | "README 고쳐 줘"처럼 말로 요청 | README, docs, 규칙, 스킬, 에이전트, 설정을 바꿀 내용을 논의하고, 확정되면 `docs/<작업>` 브랜치에서 반영해 PR을 열어요 | 문서나 규칙을 바꾸고 싶을 때([04장](04-branches.md#문서와-규칙을-바꿀-때)) |

`feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close`, `github-setup`은 브랜치, PR, 이슈, 저장소 설정을 바꾸는 스킬이에요. 그래서 AI가 대화 내용을 보고 스스로 실행하지 못하게 막아 두었어요. 내가 이름으로 직접 실행해야 해요.

사용 순서는 [05장](05-new-feature.md)과 [06장](06-review-issues.md)에 있어요.

## 스킬 실행하기

| 실행 환경 | 직접 실행 | 자동 실행을 막는 방법 |
|---|---|---|
| Claude Code | `/orchestrate all`처럼 `/` 뒤에 이름과 인자를 써요 | `disable-model-invocation: true`. AI는 이 스킬을 목록에서 보지 못해요(확인함) |
| Codex | 스킬 이름과 인자를 넣어 요청해요 | `agents/openai.yaml`의 `policy.allow_implicit_invocation: false`(공식 문서 기준, 실행하지 않음) |
| Gemini CLI | 스킬 이름과 인자를 넣어 요청해요 | 문서화된 스킬별 설정이 없어요. 스킬 설명의 "Use only when the maintainer runs it directly"에 의존해요 |

## 에이전트

에이전트는 `orchestrate`가 실행해요. implementer, tester, reviewer는 작업마다, issuer는 모든 작업이 끝난 뒤 실행해요. 직접 부를 일은 없어요.

| 에이전트 | 하는 일 | 하지 않는 일 |
|---|---|---|
| implementer | 스펙 작업 하나를 규칙의 구현 순서대로 구현하고, 커밋·push·PR까지 해요 | 스펙 범위 밖 작업, 명세와 스펙 수정, README·docs·에이전트 정의 수정, 승인·머지 |
| tester | 검증 테스트를 실행하고 결과를 PR 코멘트로 남겨요 | 파일 수정, 실패 원인 고치기 |
| reviewer | 명세, 인수 조건, 규칙을 기준으로 리뷰하고 판정을 남겨요. 판단 사항마다 중요도를 붙이고, P3~P5는 직접 정해 답글로 남겨요 | 파일 수정, 테스트 실행, 승인·머지 |
| issuer | reviewer가 P1·P2로 표시한 판단 사항을 묶어 같은 feature의 이슈로 올려요 | 파일 수정, 중요도 바꾸기, 승인·머지 |

에이전트가 시작할 때 읽을 규칙은 `.agents/agents/`의 정의마다 `metadata.rules`에 있어요. 동기화가 이 목록을 생성 파일마다 "Rules" 절로 넣어서, 어느 실행 환경에서나 같은 규칙을 읽어요. Claude Code에서는 hook이 규칙을 미리 넣어 줘요([10장](10-platforms.md#claude-code)). 전체 규칙 목록은 [.agents/rules/index.md](../../rules/index.md)에 있어요.

## 프로젝트 담당 스킬

프로젝트마다 그 프로젝트에만 필요한 작업(로컬 환경 실행, 데이터 적재 등)은 프로젝트 담당 스킬로 둬요. 템플릿은 [.agents/examples/project-skills/project-ops/SKILL.md](../../examples/project-skills/project-ops/SKILL.md)에 있어요([12장](12-extending.md#프로젝트-스킬을-더하고-싶어요)).

---

이전: [07. 작업이 멈췄을 때 해결 방법이 궁금해요](07-troubleshooting.md) · 다음: [09. 공통 규칙이 궁금해요](09-rules.md)
