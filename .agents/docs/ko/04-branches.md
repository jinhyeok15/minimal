[English](../en/04-branches.md) | **한국어**

# 04. 브랜치 전략이 궁금해요

작업 하나는 브랜치 두 개로 진행해요. 스펙을 쓰는 `spec/<작업>` 브랜치와 구현하는 `<type>/<작업>` 브랜치예요. 브랜치를 만들고 작업 PR을 여는 일은 AI가 하고, 머지는 내가 해요. 그래도 AI가 올린 이슈와 PR을 읽으려면 이 규칙을 알아 두면 좋아요. 원문은 브랜치와 커밋이 [.agents/rules/git.md](../../rules/git.md), PR이 [.agents/rules/github.md](../../rules/github.md)에 있어요.

## 기본 브랜치

| 브랜치 | 용도 | 머지하는 쪽 |
|---|---|---|
| `main` | 배포 기준 | 나 |
| `dev` | 통합 기준. 모든 작업 브랜치가 여기서 시작해요 | 나 |

## 브랜치 이름

| 브랜치 | 용도 | 예 |
|---|---|---|
| `spec/<작업>` | 스펙 작성 | `spec/user-login` |
| `<type>/<작업>` | 구현 | `feat/user-login` |

- `<type>`은 `feat` `fix` `refactor` `perf` `chore` `docs` `test` 중 하나예요.
- `<작업>`은 스펙 브랜치, 작업 브랜치, 스펙 폴더(`specs/<날짜>_<작업>/`)에서 항상 같아요.
- 모든 브랜치는 `dev`에서 시작하고 `dev`로 머지해요. 앞 작업에 이어지는 작업(스택 작업)만 예외예요.

## 문서와 규칙을 바꿀 때

README, `.agents/docs/`와 에이전트 정의(`AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/`, `.codex/`, `.gemini/`, `.agents/adapters/`, `.agents/scripts/`)는 작업 브랜치에서 고치지 않아요. 작업 PR에 섞이면 무엇이 바뀌었는지 찾기 어렵기 때문이에요.

- "README 고쳐 줘", "이 규칙 바꾸고 싶어"처럼 요청하면 `write-docs` 스킬이 실행돼요.
- AI가 바꿀 내용을 제안하고, 확정되면 `dev`에서 `docs/<작업>` 브랜치를 만들어 반영한 뒤 PR을 열어요.
- 구현을 맡는 implementer는 이 파일들을 고치지 않아요.
- 커밋 종류는 바뀐 내용에 맞춰요. 문서와 에이전트 정의는 `docs`, `.agents/adapters/`와 `.agents/scripts/`의 코드는 `fix`, `feat`, `refactor`, `chore` 중 하나예요.

## 스택 작업과 번호

앞 작업의 결과에 의존하는 작업은 브랜치 이름 앞에 두 자리 번호를 붙여요. 번호가 붙은 브랜치는 앞 번호 브랜치에서 시작하고, PR도 앞 번호 브랜치로 열어요. GitHub에서는 이것을 stacked PR이라고 불러요.

```text
분기: dev → 01 → 02 → 03
PR:   dev ← 01, 01 ← 02, 02 ← 03
```

- 예: `spec/01-user-login`, `spec/02-user-logout`
- 작업 PR은 앞 번호부터 차례로 머지해요. 01을 머지한 뒤 02의 PR 대상을 `dev`로 바꾸고 02를 머지해요. 머지할 순서와 대상 브랜치는 `orchestrate`의 보고에 나와요.

## 리뷰 수정이 뒤 번호와 겹칠 때

스택 중간 PR을 고치면 뒤 번호 브랜치와 충돌할 수 있어요. 그래서 이런 수정은 그 PR을 고치지 않고, 다음 번호의 새 작업(후속 스펙)으로 만들어요.

```text
예: 01 리뷰의 수정이 02~14와 겹침
스펙: dev → spec/15-<작업>, PR: dev ← spec/15
작업: feat/14 → <type>/15-<작업>, PR: feat/14 ← 15
```

- 후속 스펙 PR은 다른 스펙처럼 `dev`로 열어요.
- 구현만 스택 마지막 브랜치 위에 쌓아요.
- `github-comments`가 겹치는지 판단하고 후속 스펙을 만들어요([06장](06-review-issues.md)).

## 커밋과 PR 제목

- 형식: `<type>(<scope>): <요약>`. 예: `feat(auth): 이메일 로그인 구현`
- 요약에는 브랜치의 `<작업>` 이름 대신 실제 작업 내용을 써요.

## 다른 작업을 가리킬 때

PR, 코멘트, 커밋 메시지에서는 "37번 작업"처럼 번호로 쓰지 않아요. GitHub가 링크를 걸 수 있게 `#89` 같은 PR 번호나 커밋 SHA를 써요. 저장소 파일 안에서는 전체 URL을 써요. 자세한 표기는 [github.md의 작업 참조](../../rules/github.md#referring-to-work)를 보세요.

---

이전: [03. AI와 일을 나누는 방법이 궁금해요](03-how-we-work.md) · 다음: [05. 새 기능은 어떻게 만드나요?](05-new-feature.md)
