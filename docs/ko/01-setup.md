[English](../en/01-setup.md) | **한국어**

# 01. 시작 전에 준비할 것이 궁금해요

이 장을 따라 하면 이 보일러플레이트로 새 저장소를 만들거나, 이미 있는 프로젝트에 설치하고, AI와 함께 작업할 준비가 끝나요.

## 설치할 도구

| 도구 | 쓰는 곳 | 확인 명령 |
|---|---|---|
| Git | 모든 작업 | `git --version` |
| [GitHub CLI](https://cli.github.com/) (`gh`) | 브랜치·PR·이슈 작업 | `gh --version` |
| Python 3.9 이상 | 동기화·검증·설치 스크립트, Claude Code hook. 표준 라이브러리만 써요 | `python3 --version` |
| AI 실행 환경 하나 이상 | 스킬과 에이전트 실행 | 아래 표 |

| 실행 환경 | 확인 명령 | 설명 |
|---|---|---|
| [Claude Code](https://code.claude.com/docs) | `claude --version` | [10장](10-platforms.md#claude-code) |
| [OpenAI Codex](https://developers.openai.com/codex) | `codex --version` | [10장](10-platforms.md#openai-codex) |
| [Gemini CLI](https://geminicli.com/docs/) | `gemini --version` | [10장](10-platforms.md#gemini-cli) |

## 새 저장소로 시작하기

이 저장소는 GitHub Template Repository로 쓸 수 있어요. GitHub의 저장소 화면에서 **Use this template**을 누르면 같은 구조의 새 저장소가 만들어져요. 템플릿에는 생성 파일까지 들어 있어서, 만든 직후부터 Claude Code, Codex, Gemini CLI가 공통 정의를 읽어요.

새 저장소를 만든 뒤에는 이 보일러플레이트를 설명하는 파일을 내 프로젝트에 맞게 바꾸세요.

- `README.md`, `README.ko.md`, `docs/`: 내 프로젝트의 문서로 바꿔요.
- `LICENSE`: 내 프로젝트의 라이선스로 바꿔요.
- `examples/`: 필요한 템플릿을 옮긴 뒤 지워도 돼요([12장](12-extending.md)).

## 이미 있는 프로젝트에 설치하기

설치 스크립트는 에이전트 정의와 호환 계층만 복사해요. 내 프로젝트에 같은 이름의 파일이 있으면 덮어쓰지 않고 `skip`으로 알려 줘요. 그 파일은 직접 합치세요.

```bash
git clone https://github.com/jinhyeok15/minimal.git
python3 minimal/scripts/install.py <내 프로젝트 경로> --dry-run
python3 minimal/scripts/install.py <내 프로젝트 경로>
```

- `--dry-run`을 붙이면 복사할 파일과 건너뛸 파일만 보여 주고 아무것도 바꾸지 않아요.
- 복사하는 것: `AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/settings.json`, `.claude/hooks/`, `adapters/`, `scripts/`
- 복사하지 않는 것: README, `docs/`, `examples/`, `LICENSE`, CI, `scripts/install.py`, `scripts/check_docs.py`, 문서 규칙 `.agents/rules/docs.md`. 이 보일러플레이트에만 쓰는 파일이라서, 내 README와 docs는 내 규칙을 그대로 따라요.
- 내 프로젝트에 `.gemini/settings.json`이 있으면, 동기화가 `context.fileName`에 `AGENTS.md`를 더하고 나머지 설정은 그대로 둬요. 파일에 주석이 있거나 읽을 수 없으면 건드리지 않고, 무엇을 더할지 알려 줘요([10장](10-platforms.md#gemini-cli)).
- 복사한 뒤 내 프로젝트에서 `scripts/sync.py`를 실행해 생성 파일을 만들어요([11장](11-sync.md)).

`AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`이 이미 있으면 건너뛰고, 무엇을 합칠지 출력해요. 기존 `CLAUDE.md`에 아래 두 줄을 더하고, 기존 `AGENTS.md`에 이 보일러플레이트 `AGENTS.md`의 내용을 합치세요. `.claude/settings.json`에는 `hooks.SubagentStart`와 `permissions` 항목을 합치세요.

```text
@AGENTS.md
@.agents/rules/git.md
```

업데이트는 자동으로 되지 않아요. `install.py`를 다시 실행하면 내 프로젝트에 아직 없는 파일만 복사하고, 이미 있는 파일은 바꾸지 않아요. 바뀐 파일은 `diff -r` 등으로 새 보일러플레이트와 직접 비교하세요.

## 저장소 신뢰하기

Claude Code는 저장소 폴더를 처음 열 때 폴더를 신뢰할지 물어요. 신뢰해야 이 저장소의 hook과 권한 설정이 동작해요. 다른 실행 환경도 처음 연 폴더의 설정을 쓰기 전에 신뢰를 확인할 수 있어요. 화면의 안내를 따르세요.

## GitHub 설정 맞추기

AI가 이슈를 만들고 PR을 머지하려면 GitHub 설정이 몇 가지 필요해요. 처음 한 번만 맞추면 돼요. GitHub 업무 방식을 쓰지 않으면 이 절은 건너뛰세요([12장](12-extending.md#github-없이-쓰고-싶어요)).

먼저 GitHub CLI에 Project 권한을 더해요. 브라우저 인증이 필요해서 직접 실행해야 해요.

```bash
gh auth refresh -s project
```

나머지 설정은 `github-setup` 스킬을 실행하면 AI가 확인하고, 빠진 것만 승인을 받아 맞춰요.

| 설정 | 필요한 이유 |
|---|---|
| Project | feature, 이슈, PR을 한곳에서 봐요 |
| Iteration 필드 | 스프린트 기간을 정해요. 기간은 내가 GitHub에서 직접 넣어요 |
| 라벨 | `blocker`, `critical`, `agent-decision`, `pending-approval` |

`dev` 브랜치가 없으면 `main`에서 만들어 두세요. 작업 브랜치는 모두 `dev`에서 시작해요([04장](04-branches.md)).

```bash
git switch -c dev && git push -u origin dev
```

## 설치를 확인하기

검증 스크립트가 공통 정의, 정의가 가리키는 규칙, 생성 파일을 한 번에 확인해요. 내 README와 docs는 확인하지 않아요. `ok`가 나오면 준비가 끝난 거예요.

```bash
python3 scripts/validate.py
```

---

다음: [02. 저장소 구조가 궁금해요](02-architecture.md)
