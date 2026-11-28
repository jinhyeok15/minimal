# 이슈 작성 규칙

에이전트가 GitHub 이슈를 열 때 적용한다. 이슈의 종류는 결정 이슈, 측정 이슈, 승인 대기 이슈 세 가지다.

## 독자와 문장

`docs.md`의 "독자"와 "문장"을 따른다. 이슈에서는 아래를 더 지킨다.

- 이슈만 읽고 무엇을 정하거나 승인해야 하는지 알 수 있게 쓴다.
- 결론이나 추천을 쓰지 않는다. 선택지와 영향만 쓴다.

## 제목

정하거나 승인할 내용을 한 줄로 쓴다. 중요도는 제목에 쓰지 않고 라벨로 붙인다.

## 본문

첫 줄은 작성자 표시다(`git.md`의 코멘트 작성자 표시). 같은 주제의 판단 사항은 이슈 하나로 묶고, "무엇을 정해야 하나요?" 아래에 체크리스트로 쓴다.

결정 이슈(P1, P2):

```markdown
(<작성자>)
## 무엇을 정해야 하나요?
<상황 2~3문장. 처음 보는 사람도 알 수 있게 용어를 풀어 써요>

## 왜 정해야 하나요?
<정하지 않으면 생기는 일. 조건과 수치로 써요>

## 선택지
| 선택지 | 바뀌는 것 | 영향 |
|---|---|---|

## 더 알아보기
- 관련 PR: #<번호>
- 리뷰 스레드: <URL>
```

측정 이슈(P2, 검증이나 측정이 필요한 항목): "선택지" 대신 아래 두 절을 쓴다.

```markdown
## 어떻게 확인하나요?
<실행할 명령이나 절차, 결과에서 볼 곳>

## 결과에 따라 정할 것
<문제가 보이면 고를 수 있는 방법과 영향>
```

승인 대기 이슈(승인하지 않으면 이후 작업에 지장이 생기는 실행 작업):

```markdown
(<작성자>)
## 무엇을 승인해야 하나요?
<실행할 작업과 대상>

## 승인하지 않으면 어떻게 되나요?
<지장이 생기는 이후 작업>

## 승인하면 하는 일
<실행할 명령이나 절차>
```

## 라벨

| 종류 | 라벨 |
|---|---|
| 결정 이슈, 측정 이슈 | `priority.md`의 중요도 라벨, 저장소에 있는 유형 라벨 |
| 승인 대기 이슈 | `pending-approval`. 중요도 라벨은 붙이지 않는다 |

## 연결

- 이슈에 판단 사항이 나온 PR의 feature(Milestone)를 넣고, Project에 추가한다(`git.md`의 feature와 Project).
- 열기 전에 같은 내용의 열린 이슈가 있는지 찾는다. 있으면 새로 열지 않고 그 이슈에 코멘트로 항목과 출처를 더한다.

```bash
# 저장소 ID와 라벨 ID 조회
gh api graphql -f query='query($o:String!,$r:String!){repository(owner:$o,name:$r){id labels(first:100){nodes{id name}}}}' -F o=<owner> -F r=<repo>

# 이슈 생성
gh api graphql -f query='mutation($repo:ID!,$title:String!,$body:String!,$labels:[ID!]){createIssue(input:{repositoryId:$repo,title:$title,body:$body,labelIds:$labels}){issue{id number url}}}' -F repo=<저장소 ID> -F title=<제목> -F body=@<본문 파일> -F 'labels[]=<라벨 ID>'
```

feature 넣기와 Project 추가는 `git.md`의 명령을 쓴다.
