---
name: orchestrate
description: dev에 있는 스펙(specs/<날짜>_<작업>/plan.md)을 implementer, tester, reviewer 에이전트로 직렬 구현·검증·리뷰하고, issuer로 이슈를 연 뒤 작업 PR을 머지하고 보고한다. 관리자가 직접 실행할 때만 쓴다. 인자는 [작업 | all]이다.
---

# 작업 오케스트레이션

호출 인자: `[작업 | all]`

메인 세션이 Orchestrator다. 작업은 한 번에 하나씩 직렬로 진행한다. 에이전트 협업 순서, 넘겨줄 것, 재시도 횟수, 진행 규칙, 멈춤과 건너뜀은 작업 파이프라인(`.agents/workflows/task-pipeline.md`)을 따른다. 이 문서는 그 흐름 안의 저장소 작업을 정한다.

시작할 때 `.agents/rules/index.md`를 읽고, "스킬별 rules"의 `orchestrate` 행에 적힌 rules를 읽는다. 행이 없거나 적힌 파일이 없으면 이 문서의 절차만 따른다.

## 1. 스펙 선택

```bash
git switch dev && git pull --ff-only
ls -d specs/*_*/
```

- **작업 지정**: 해당 `<작업>`의 스펙 폴더
- **작업 미지정**: 날짜가 가장 최신인 스펙. 스택 작업이면 같은 스택 전체를 번호 순서로 진행한다.
- **전체 실행**(`all`, 전체 스펙 실행 등): 남은 스펙 전부. 날짜가 오래된 순서로, 스택 작업은 번호 순서로 진행한다.

같은 `<작업>`의 작업 브랜치가 원격에 이미 있으면 진행 중으로 보고 제외한다. 고를 스펙이 없으면 멈추고 보고한다.

스펙마다 feature를 찾는다. 스펙 PR의 Milestone이다(`git.md`의 이슈·PR의 feature 조회). feature를 만들지 않는다. 값이 없으면 그 스펙은 스펙을 바꿔야 하는 경우로 보고 건너뛴다.

```bash
gh pr list --state merged --head spec/<작업> --json number,milestone --jq '.[0]'
```

## 2. 작업 브랜치

`plan.md` 개요의 작업 브랜치 이름을 쓴다. 독립 작업은 `dev`, 스택 작업은 앞 번호 작업 브랜치에서 분기하고 그 브랜치를 PR 대상으로 한다. 리뷰 후속 스펙(`github-comments`의 후속 스펙)은 `plan.md`의 분기 원점(스택 마지막 작업 브랜치)에서 분기한다. 이 분기 원점에는 스펙 폴더가 없으므로, 작업 브랜치를 만든 직후 dev의 스펙 폴더를 가져와 커밋한다.

```bash
git switch -c <type>/<작업> <분기 원점>
```

```bash
git checkout origin/dev -- specs/<YYYY-MM-DD>_<작업>
git commit -m "docs(spec): <작업> 스펙 가져오기"
```

## 3. 구현, 검증 테스트, 리뷰

작업 파이프라인의 "작업 하나의 흐름"대로 implementer, tester, reviewer를 실행한다. implementer가 PR을 만들면 PR에 스펙의 feature를 넣고 Project에 추가한다.

## 4. 스펙 폴더 제거

리뷰가 통과하면 작업 브랜치에서 스펙 폴더를 지운다.

```bash
git rm -r specs/<YYYY-MM-DD>_<작업>
git commit -m "docs(spec): <작업> 스펙 제거"
git push
```

## 5. 이슈 작성

실행한 작업이 모두 끝나면 feature마다 아래를 한다.

1. issuer 에이전트를 실행한다. 넘길 것은 feature 제목과 id, 이번 실행에서 만든 그 feature의 작업 PR 번호 목록이다.
2. 승인 대기 항목을 정리한다. 승인 대기는 정할 것은 없지만 관리자 승인 없이는 실행할 수 없는 작업이다(예: 스키마가 바뀌어 로컬 DB를 재초기화해야 함, 외부에 게시하는 작업).
   - 항목마다 "이후 절차가 이 작업의 결과를 전제로 쓰는가"를 판단한다. 쓰면 "지장 있음"이다.
   - "지장 있음" 항목은 최종 보고 전에 `issue.md`의 승인 대기 이슈로 열고, 항목이 나온 작업의 feature를 넣는다. 작성자 표시는 `/orchestrate`다.

## 6. 머지

feature마다 작업 PR을 앞 번호부터 merge commit으로 머지한다.

```bash
gh pr view <번호> --json baseRefName,mergeable
gh pr edit <번호> --base dev
gh pr merge <번호> --merge --delete-branch
git switch dev && git pull --ff-only
```

- 머지하면서 작업 브랜치를 지운다. 앞 번호 PR을 머지한 뒤에도 다음 PR 대상이 dev가 아니면 dev로 바꾼다.
- 모든 PR을 머지한 뒤 로컬 브랜치를 dev로 옮긴다.
- `mergeable`이 `CONFLICTING`이거나 머지가 실패하면, 그 PR과 그 뒤 번호 PR은 머지하지 않고 보고한다. 충돌을 직접 고치지 않는다.
- 건너뛴 작업의 PR은 머지하지 않는다.

## 7. 최종 보고

아래를 보고하고 기다린다.

- 머지한 PR, 머지하지 못한 PR과 이유
- 새 이슈: `blocker` 먼저, 그다음 `critical`
- `agent-decision` 라벨이 붙은 PR 수(남은 결정은 `feature-close`에서 확인한다)
- 승인 대기

  ```
  승인 대기: <N>건 (승인하시면 진행합니다)
  | # | 작업 | 대상 | 실행 내용 | 승인하지 않으면 |
  |---|---|---|---|---|
  | 1 | <작업> | #<PR> | <명령이나 절차> | <지장 있음: 이슈 #<번호> / 지장 없음> |
  ```

- 건너뛴 작업과 이유

승인을 받은 항목은 실행하고, 승인 대기 이슈가 있으면 실행 결과를 코멘트로 남긴 뒤 닫는다.
