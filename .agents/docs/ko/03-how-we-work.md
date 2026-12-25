[English](../en/03-how-we-work.md) | **한국어**

# 03. AI와 일을 나누는 방법이 궁금해요

이 프로젝트에서는 브랜치를 만드는 일부터 구현, 테스트, 리뷰를 거쳐 작업 PR을 여는 데까지 AI가 해요. PR 머지는 `dev`, `main` 모두 내가 해요. 나는 무엇을 할지 정하고, AI가 이슈로 올린 결정 사항만 확인해요. 작업 순서는 스킬로 정해져 있어서, 스킬을 순서대로 실행하면 작업이 이어져요.

## 내가 하는 일과 AI가 하는 일

| 단계 | 내가 하는 일 | AI가 하는 일 |
|---|---|---|
| feature | 작업 묶음(feature)의 제목을 정하고 `feature-open`을 실행해요 | feature를 Milestone으로 만들고 제목과 id를 알려 줘요 |
| 작업 정리 | 할 일 문서를 `specs/`에 올리고, 미정 사항을 정해요 | 작업 단위, 이름, 브랜치, 순서를 정리해 제안해요(`prepare-spec`) |
| 스펙 | `spec <feature>`를 실행하고, 스펙 PR에서 구현 방법을 검토한 뒤 머지해요 | 스펙 브랜치, 코드를 어떻게 바꿀지(구현 방법)를 적은 `plan.md`, 명세 변경을 만들고 PR을 열어 feature에 넣어요(`spec`) |
| 구현 | `implement`를 실행해요 | 구현(implementer) → 유즈케이스 테스트(tester) → 리뷰(reviewer) → 이슈 작성(issuer)까지 하고, 머지할 PR을 보고해요 |
| 결정 | 이슈를 읽고 정한 뒤 `github-comments`를 실행해요. 승인 대기 항목에 답해요 | 내가 정할 사항만 이슈로 올리고, 나머지는 규칙의 기준으로 정해 기록해요. 이슈에 남긴 결정은 후속 스펙으로 만들어요(`github-comments`) |
| 마무리 | `feature-close`를 실행해요 | 열린 결정·확인 이슈와 AI가 정한 사항을 모아 보여 주고, 확인한 것을 정리해요. 남은 스펙 폴더를 지우는 PR을 연 뒤 Project에 마무리 요약을 남기고 Milestone을 닫아요 |
| 문서·규칙 변경 | README, docs, 규칙, 스킬을 어떻게 바꿀지 정해요 | 바꿀 내용을 제안하고, 확정되면 별도 브랜치에서 반영해 PR을 열어요(`write-docs`) |

스킬을 실행하는 방법은 실행 환경마다 달라요. Claude Code에서는 `/implement`처럼 `/` 뒤에 스킬 이름을 써요. 다른 실행 환경은 [08장](08-skills-and-agents.md#스킬-실행하기)을 보세요.

AI가 멈추고 나에게 요청하는 경우도 있어요. 검증 환경을 켜 달라는 요청, 권한 승인, 결정이 필요한 선택지예요([07장](07-troubleshooting.md)).

## 전체 흐름

이 흐름은 [.agents/workflows/feature-lifecycle.md](../../workflows/feature-lifecycle.md)에 정해져 있어요.

![나와 AI가 feature를 만들고 닫을 때까지 주고받는 대화](../assets/workflow-chat.ko.svg)

- feature에서 나온 이슈와 그 후속 작업은 모두 같은 feature에서 끝내요.
- 스펙과 구현은 브랜치와 PR이 따로 있어요. 브랜치 규칙은 [04장](04-branches.md)에서 설명해요.
- 단계별 자세한 내용은 [05장](05-new-feature.md)(작업 정리 → 구현)과 [06장](06-review-issues.md)(이슈 확인과 마무리)에 있어요.

## 검증 환경이 필요한 이유

tester는 내 컴퓨터의 로컬 환경에서 유즈케이스 테스트를 실행해요. 유즈케이스 테스트가 무엇이고 무엇이 필요한지는 프로젝트 규칙에 정해요([12장](12-extending.md#프로젝트-규칙을-더하고-싶어요)). 예를 들어 로컬 DB로 테스트하는 프로젝트라면 `implement`를 실행하기 전에 DB를 켜고 데이터를 넣어 둬야 해요.

---

이전: [02. 에이전트 문서 관리 방식이 궁금해요](02-architecture.md) · 다음: [04. 브랜치 전략이 궁금해요](04-branches.md)
