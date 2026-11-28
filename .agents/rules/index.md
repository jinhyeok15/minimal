# rules 목록

이 저장소의 rules와, 스킬·에이전트마다 시작할 때 읽을 rules를 정한다. 스킬과 에이전트는 시작할 때 이 파일을 읽고 자기 행에 적힌 rules만 읽는다. 행이 없거나 적힌 파일이 없으면 본문의 절차만 따른다.

- 스킬과 에이전트 본문에는 프로젝트 rules의 이름을 적지 않는다. 프로젝트마다 rules의 내용과 개수가 다르기 때문이다. 프로젝트 rules는 이 파일의 표에만 더한다.
- `git.md`는 브랜치, 커밋, PR, 이슈, 코멘트를 다루는 모든 작업에서 읽는다(`AGENTS.md`). 아래 표에 다시 적지 않는다.
- 표의 파일 이름은 백틱(`)으로 감싼다. 실행 환경의 hook(`.claude/hooks/inject-rules.py`)이 이 표를 읽어 에이전트에 rules를 넣는다.

## rules

| 파일 | 구분 | 내용 |
|---|---|---|
| `git.md` | 공통 | 브랜치, 커밋, PR, feature, 작업 참조, 코멘트 작성자 표시 |
| `spec-folder.md` | 공통 | 스펙 폴더, 작업 단위, plan.md 결정 사항 |
| `docs.md` | 공통 | README와 docs 작성 |
| `priority.md` | 공통 | 판단 사항의 중요도(P1~P5), 라벨, 결정 기준 |
| `issue.md` | 공통 | 이슈 작성(결정·측정·승인 대기 이슈) |

프로젝트 rules(구현 순서, 코드 규칙, 검증 테스트 등)는 이 표에 `프로젝트` 구분으로 더한다. 작성 예는 `examples/project-rules/`에 있다.

## 스킬별 rules

| 스킬 | 읽을 rules |
|---|---|
| `prepare-spec` | `spec-folder.md` |
| `spec` | `spec-folder.md`, `issue.md`, `docs.md` |
| `orchestrate` | `spec-folder.md`, `priority.md`, `issue.md`, `docs.md` |
| `github-comments` | `spec-folder.md`, `issue.md`, `docs.md`. 작업 PR을 고칠 때는 implementer 행의 rules도 읽는다 |
| `write-docs` | `docs.md` |
| `github-setup` | `priority.md`, `issue.md` |
| `feature-open` | 없음 |
| `feature-close` | `priority.md` |

## 에이전트별 rules

| 에이전트 | 읽을 rules |
|---|---|
| `implementer` | `spec-folder.md` |
| `reviewer` | `priority.md` |
| `tester` | 없음 |
| `issuer` | `priority.md`, `issue.md`, `docs.md` |

프로젝트 rules를 더할 때 implementer에는 구현 순서와 코드·테스트 규칙을, reviewer에는 코드·테스트 규칙을, tester에는 검증 테스트 규칙을 더한다.
