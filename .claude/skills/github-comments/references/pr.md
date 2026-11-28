# PR 코멘트 대응

## 1. 코멘트 모으기

```bash
gh pr view <번호> --json number,state,headRefName,baseRefName,url
gh api graphql -f query='query($o:String!,$r:String!,$n:Int!){repository(owner:$o,name:$r){pullRequest(number:$n){reviewThreads(first:100){nodes{id isResolved path line comments(first:50){nodes{databaseId body createdAt url}}}}}}}' -F o=<owner> -F r=<repo> -F n=<번호>
gh api --paginate repos/<owner>/<repo>/issues/<번호>/comments
gh api --paginate repos/<owner>/<repo>/pulls/<번호>/reviews
```

처리 대상은 다음과 같다.

- resolve되지 않은 리뷰 스레드 중 마지막 코멘트가 관리자 코멘트인 것
- 뒤에 에이전트 답글이 없는 관리자의 PR 코멘트와 리뷰 본문

## 2. 분류

공통 분류(질문·설명 요청, 결정 필요)는 SKILL.md를 따르고, 질문·설명 요청 스레드는 resolve하지 않는다. PR에만 있는 분류는 아래와 같다.

| 분류 | 예 | 처리 |
|---|---|---|
| 수정 지시 | "~로 수정할 것", "~하도록 변경" | 반영 → push → 답글 → resolve |
| 수정 지시(스택 충돌 우려) | stacked PR 중간 브랜치의 수정이 뒤 번호 브랜치와 겹침 | 4절의 후속 스펙 → 답글. resolve하지 않는다 |

### 스택 충돌 판단

수정할 파일을 뒤 번호 작업 브랜치도 바꿨는지 확인한다.

```bash
gh pr list --state open --json number,headRefName,baseRefName
git diff --name-only <이 PR 작업 브랜치>...<스택 마지막 작업 브랜치>
```

겹치면 "스택 충돌 우려"로 분류한다. 이 PR이 스택의 마지막이거나, 독립 작업이거나, 겹치는 파일이 없으면 "수정 지시"로 분류한다. 같은 형태의 다른 작업에도 적용할지 정해지지 않았으면 "결정 필요"로 답한다.

## 3. 수정 지시 반영

1. PR 작업 브랜치로 이동해 최신 상태로 맞춘다.
   ```bash
   git switch <headRefName> && git pull --ff-only
   ```
2. 스펙 PR(`spec/*`)이면 rules대로 스펙 문서와 명세를 고친다. 리뷰로 지시한 내용은 `plan.md` 결정 사항에 `(관리자 확정)`으로 쓰고 배경에 코멘트 URL을 단다.
3. 작업 PR이면 `.agents/rules/index.md`의 `implementer` 행에 적힌 rules도 읽고, `.agents/agents/implementer.md`의 절차를 따른다. 고친 뒤 rules의 자체 점검과 단위 테스트를 하고, 코드가 바뀌었으면 tester로 검증 테스트를 다시 실행한다.
4. rules대로 커밋하고 push한다.

## 4. 후속 스펙 (스택 충돌 우려)

스택 중간 PR을 직접 고치면 뒤 번호 브랜치와 충돌하므로, 수정 지시를 다음 번호의 새 스펙으로 만든다. 스펙 작업은 dev에서 분리하고, 구현만 스택의 맨 끝에 쌓는다. 구현 코드는 쓰지 않는다. 구현은 관리자가 스펙 PR을 머지한 뒤 `/orchestrate`로 한다.

- **번호**: 스택 마지막 작업 브랜치(열린 PR 중 같은 스택에서 번호가 가장 큰 작업 브랜치)의 번호 + 1. 후속 작업이 여럿이면 그 뒤로 번호를 이어 붙여 스택으로 만든다.
- **스펙 브랜치**: 다른 스펙과 같이 dev에서 분기한다. 후속 작업이 여럿이면 rules의 스택 규칙대로 앞 번호 스펙 브랜치에서 분기한다.
  ```bash
  git switch dev && git pull --ff-only
  git switch -c spec/<NN>-<작업> <dev 또는 앞 번호 스펙 브랜치>
  ```
- **스펙 작성**: `spec` 스킬의 작업마다 스펙 작성 단계와 같고, 다음만 다르다.
  - `plan.md` 개요: 작업 브랜치는 `<type>/<NN>-<작업>`, 분기 원점은 스택 마지막 작업 브랜치다. 분기는 `/orchestrate`가 한다.
  - 결정 사항: 리뷰 코멘트로 지시한 내용은 `(관리자 확정)`으로 쓰고, 배경에 코멘트 URL을 적는다.
  - 참고 문서: 근거가 된 리뷰 코멘트 URL을 적는다.
  - 명세를 바꿔야 하면 명세도 고친다. 작성 규칙은 rules를 따른다.
  - feature: 원래 PR의 Milestone을 그대로 쓴다(`git.md`의 이슈·PR의 feature 조회). 원래 PR에 feature가 없으면 멈추고 관리자에게 feature를 요청한다.
- **PR**: 대상은 dev, 후속 작업이 여럿이면 앞 번호 스펙 브랜치다. 본문에는 스펙 폴더, 목표, 근거 리뷰 코멘트 링크, 명세 변경, 스택 위치(구현이 어느 작업 브랜치 위에 쌓이는지)를 쓴다.
- **답글**: 원래 코멘트에 후속 스펙 PR 번호를 답글로 남긴다(5절 형식).

## 5. 답글

리뷰 스레드는 그 스레드의 첫 코멘트에 답글을 단다.

```bash
gh api --method POST repos/<owner>/<repo>/pulls/<번호>/comments/<첫 코멘트 id>/replies -F body=@<본문 파일>
```

PR 코멘트와 리뷰 본문에는 PR 코멘트로 답하고, 첫 줄 다음에 원래 코멘트 링크를 단다.

```bash
gh pr comment <번호> --body-file <본문 파일>
```

- 수정 지시:
  ```markdown
  /github-comments
  수정했습니다.
  - 변경: <무엇을 어떻게 바꿨는지 한두 줄>
  - 커밋: <SHA>
  - 확인: <점검·테스트 결과>
  ```
- 스택 충돌 우려: `후속 스펙 PR #<번호>에서 처리합니다.`와 그 이유(겹치는 브랜치) 한 줄. 브랜치 스택 구조(어느 브랜치 뒤에 쌓이는지)는 답글에 쓰지 않는다.

### resolve

수정 지시를 반영하고 답글을 남긴 스레드만 resolve한다.

```bash
gh api graphql -f query='mutation($id:ID!){resolveReviewThread(input:{threadId:$id}){thread{isResolved}}}' -F id=<스레드 id>
```

## 6. 요약 코멘트

처리한 코멘트가 있으면 PR에 요약 코멘트를 하나 남긴다.

```markdown
/github-comments
리뷰 대응 요약
- 수정 후 resolve: N건 (<스레드 링크>)
- 후속 스펙: N건 (<PR 링크>)
- 답변: N건 (<스레드 링크>)
- 결정 필요: N건 (<스레드 링크>)
```
