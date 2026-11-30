[English](README.md) | **한국어**

# minimal

실행 환경에 묶이지 않는 AI 에이전트 보일러플레이트예요. 에이전트의 규칙, 스킬, 역할을 `AGENTS.md`와 `.agents/`에 한 번만 쓰면, Claude Code, OpenAI Codex, Gemini CLI가 같은 정의로 일해요.

이 보일러플레이트를 쓰는 저장소는 브랜치를 만드는 일부터 구현, 테스트, 리뷰까지 AI와 함께 진행해요. 작업 순서는 스킬로 정해져 있어서, 스킬을 차례로 실행하면 작업이 이어져요. 사람은 무엇을 할지 정하고, AI가 올린 결정 사항만 확인해요.

## 특징

- **규칙은 한 곳에서만 관리해요**: AI 코딩 에이전트마다 지침을 따로 두면 한쪽만 고치고 나머지는 잊기 쉬워요. 그러면 같은 프로젝트인데도 어떤 에이전트를 쓰느냐에 따라 일하는 방식이 달라져요. 규칙과 작업 순서는 한 곳에만 쓰고, 에이전트별 설정은 여기서 자동으로 만들어요.
- **공개 표준을 따라요**: 한 에이전트의 형식에 맞춰 써 두면 에이전트를 바꿀 때 처음부터 다시 써야 해요. 여러 에이전트가 함께 쓰는 공개 표준을 따르니까 다른 에이전트로 옮기거나 새 에이전트를 더하기 쉬워요.
- **에이전트마다 가진 기능도 살려요**: 모든 에이전트에 있는 기능만 쓰면 각 에이전트의 장점을 놓쳐요. 공통 규칙은 그대로 두고, 에이전트마다 따로 있는 기능은 그 에이전트의 설정에만 더해요.
- **내가 만든 설정은 건드리지 않아요**: 쓰던 프로젝트에 넣을 때도, 설정을 다시 만들 때도 내가 만들거나 고친 파일은 그대로 둬요. 겹치는 파일이 있으면 덮어쓰지 않고 알려 주니까 직접 확인하고 정하면 돼요. 이미 운영 중인 프로젝트에도 부담 없이 넣을 수 있어요.
- **따로 설치할 게 없어요**: Python만 있으면 바로 쓸 수 있어요. 프로젝트에 패키지를 하나도 더하지 않으니 기존 의존성과 부딪히지 않아요. 외부 패키지가 업데이트돼서 갑자기 동작이 깨질 일도 없어요.

## 설치

이 구성은 [minimal](https://github.com/jinhyeok15/minimal) 저장소에서 받아요. 새 저장소라면 GitHub에서 **Use this template**으로 만들어도 돼요.

이미 있는 프로젝트에는 설치 스크립트로 넣어요. 스크립트는 내 프로젝트에 이미 있는 파일을 덮어쓰지 않고 `skip`으로 알려 줘요.

```bash
git clone https://github.com/jinhyeok15/minimal.git
python3 minimal/.agents/scripts/install.py <내 프로젝트 경로> --dry-run   # 바꿀 파일만 보여 줘요
python3 minimal/.agents/scripts/install.py <내 프로젝트 경로>
```

- 복사하는 것: `AGENTS.md`, `CLAUDE.md`, `.agents/`(정의, 어댑터, 동기화 스크립트, 문서, 템플릿), `.claude/settings.json`, `.claude/hooks/`
- 복사하지 않는 것: README, LICENSE, `.github/`, `.agents/scripts/install.py`, `.agents/scripts/validate.py`, `.agents/scripts/check_docs.py`
- `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`이 이미 있으면, 스크립트가 알려 주는 내용을 직접 합쳐요.
- 복사가 끝나면 스크립트가 내 프로젝트에서 `.agents/scripts/sync.py`를 실행해 실행 환경별 파일을 만들어요.

업데이트는 자동으로 되지 않아요. 스크립트를 다시 실행하면 아직 없는 파일만 복사해요. 바뀐 파일은 minimal 저장소와 직접 비교하세요.

### 이식이 끝난 뒤

- 이 절을 지우고, README와 LICENSE를 내 프로젝트 것으로 바꿔요.
- 쓰는 언어에 맞게 `.agents/rules/docs.md`의 언어 표를 고쳐요.
- `.agents/examples/`의 템플릿을 옮긴 뒤 지우려면, 그 폴더를 가리키는 곳(`.agents/rules/index.md`, docs 08·12장)도 고쳐요.
- Template으로 만들었다면 `.github/`, `.agents/scripts/install.py`, `.agents/scripts/validate.py`, `.agents/scripts/check_docs.py`는 minimal 저장소의 CI, 설치 도구, 점검 스크립트예요. 필요 없으면 지워요.

## 공통 정의를 고친 뒤

공통 정의를 고친 뒤에는 동기화 스크립트로 실행 환경별 파일을 다시 만들어요.

```bash
python3 .agents/scripts/sync.py
```

## 지원하는 실행 환경

| 실행 환경 | 호환 계층 | 확인 |
|---|---|---|
| Claude Code | `CLAUDE.md`, `.claude/` | 실행 확인(Claude Code 2.1.140) |
| OpenAI Codex | `.codex/`, `.agents/skills/` | 공식 문서로만 확인, 실행하지 않음 |
| Gemini CLI | `.gemini/`, `.agents/skills/` | 공식 문서로만 확인, 실행하지 않음 |

Cursor, GitHub Copilot, OpenCode는 앞으로 더할 예정이에요. 자세한 확인 결과는 [10장](.agents/docs/ko/10-platforms.md)에 있어요.

처음이라면 01장부터 순서대로 읽어 보세요.

## 1부. 구조 알아보기

1. [시작 전에 준비할 것이 궁금해요](.agents/docs/ko/01-setup.md)
2. [에이전트 문서 관리 방식이 궁금해요](.agents/docs/ko/02-architecture.md)

## 2부. 작업 방식 익히기

3. [AI와 일을 나누는 방법이 궁금해요](.agents/docs/ko/03-how-we-work.md)
4. [브랜치 전략이 궁금해요](.agents/docs/ko/04-branches.md)
5. [새 기능은 어떻게 만드나요?](.agents/docs/ko/05-new-feature.md)
6. [AI가 올린 이슈는 어떻게 확인하나요?](.agents/docs/ko/06-review-issues.md)
7. [작업이 멈췄을 때 해결 방법이 궁금해요](.agents/docs/ko/07-troubleshooting.md)
8. [스킬과 에이전트를 언제 쓰는지 궁금해요](.agents/docs/ko/08-skills-and-agents.md)
9. [공통 규칙이 궁금해요](.agents/docs/ko/09-rules.md)

## 3부. 실행 환경과 확장

10. [실행 환경별 동작이 궁금해요](.agents/docs/ko/10-platforms.md)
11. [설정을 동기화하는 방법이 궁금해요](.agents/docs/ko/11-sync.md)
12. [규칙이나 실행 환경을 더하고 싶어요](.agents/docs/ko/12-extending.md)

## 부록

- [용어의 뜻이 궁금해요](.agents/docs/ko/glossary.md)

## 라이선스

[MIT](LICENSE)
