# Git 규칙

브랜치, 커밋, PR, 이슈, 코멘트에 공통으로 적용한다.

## 작업 전 확인

파일을 고치거나 커밋·push하기 전에 항상 현재 위치와 상태를 확인한다. 대화 앞부분에서 확인한 상태를 그대로 가정하지 않는다.

1. `git fetch`로 원격 상태를 가져온다.
2. `git branch --show-current`와 `git status -sb`로 현재 브랜치, 원격과의 차이, 커밋하지 않은 변경을 확인한다.
3. 이어서 쓰려는 브랜치가 있으면 `gh pr view <브랜치>`로 그 PR이 열려 있는지 확인한다. 머지되거나 닫혔으면 최신 dev에서 새 브랜치를 만든다.

## 기본 브랜치

| 브랜치 | 용도 | 머지하는 쪽 |
|---|---|---|
| `main` | 배포 기준 | 관리자 |
| `dev` | 통합 기준. 모든 작업 브랜치의 분기 원점과 PR 대상 | 작업 PR은 Orchestrator, 그 밖은 관리자 |

## 작업 브랜치

| 브랜치 | 용도 |
|---|---|
| `spec/<작업>` | 스펙 작성 |
| `<type>/<작업>` | 구현. `<type>`: `feat` `fix` `refactor` `perf` `chore` `docs` `test` |

- `<작업>`은 kebab-case이며 스펙 브랜치, 작업 브랜치, 스펙 폴더에서 항상 같다.
  - 예: `spec/user-login`, `feat/user-login`, `specs/2026-11-13_user-login/`
- 앞 작업에 이어서 해야 하는 스택 작업은 `<작업>` 앞에 두 자리 번호를 붙인다.
  - 예: `spec/01-user-login`, `spec/02-user-logout`
- 스택 작업은 앞 번호 브랜치에서 분기하고, PR도 앞 번호 브랜치를 대상으로 한다(GitHub의 stacked PR). 스펙 브랜치와 작업 브랜치 모두 같다.

  ```text
  분기: dev → 01 → 02 → 03
  PR:   dev ← 01, 01 ← 02, 02 ← 03
  ```

- 리뷰에서 나온 수정이 스택 중간 PR의 파일을 바꿔 뒤 번호 브랜치와 충돌할 수 있으면, 그 PR을 직접 고치지 않고 다음 번호의 후속 스펙으로 만든다. 스펙 브랜치는 다른 스펙과 같이 dev에서 분기해 dev로 PR을 열고, 작업 브랜치만 스택 마지막 작업 브랜치에서 분기해 그 위에 쌓는다.

  ```text
  예: 01 리뷰의 수정이 02~14와 겹침
  스펙: dev → spec/15-<작업>, PR: dev ← spec/15
  작업: feat/14 → <type>/15-<작업>, PR: feat/14 ← 15
  ```

## 문서·규칙 변경

아래 파일은 작업 브랜치에 섞지 않는다. dev에서 분기한 `docs/<작업>` 브랜치에서 `write-docs` 스킬로 관리자와 논의한 뒤 반영하고, dev로 PR을 연다.

- README, `docs/`
- 에이전트 정의: `AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/`, `.codex/`, `.gemini/`, `adapters/`, `scripts/`

## 커밋

- `git add`는 항상 경로를 지정한다. `git add .`, `git add -A`는 쓰지 않는다.
- 메시지 형식: `<type>(<scope>): <요약>`. `<type>`은 작업 브랜치의 `<type>` 목록 중 하나다.

## PR

- 제목은 커밋 메시지와 같은 형식이다. `<요약>`에는 브랜치의 `<작업>` 이름을 쓰지 않고, 작업 내용을 한 줄로 요약해 쓴다.
  - 예: `feat(auth): 이메일 로그인 구현`, `docs(spec): 이메일 로그인 스펙`
- 에이전트는 PR을 승인하지 않는다.
- 에이전트가 머지할 수 있는 PR은 dev를 대상으로 한 작업 PR뿐이고, Orchestrator만 머지한다. feature의 모든 작업이 끝나고 이슈를 쓴 뒤, 앞 번호부터 merge commit으로 머지한다.
- main으로의 머지와 그 밖의 PR(스펙 PR, 문서·규칙 PR) 머지는 관리자만 한다. PR 대상이 dev가 아니면 에이전트는 머지하지 않는다.
- PR 본문에는 이슈를 자동으로 닫는 키워드(`Closes` 등)를 쓰지 않는다.

## feature와 Project

- feature는 함께 다루는 작업 묶음이다. 저장소의 Milestone 하나가 feature 하나다.
- feature는 관리자가 `feature-open` 스킬로 만든다. feature마다 제목과 id(Milestone 번호)가 있고, 목표는 Milestone 설명에 둔다. 다른 스킬과 에이전트는 feature를 만들지 않는다.
- 스펙 PR, 작업 PR, 이슈에 모두 그 작업의 feature(Milestone)를 넣는다.
- feature에서 나온 이슈와 그 이슈의 후속 스펙·작업 PR도 같은 feature에 넣는다. 다른 feature로 옮기지 않는다.
- feature를 받는 스킬은 id나 제목을 받는다. id로 먼저 찾고, 없으면 제목으로 찾는다. 맞는 feature가 없거나 제목이 둘 이상 맞으면 멈추고 관리자에게 알린다.
- 스펙 PR, 작업 PR, 이슈는 저장소에 연결된 Project 하나에도 추가한다. Project 번호는 저장소에 연결된 Project에서 조회한다.

```bash
# feature 목록(id, 제목, 상태, 설명)
gh api 'repos/<owner>/<repo>/milestones?state=all' --paginate --jq '.[] | {number, title, state, description}'

# 이슈·PR에 feature 넣기(PR도 이슈 API로 넣는다)
gh api --method PATCH repos/<owner>/<repo>/issues/<이슈 또는 PR 번호> -F milestone=<feature id>

# 이슈·PR의 feature 조회
gh api repos/<owner>/<repo>/issues/<이슈 또는 PR 번호> --jq '.milestone | {number, title}'

# feature에 속한 이슈·PR 조회
gh api 'repos/<owner>/<repo>/issues?milestone=<feature id>&state=all' --paginate --jq '.[] | {number, title, state, pr: (.pull_request != null)}'

# Project 번호와 항목 추가
gh api graphql -f query='query($o:String!,$r:String!){repository(owner:$o,name:$r){projectsV2(first:1){nodes{number}}}}' -F o=<owner> -F r=<repo> --jq '.data.repository.projectsV2.nodes[0].number'
gh project item-add <Project 번호> --owner <owner> --url <이슈 또는 PR URL>
```

- Project의 Iteration(스프린트 기간)은 관리자가 정한다. 에이전트는 값을 넣지 않는다.
- feature는 `feature-close` 스킬로만 마무리한다.

## 리뷰 스레드

reviewer의 판단 사항은 줄 코멘트 스레드로 남는다(`priority.md`).

- P1·P2 스레드: 이슈를 만든 뒤 그 스레드에 이슈 번호를 답글로 달고 resolve한다.
- P3~P5 스레드: resolve하지 않는다. `feature-close`에서 관리자가 확인한 뒤 resolve한다.
- 관리자가 남긴 스레드는 수정 없이 resolve하지 않는다.

## 작업 참조

PR, 이슈, 코멘트, 커밋 메시지에서 다른 작업을 가리킬 때는 작업 번호(37번, (37))나 작업 이름을 쓰지 않는다. 번호만으로는 어떤 작업인지 바로 찾을 수 없기 때문이다. GitHub가 링크를 걸 수 있도록 아래 표기로 쓴다.

| 대상 | PR·이슈·코멘트·커밋 메시지 | 저장소 파일(plan.md, 문서 등) |
|---|---|---|
| PR, 이슈 | #<번호> | 전체 URL |
| 특정 변경 | 커밋 SHA 앞 7자리 | 커밋 전체 URL |
| 리뷰 코멘트 | 코멘트 URL | 코멘트 URL |

- 백틱(인라인 코드)이나 코드 블록 안에 쓰면 링크가 걸리지 않으므로 감싸지 않는다.
- 저장소 파일에서는 #<번호>가 링크로 바뀌지 않으므로 전체 URL을 쓴다.
- #<번호> 바로 뒤에 조사나 글자를 붙이면 링크가 걸리지 않는다. 괄호로 감싸거나(예: 인수 조건(#89)) 뒤에 공백이나 문장 부호를 둔다.
- 아직 PR이 없는 작업(스펙만 있는 작업)은 스펙 PR 번호로 쓴다.
- 작업 번호는 브랜치 이름과 스펙 폴더 이름에만 쓴다.

## 코멘트 작성자 표시

에이전트와 관리자가 같은 GitHub 계정을 쓸 수 있으므로, 에이전트가 남기는 PR 코멘트, 리뷰, 이슈 본문과 이슈 코멘트는 첫 줄에 작성자 표시만 단독으로 쓰고 내용은 다음 줄부터 쓴다. 같은 줄에 붙이면 제목(`##`)이 깨진다.

- 에이전트: `(<에이전트 이름>)` (예: `(reviewer)`, `(tester)`)
- 스킬: `/<스킬 이름>` (예: `/github-comments`)
- `<이름>`은 영문 소문자, 숫자, `-`로만 이루어진다.
- 첫 줄 전체가 이 형식이 아닌 코멘트는 관리자 코멘트다.

GitHub는 `@이름`을 쓰면 알림을 보내므로, 실제 계정에 알릴 때가 아니면 `@`를 쓰지 않는다.
