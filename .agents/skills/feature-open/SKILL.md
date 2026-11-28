---
name: feature-open
description: 작업 묶음(feature)을 저장소의 Milestone으로 만들고, 다른 스킬에 넘길 feature 제목과 id(Milestone 번호)를 보고한다. 관리자가 직접 실행할 때만 쓴다. 인자는 <feature 제목> [목표]이다.
---

# feature 만들기

호출 인자: `<feature 제목> [목표]`

feature 하나를 만든다. feature는 저장소의 Milestone 하나다(`git.md`의 feature와 Project). 스펙, 브랜치, PR, 이슈는 만들지 않는다.

시작할 때 `.agents/rules/index.md`를 읽고, "스킬별 rules"의 `feature-open` 행에 적힌 rules를 읽는다. 행이 없거나 적힌 파일이 없으면 이 문서의 절차만 따른다.

## 1. 입력 확인

- feature 제목이 없으면 멈추고 관리자에게 요청한다.
- 목표는 선택이다. 받으면 Milestone 설명에 넣는다.

## 2. 같은 제목 확인

`git.md`의 feature 목록 명령으로 조회한다. 닫힌 Milestone도 포함한다.

- 같은 제목의 feature가 있으면 만들지 않고, 그 feature의 제목, id, 상태를 보고하고 끝낸다.

## 3. 만들기

```bash
gh api --method POST repos/<owner>/<repo>/milestones -f title=<feature 제목> -f description=<목표 또는 빈 문자열> --jq '{number, title, html_url}'
```

마감일(`due_on`)은 넣지 않는다.

## 4. 보고

- feature 제목, id(Milestone 번호), Milestone URL
- 다음 단계: `/spec <feature id 또는 제목> [작업]`
