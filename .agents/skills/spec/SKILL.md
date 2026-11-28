---
name: spec
description: prepare-spec에서 확정한 작업 목록을 관리자가 넘긴 feature에 넣어, 작업마다 스펙 브랜치와 스펙 폴더(plan.md), 명세 변경을 만들어 PR을 연다. 관리자가 직접 실행할 때만 쓴다. 인자는 <feature id 또는 제목> [작업]이다.
---

# 스펙 작성

호출 인자: `<feature id 또는 제목> [작업]`

확정된 작업마다 스펙을 작성한다. 스펙 문서와 명세만 다루고 구현 코드는 쓰지 않는다.

시작할 때 `.agents/rules/index.md`를 읽고, "스킬별 rules"의 `spec` 행에 적힌 rules를 읽는다. 행이 없거나 적힌 파일이 없으면 이 문서의 절차만 따른다.

대화에 확정된 작업 목록이 없으면 `prepare-spec`으로 작업을 먼저 정리하고 확정받는다.

## 1. 올린 파일 확인

```bash
git status --porcelain --untracked-files=all specs/
```

`specs/PLAN_TEMPLATE.md`, 명세 파일, 기존 스펙 폴더를 제외한 커밋되지 않은 파일을 확정된 작업에 대응시킨다. 대응이 불분명하면 관리자에게 확인한다.

## 2. feature 찾기

요청의 첫 값으로 feature를 찾는다(`git.md`의 feature와 Project). feature를 만들지 않는다.

- feature 값이 없으면 멈추고 관리자에게 요청한다. feature는 관리자가 `feature-open`으로 만든다.
- id(Milestone 번호)로 먼저 찾고, 없으면 제목으로 찾는다. 맞는 feature가 없거나 제목이 둘 이상 맞으면 멈추고 관리자에게 알린다. 닫힌 feature면 멈추고 관리자에게 알린다.

## 3. 작업마다 스펙 작성

확정된 순서대로 작업마다 반복한다. 스택 작업은 번호 순서대로 한다.

1. **브랜치**: 독립 작업은 `dev`, 스택 작업은 앞 번호의 스펙 브랜치에서 분기한다.
   ```bash
   git switch dev && git pull --ff-only
   git switch -c spec/<작업> <분기 원점>
   ```
2. **스펙 폴더**: `specs/<YYYY-MM-DD>_<작업>/`을 만든다. 날짜는 작성일이며 한 번 실행에서 같은 날짜를 쓴다.
3. **올린 파일 이동**: 이 작업에 대응하는 파일을 스펙 폴더로 옮긴다. 필요하면 내용을 고치거나 나누고, 참고 문서를 새로 만든다.
4. **plan.md**: `specs/PLAN_TEMPLATE.md`로 작성한다. 확정된 내용만 쓰고, 정한 값과 동작은 "결정 사항"에, 참고 문서는 "참고 문서"에 적는다. "결정 사항"에는 rules대로 관리자가 확정한 결정만 쓰고 배경과 이유를 붙인다. 쓰다가 정할 값이나 동작이 생기면 멈추고 관리자에게 선택지와 영향을 제시해 확정받은 뒤 이어서 쓴다. 작업이 기존 코드의 분리 대상 로직(rules의 중복 로직 분리)을 다시 쓰게 되면, 분리를 이 작업의 "범위"와 "수정할 파일"에 넣는다.
5. **명세**: 명세가 있는 프로젝트에서 명세를 바꾸는 작업이면 대상 항목과 그 항목이 참조하는 부분을 명세에 추가하거나 수정한다. 작성 규칙은 rules를 따른다. 미정 사항이 남아 있으면 관리자에게 확인한다.
6. **커밋과 PR**: 독립 작업은 `dev`, 스택 작업은 앞 번호의 스펙 브랜치를 PR 대상으로 한다.
   ```bash
   git add specs/<YYYY-MM-DD>_<작업> <바꾼 명세 파일>
   git commit -m "docs(spec): <작업> 스펙 추가"
   git push -u origin spec/<작업>
   gh pr create --base <PR 대상> --title "docs(spec): <스펙 내용 요약>" --body-file <본문 파일>
   ```
   PR 본문에는 스펙 폴더 경로, 작업 목표, 명세 변경 요약, 스택 순서를 쓴다. PR에 2단계의 feature를 넣고 Project에 추가한다.

## 4. 보고

- feature 제목과 id
- 작업마다 스펙 브랜치, 스펙 폴더, PR URL
- 스택 순서
- 어느 작업에도 대응하지 않아 남은 파일
