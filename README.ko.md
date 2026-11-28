[English](README.md) | **한국어**

# minimal

실행 환경에 묶이지 않는 AI 에이전트 보일러플레이트예요. 에이전트의 규칙, 스킬, 역할을 `AGENTS.md`와 `.agents/`에 한 번만 쓰면, Claude Code, OpenAI Codex, Gemini CLI가 같은 정의로 일해요.

이 보일러플레이트를 쓰는 저장소는 브랜치를 만드는 일부터 구현, 테스트, 리뷰까지 AI와 함께 진행해요. 작업 순서는 스킬로 정해져 있어서, 스킬을 차례로 실행하면 작업이 이어져요. 사람은 무엇을 할지 정하고, AI가 올린 결정 사항만 확인해요.

## 특징

- **단일 원본**: 공통 정의는 `.agents/`에만 있어요. 실행 환경별 파일은 `scripts/sync.py`가 만들어요.
- **공개 표준**: 지침은 [AGENTS.md](https://agents.md/), 스킬은 [Agent Skills](https://agentskills.io/specification) 규격을 따라요.
- **네이티브 기능 활용**: Claude Code의 hook과 도구 제한, Codex의 스킬 정책처럼 각 실행 환경의 기능은 `adapters/`에서 살려요.
- **내 설정 보호**: 동기화는 여러 번 실행해도 결과가 같고, 내가 만들거나 고친 파일은 덮어쓰지 않아요. 내 `.gemini/settings.json`에서는 안전할 때만 `context.fileName`에 `AGENTS.md`를 더해요.
- **GitHub 업무 체계는 별도 층**: 공통 정의, 동기화, 검증은 GitHub 없이도 동작해요. GitHub 업무 방식(PR, 이슈, Milestone, Project)은 지울 수 있는 스킬, 에이전트, 규칙 묶음이에요.
- **코멘트는 계정으로 확인**: GitHub 코멘트로 일하는 스킬은 코멘트의 문구가 아니라 GitHub 계정과 저장소 권한으로 작성자를 판단해요.
- **의존성 없음**: Python 3.9 표준 라이브러리만 써요.

## 빠르게 시작하기

```bash
# 새 저장소: GitHub에서 "Use this template"을 누르거나
git clone https://github.com/jinhyeok15/minimal.git

# 이미 있는 프로젝트에 설치
python3 minimal/scripts/install.py <내 프로젝트 경로>

# 공통 정의를 고친 뒤
python3 scripts/sync.py
python3 scripts/validate.py
```

## 지원하는 실행 환경

| 실행 환경 | 호환 계층 | 확인 |
|---|---|---|
| Claude Code | `CLAUDE.md`, `.claude/` | 실행 확인(Claude Code 2.1.140) |
| OpenAI Codex | `.codex/`, `.agents/skills/` | 공식 문서로만 확인, 실행하지 않음 |
| Gemini CLI | `.gemini/`, `.agents/skills/` | 공식 문서로만 확인, 실행하지 않음 |

Cursor, GitHub Copilot, OpenCode는 앞으로 더할 예정이에요. 자세한 확인 결과는 [10장](docs/ko/10-platforms.md)에 있어요.

처음이라면 01장부터 순서대로 읽어 보세요.

## 1부. 구조 알아보기

1. [시작 전에 준비할 것이 궁금해요](docs/ko/01-setup.md)
2. [저장소 구조가 궁금해요](docs/ko/02-architecture.md)

## 2부. 작업 방식 익히기

3. [AI와 일을 나누는 방법이 궁금해요](docs/ko/03-how-we-work.md)
4. [브랜치 전략이 궁금해요](docs/ko/04-branches.md)
5. [새 기능은 어떻게 만드나요?](docs/ko/05-new-feature.md)
6. [AI가 올린 이슈는 어떻게 확인하나요?](docs/ko/06-review-issues.md)
7. [작업이 멈췄을 때 해결 방법이 궁금해요](docs/ko/07-troubleshooting.md)
8. [스킬과 에이전트를 언제 쓰는지 궁금해요](docs/ko/08-skills-and-agents.md)
9. [공통 규칙이 궁금해요](docs/ko/09-rules.md)

## 3부. 실행 환경과 확장

10. [실행 환경별 동작이 궁금해요](docs/ko/10-platforms.md)
11. [설정을 동기화하는 방법이 궁금해요](docs/ko/11-sync.md)
12. [규칙이나 실행 환경을 더하고 싶어요](docs/ko/12-extending.md)

## 부록

- [용어의 뜻이 궁금해요](docs/ko/glossary.md)

## 라이선스

[MIT](LICENSE)
