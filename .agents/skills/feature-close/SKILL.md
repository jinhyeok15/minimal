---
name: feature-close
description: feature 하나를 마무리한다. feature의 PR 머지와 P1·P2 이슈 처리를 확인하고, 남은 P3~P5 판단 사항을 관리자에게 보여 준 뒤 확인받은 스레드를 resolve하고 Project 상태 업데이트로 마무리를 남긴 뒤 Milestone을 닫는다. 관리자가 직접 실행할 때만 쓴다. 인자는 <feature id 또는 제목>이다.
---

# feature 마무리

호출 인자: `<feature id 또는 제목>`

feature 하나에서 에이전트가 정한 사항(P3~P5)을 관리자가 확인하고 feature를 마무리한다. feature는 `git.md`의 feature와 Project 규칙대로 id나 제목으로 찾는다.

시작할 때 `.agents/rules/index.md`를 읽고, "스킬별 rules"의 `feature-close` 행에 적힌 rules를 읽는다. 행이 없거나 적힌 파일이 없으면 이 문서의 절차만 따른다.

## 1. 마무리할 수 있는지 확인

`git.md`의 feature에 속한 이슈·PR 조회 명령으로 feature의 항목을 모은 뒤 확인한다.

- feature의 PR(스펙 PR, 작업 PR, 이슈의 후속 스펙과 작업 PR)이 모두 머지되었거나 닫혔다.
- feature의 `blocker`, `critical` 이슈가 모두 닫혔다.

하나라도 남았으면 남은 PR과 이슈만 보고하고 멈춘다. `pending-approval` 이슈가 열려 있으면 함께 알린다.

## 2. 남은 결정 모으기

`agent-decision` 라벨이 붙은 PR에서 resolve되지 않은 P3~P5 스레드를 모은다. 첫 코멘트가 `(reviewer)`이고 다음 줄이 `[P3]`, `[P4]`, `[P5]`로 시작하는 스레드다.

## 3. 관리자에게 보여 주기

```
남은 결정: <N>건
| # | 중요도 | PR | 내용 | 결정 | 근거 | 적용 |
|---|---|---|---|---|---|---|
| 1 | P3 | #<PR> | <내용> | <결정> | 결정 기준 <번호>(<이름>) | <커밋 / 하지 않음> |
```

관리자가 항목마다 확인하거나, 바꿀 것을 지시한다.

- 확인한 항목: 스레드를 resolve한다.
- 바꿀 항목: 스레드에 관리자 지시를 답글로 남기고 resolve한다. 반영할 작업은 후속 작업으로 정리해 보고한다(스펙 작성은 하지 않는다).

## 4. 마무리

PR의 P3~P5 스레드가 모두 resolve되면 `agent-decision` 라벨을 뗀다. 모든 PR에서 라벨을 떼면 Project에 상태 업데이트로 요약을 남기고 feature(Milestone)를 닫는다. 상태 값(`status`)은 Project 전체에 표시되므로 넣지 않는다.

```bash
gh api graphql -f query='mutation($id:ID!){resolveReviewThread(input:{threadId:$id}){thread{isResolved}}}' -F id=<스레드 ID>
gh pr edit <PR 번호> --remove-label agent-decision
gh api graphql -f query='mutation($p:ID!,$b:String!){createProjectV2StatusUpdate(input:{projectId:$p,body:$b}){statusUpdate{id}}}' -F p=<Project ID> -F b=@<요약 파일>
gh api --method PATCH repos/<owner>/<repo>/milestones/<feature id> -f state=closed
```

Project ID는 `gh project view <Project 번호> --owner <owner> --format json --jq .id`로 조회한다.

요약:

```
/feature-close
feature 마무리: <feature 제목> (<feature id>)
- 머지한 PR: #<번호>, ...
- 이슈: #<번호>, ...
- 확인한 결정: <N>건
- 후속 작업: <없음 / 내용>
```

## 5. 보고

feature 제목, Milestone URL, 상태 업데이트를 남긴 Project URL, 확인한 결정 수, 후속 작업만 짧게 보고한다.
