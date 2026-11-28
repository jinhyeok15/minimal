---
name: github-setup
description: 저장소에서 처음 한 번 GitHub 설정(Project와 저장소 연결, Iteration 필드, 라벨)을 확인하고, 빠진 것을 관리자 승인 후 설정한다. 관리자가 직접 실행할 때만 쓴다.
---

# GitHub 설정

이 워크플로우에 필요한 GitHub 설정을 확인하고 맞춘다. 여러 번 실행해도 결과가 같다. 이미 된 설정은 건너뛴다.

시작할 때 `.agents/rules/index.md`를 읽고, "스킬별 rules"의 `github-setup` 행에 적힌 rules를 읽는다. 행이 없거나 적힌 파일이 없으면 이 문서의 절차만 따른다.

## 1. 토큰 권한 확인

```bash
gh auth status
```

토큰 권한에 `project`가 없으면 멈춘다. 브라우저 인증이 필요해서 에이전트가 실행할 수 없으므로, 관리자에게 아래 명령을 안내한다.

```bash
gh auth refresh -s project
```

## 2. 현재 상태 조회

| 설정 | 조회 |
|---|---|
| 저장소에 연결된 Project | `git.md`의 Project 번호 조회 명령 |
| Iteration 필드 | `gh project field-list <Project 번호> --owner <owner>` |
| 라벨 | `gh label list --limit 200` |

## 3. 바꿀 것 보여 주기

조회 결과와 아래 목표를 비교해, 바꿀 항목만 표로 보여 주고 승인을 받는다. 바꿀 것이 없으면 "설정 완료"로 보고하고 끝낸다.

| 설정 | 목표 |
|---|---|
| Project | 저장소에 연결된 Project가 하나 있음. 없으면 저장소 이름으로 만들고 연결한다 |
| Iteration 필드 | Project에 Iteration 필드가 하나 있음. 기간과 값은 관리자가 정한다 |
| 라벨 | `priority.md`의 `blocker`, `critical`, `agent-decision`과 `issue.md`의 `pending-approval`이 있음 |

## 4. 설정

승인을 받은 항목만 실행한다.

```bash
gh project create --owner <owner> --title <repo>
gh project link <Project 번호> --owner <owner> --repo <owner>/<repo>
gh api graphql -f query='mutation($p:ID!){createProjectV2Field(input:{projectId:$p,dataType:ITERATION,name:"Iteration"}){projectV2Field{... on ProjectV2IterationField{id}}}}' -F p=<Project ID>
gh label create <이름> --color <색> --description <설명>
```

- 라벨 설명은 `priority.md`와 `issue.md`의 뜻을 한 줄로 쓴다.
- 권한으로 실패한 항목은 건너뛰고, 필요한 권한과 함께 보고한다.

## 5. 보고

- 바꾼 설정과 그대로 둔 설정
- 실패한 설정과 이유
- 관리자가 GitHub에서 직접 할 일: Iteration 기간 정하기
- feature(Milestone)는 이 스킬에서 만들지 않는다. 관리자가 `/feature-open`으로 만든다
