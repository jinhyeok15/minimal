# feature 생애 주기

feature 하나를 열고 마무리할 때까지 관리자와 스킬이 이어지는 흐름이다. 각 단계의 절차는 스킬에 있고, 이 문서는 순서와 넘겨주는 것만 정한다.

## 흐름

| 순서 | 실행 | 주체 | 결과 | 다음 단계로 넘기는 것 |
|---|---|---|---|---|
| 1 | `feature-open` | 관리자가 실행 | Milestone | feature 제목과 id |
| 2 | `prepare-spec` | 관리자가 요청 | 확정한 작업 목록(파일 변경 없음) | 작업 목록 |
| 3 | `spec` | 관리자가 실행 | 스펙 브랜치, `plan.md`, 스펙 PR | 스펙 PR. 관리자가 검토하고 dev에 머지한다 |
| 4 | `orchestrate` | 관리자가 실행 | 작업 PR 머지, 이슈, 승인 대기([작업 파이프라인](task-pipeline.md)) | 이슈 번호 |
| 5 | `github-comments` | 관리자가 이슈·PR에 코멘트를 남긴 뒤 실행 | 답글, 수정, 후속 스펙 PR | 후속 스펙 PR. 3~5를 반복한다 |
| 6 | `feature-close` | 관리자가 실행 | 남은 결정 확인, Project 상태 업데이트, Milestone 닫기 | 없음 |

## 규칙

- feature에서 나온 이슈와 그 후속 작업은 모두 같은 feature에서 끝낸다. 다른 feature로 옮기지 않는다.
- 브랜치, PR, 이슈, 저장소 설정을 바꾸는 스킬(`feature-open`, `spec`, `orchestrate`, `github-comments`, `feature-close`, `github-setup`)은 관리자가 명시적으로 실행할 때만 쓴다. 실행 환경이 자동 호출을 막는 설정을 지원하면 막는다(`adapters/*/mapping.json`).
- 문서와 규칙 변경은 이 흐름과 별도로 `write-docs`로 한다(`git.md`의 문서·규칙 변경).
- 저장소를 처음 쓸 때 한 번 `github-setup`을 실행한다.
