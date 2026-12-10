[English](README.md) | **한국어**

# minimal

minimal은 처음부터 에이전트가 일하는 것을 전제로 설계한 프로젝트 템플릿이에요. 여러 에이전트가 역할을 나눠 구현하고, 테스트하고, 코드를 리뷰하는 멀티 에이전트 오케스트레이션 환경을 꼭 필요한 것만으로 구성했어요. 덜어 낼 수 있는 것은 모두 덜어 내서, 받자마자 바로 쓸 수 있어요.

노션이나 지라 같은 협업 도구를 따로 세우고 에이전트와 연결할 필요가 없어요. 프로젝트는 GitHub Project 하나로 관리하고, Herdr, Orca 같은 멀티 에이전트 코딩 툴이 바로 일할 수 있는 구조를 갖췄어요. 혼자 개발할 때도, 팀으로 일할 때도 같은 구조 그대로 써요.

## 특징

- **협업 도구가 따로 필요 없어요**: GitHub 하나로 작업 관리부터 에이전트 협업까지 끝나요.
- **결정할 것만 나에게 와요**: 구현부터 코드 리뷰까지 에이전트가 하고, 승인이 필요한 것만 이슈로 받아요.
- **1인 개발도, 팀도 같은 구조로**: 혼자 시작한 프로젝트를 그대로 팀 프로젝트로 키워요.
- **어떤 코딩 에이전트든 섞어 써요**: Claude Code, Codex, Gemini CLI를 함께 쓰고, 에이전트마다 모델을 골라요.
- **바로 시작해요**: 클론하거나 쓰던 프로젝트에 설치하면 끝나요. 추가 패키지는 없어요.

## 설치

이 구성은 [minimal](https://github.com/jinhyeok15/minimal) 저장소에서 받아요. 새 저장소라면 GitHub에서 **Use this template**으로 만들어도 돼요.

이미 있는 프로젝트에는 설치 스크립트로 넣어요. 스크립트는 내 프로젝트에 이미 있는 파일을 덮어쓰지 않고 `skip`으로 알려 줘요.

```bash
git clone https://github.com/jinhyeok15/minimal.git
python3 minimal/.agents/scripts/install.py <내 프로젝트 경로> --dry-run   # 바꿀 파일만 보여 줘요
python3 minimal/.agents/scripts/install.py <내 프로젝트 경로>
```

- 복사하는 것: `AGENTS.md`, `CLAUDE.md`, `.agents/`(정의, 어댑터, 동기화 스크립트, 문서, 템플릿), `.claude/settings.json`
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

| 실행 환경 | 호환 계층 |
|---|---|
| Claude Code | `CLAUDE.md`, `.claude/` |
| OpenAI Codex | `.codex/`, `.agents/skills/` |
| Gemini CLI | `.gemini/`, `.agents/skills/` |

에이전트마다 다른 실행 환경과 모델로 실행할 수 있어요([12장](.agents/docs/ko/12-extending.md#에이전트마다-실행-환경을-정하고-싶어요)). 실행 환경별 동작은 [10장](.agents/docs/ko/10-platforms.md)에 있어요.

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
