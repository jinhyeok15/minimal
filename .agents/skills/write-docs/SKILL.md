---
name: write-docs
description: README, docs와 에이전트 정의(AGENTS.md, .agents의 rules·스킬·에이전트·workflows, 실행 환경별 설정, adapters, scripts)를 고치는 작업을 맡는다. 관리자와 수정 범위와 내용을 논의해 확정한 뒤 dev에서 분기한 docs/<작업> 브랜치에서 반영하고 PR을 연다. 관리자가 문서 수정, 규칙·워크플로우 변경, 스킬·에이전트 수정을 요청했을 때 사용한다.
---

# 문서·규칙 변경

README, `docs/`와 에이전트 정의(`git.md`의 문서·규칙 변경 대상)를 바꾼다. 이 파일들은 작업 브랜치에 섞지 않고 이 스킬로만 바꾼다.

시작할 때 `.agents/rules/index.md`를 읽고, "스킬별 rules"의 `write-docs` 행에 적힌 rules를 읽는다. 행이 없거나 적힌 파일이 없으면 이 문서의 절차만 따른다.

## 1. 논의와 확정

- 요청에 맞는 현재 파일을 읽고, 바꿀 파일과 내용을 제시한다.
- 선택지가 갈리면 선택지와 장단점만 제시하고 결론을 내지 않는다. 관리자가 정한다.
- 관리자가 확정하기 전에는 파일을 고치거나 브랜치를 만들지 않는다.

## 2. 브랜치

작업 중인 브랜치에 변경이 남아 있으면 브랜치를 바꾸기 전에 관리자에게 알린다.

```bash
git switch dev && git pull --ff-only
git switch -c docs/<작업>
```

`<작업>`은 변경 내용을 나타내는 kebab-case 이름이다. 이미 만든 `docs/<작업>` 브랜치에서 이어서 할 때도 rules의 작업 전 확인을 먼저 하고, 그 PR이 열려 있을 때만 이어서 한다.

## 3. 반영

- 확정한 내용만 고친다.
- README와 docs를 쓸 때는 rules의 문서 작성 규칙을 따른다. 사용자 문서는 지원하는 모든 언어에 같이 반영한다(rules의 언어).
- 에이전트 정의는 원본만 고친다. 원본은 `.agents/`, `AGENTS.md`, 실행 환경별 직접 작성 파일(`CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/`), `adapters/*/mapping.json`이다. 생성 파일(`AGENTS.md`의 공통 정의 절에 적힌 경로)은 직접 고치지 않는다.
- 원본을 바꾸면 그 내용을 요약하거나 가리키는 곳을 함께 고친다.
  - `.agents/rules/index.md`의 목록과 스킬별·에이전트별 rules 표
  - docs에서 그 내용을 설명하는 장(규칙, 스킬과 에이전트, 실행 환경 장 등)
  - 다른 스킬·에이전트·workflow가 그 이름이나 절을 참조하는 곳
- 원본을 바꾼 뒤 생성 파일을 다시 만든다.

  ```bash
  python3 scripts/sync.py
  ```

## 4. 점검

```bash
python3 scripts/validate.py
```

- 공통 정의의 형식, 상대 링크, 언어별 문서 짝과 언어 전환 링크, rules 표의 파일 이름, 에이전트에 넣는 rules의 글자 수, 생성 파일이 원본과 같은지를 확인한다.
- 지우거나 이름을 바꾼 파일·절·스킬을 참조하는 곳이 남아 있지 않은지 `grep`으로 확인한다.

## 5. 커밋과 PR

rules대로 커밋하고, dev로 PR을 연다. 원본과 다시 만든 생성 파일을 같은 커밋에 넣는다.

```bash
git push -u origin docs/<작업>
gh pr create --base dev --title "docs: <요약>" --body-file <본문 파일>
```

PR 본문에는 바꾼 내용, 논의에서 확정한 사항, 점검 결과를 쓴다.

## 6. 보고

PR URL과 바꾼 파일 목록을 짧게 보고한다.
