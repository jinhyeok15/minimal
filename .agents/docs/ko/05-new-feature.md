[English](../en/05-new-feature.md) | **한국어**

# 05. 새 기능은 어떻게 만드나요?

feature를 만들고, 할 일 문서를 올린 뒤 스킬 세 개를 차례로 실행하면 돼요. `prepare-spec`으로 작업을 정리하고, `spec`으로 스펙을 만들고, `implement`로 구현을 맡겨요.

## 1. feature 만들기

feature는 함께 다루는 작업 묶음이에요. 저장소의 Milestone 하나로 만들어요. Milestone 화면(저장소 **Issues** → **Milestones**)을 열면 feature마다 스펙 PR, 작업 PR, 이슈와 진행률이 모여 보여요. 목표는 Milestone 설명에 적혀요.

1. feature 제목을 정해요. 목표를 한두 줄 함께 적어도 돼요.
2. `feature-open <feature 제목> [목표]`를 실행해요.
3. AI가 feature 제목과 id(Milestone 번호)를 알려 줘요. 다음 단계에서 둘 중 하나를 넘겨요.

이미 있는 feature에 작업을 더할 때는 이 단계를 건너뛰어요.

## 2. 할 일 정리하기

1. 할 일을 적은 문서(요구 사항, 기획 메모 등)를 `specs/`에 올려요. 커밋하지 않아도 돼요.
2. "작업 정리해 줘"라고 요청해요. `prepare-spec`이 실행돼요.
3. AI가 작업마다 이름, 브랜치 종류, 분기 원점, 대상, 명세 변경, 미정 사항을 표로 보여 줘요.
4. 미정 사항에 답하고 작업 목록을 확정해요.

작업을 나누는 기준은 [spec-folder.md의 작업 단위](../../rules/spec-folder.md#work-units)에 있어요. 함께 배포되고 함께 롤백되어야 하는 변경을 하나로 묶고, 300줄 안팎을 기준으로 봐요.

## 3. 스펙 만들기

`spec <feature id 또는 제목>`을 실행해요. AI가 작업마다 아래를 만들고, 스펙 PR을 그 feature에 넣어요. feature를 넘기지 않거나 찾지 못하면 AI가 멈추고 물어봐요.

- 스펙 브랜치 `spec/<작업>`
- 스펙 폴더 `specs/<YYYY-MM-DD>_<작업>/`와 `plan.md`
- 명세가 있는 프로젝트면 명세 변경
- 스펙 PR

`plan.md`는 `specs/PLAN_TEMPLATE.md`로 써요. 이 파일이 없으면 AI가 `spec` 스킬의 [assets/PLAN_TEMPLATE.md](../../skills/spec/assets/PLAN_TEMPLATE.md)를 `specs/`에 복사해요.

`plan.md`에는 "Approach"(구현 방법) 절이 있어요. 작업의 소프트웨어 설계, 즉 어떤 파일과 모듈을 어떻게, 왜 바꾸는지를 적어요. 스펙 PR을 머지하면 이 설계를 승인한 것이고, implementer는 이 설계를 따라요.

스펙을 쓰다가 정할 값이나 동작이 생기면 AI가 모든 작업에서 모아, 스펙 PR을 열기 전에 선택지를 한 번에 보여 줘요. 쓰는 사람에게 한 약속이나 쓰는 사람이 겪는 결과는 AI가 정하지 않아요. 내가 정한 결정은 `plan.md`의 "Decisions"(결정 사항)에 들어가요. 스펙 PR에서 구현 방법, 결정 사항, 명세를 확인하고 머지해요.

## 4. 구현 맡기기

검증 환경을 준비한 뒤(프로젝트 규칙에 적힌 준비) `implement`를 실행해요.

| 실행 | 대상 |
|---|---|
| `implement` | 가장 최신 스펙. 스택 작업이면 같은 스택 전체 |
| `implement <작업>` | 지정한 작업 |
| `implement all` | 남은 스펙 전부. 오래된 순서로 진행해요 |

작업마다 이렇게 진행해요. 이 순서는 [.agents/workflows/task-pipeline.md](../../workflows/task-pipeline.md)에 정해져 있어요.

```text
작업 브랜치 생성
→ implementer  구현하고 작업 PR을 열어요
→ tester       유즈케이스 테스트를 실행하고 결과를 PR 코멘트로 남겨요
→ reviewer     명세·인수 조건·규칙을 기준으로 리뷰하고 판정을 남겨요
→ 스펙 폴더 제거
```

모든 작업이 끝나면 이어서 이렇게 진행해요.

```text
→ issuer       리뷰에서 나온 문제(P1·P2), 결정, 확인 사항을 묶어 같은 feature의 이슈로 올려요
→ 승인 대기      승인하지 않으면 이후 작업에 지장이 생기는 항목은 이슈로도 올려요
→ 보고
```

- 테스트가 실패하거나 리뷰 판정이 "changes needed"(수정 필요)이면 implementer가 고쳐요.
- 끝나면 머지할 작업 PR(순서와 대상 브랜치), 새 이슈, AI가 정한 사항이 있는 PR 수, 승인 대기 항목을 보고해요.
- 여러 작업을 실행하면 마지막에 모아서 보고해요. 중간에 처리하지 못한 작업은 건너뛰고 이유를 함께 알려 줘요.

보고를 받으면 [06장](06-review-issues.md)처럼 이슈를 확인하고, 작업 PR을 검토해 보고의 순서대로 머지해요.

---

이전: [04. 브랜치 전략이 궁금해요](04-branches.md) · 다음: [06. AI가 올린 이슈는 어떻게 확인하나요?](06-review-issues.md)
