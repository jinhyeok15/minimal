[English](../en/glossary.md) | **한국어**

# 부록. 용어의 뜻이 궁금해요

문서에 나오는 용어를 모았어요.

## 작업 방식

| 용어 | 뜻 |
|---|---|
| 결정 기준 | AI가 P3~P5를 정할 때 지키는 순서. 스펙, 정확성, 호환, 운영 안정성, 성능, 변경 범위, 유지보수성 순이에요 |
| 관리자 | 작업을 정하고, AI가 이슈로 올린 결정 사항을 확인하는 사람. 스킬과 에이전트 문서는 나를 이렇게 불러요 |
| 규칙(rules) | `.agents/rules/`에 있는 작업 규칙. AI가 작업할 때 따르고, 나는 검토 기준으로 써요 |
| 관리자 계정 | 저장소 권한이 `admin`인 GitHub 계정 |
| 에이전트 계정 | AI가 쓰는 GitHub 계정(`gh api user`). 내 계정과 같을 수 있어요 |
| 스킬 | 내가 실행하는 작업 순서. 이름이나 말로 실행해요 |
| 스택 작업 | 앞 작업의 결과에 의존하는 작업. 브랜치 이름 앞에 번호를 붙여요 |
| 스펙 | 작업 하나의 목표, 범위, 인수 조건, 결정 사항을 적은 문서(`plan.md`) |
| 승인 대기 | 정할 것은 없지만 내 승인이 있어야 AI가 실행하는 작업. 로컬 DB 재초기화나 외부 게시가 그 예예요 |
| 에이전트(서브에이전트) | 스킬이 일을 맡기는 AI 작업자. implementer, tester, reviewer, issuer가 있어요 |
| 유즈케이스 테스트 | 기능마다 유즈케이스를 최종 검증하는 테스트. tester가 PR마다 실행하고, CI에 넣는 테스트는 이것뿐이에요. 무엇을 실행할지는 프로젝트 규칙에 정해요 |
| 인수 조건 | 작업이 끝났다고 판단하는 조건. `plan.md`에 적어요 |
| 작업 흐름(workflow) | 여러 스킬과 에이전트가 이어지는 순서. `.agents/workflows/`에 있어요 |
| 중요도(P1~P5) | 리뷰 판단 사항이 얼마나 심각한지 나타내는 수준. P1·P2는 내가 처리하고, P3~P5는 AI가 정해요 |
| 결정(Decision), 확인(Check) | 내가 이슈로 처리하는 리뷰 판단 사항의 종류. 결정은 내가 골라야 하는 것, 확인은 배포에 필요하고 나만 할 수 있는 설정이나 확인이에요 |
| 구현 방법(Approach) | 작업의 소프트웨어 설계를 적은 `plan.md`의 절. 스펙 PR을 머지하면 승인한 것이에요 |
| 후속 스펙 | 리뷰 수정이 스택의 뒤 번호 브랜치와 겹칠 때, 수정을 새 작업으로 만든 스펙 |
| `agent-decision`, `blocker`, `critical`, `needs-decision`, `needs-check`, `pending-approval` | 라벨. 각각 AI가 정한 사항이 있는 PR, P1 이슈, P2 이슈, 결정 이슈, 확인 이슈, 승인 대기 이슈에 붙어요 |
| allow, deny | 실행 환경의 권한 규칙. allow는 확인 없이 실행하고, deny는 실행하지 못하게 막아요 |
| feature | 함께 다루는 작업 묶음. 저장소의 Milestone 하나로, 내가 `feature-open`으로 만들어요. 제목과 id(Milestone 번호)가 있어요 |
| Milestone | GitHub에서 이슈와 PR을 묶는 단위. 제목, 설명, 진행률이 있고 열고 닫을 수 있어요. 이 저장소는 feature로 써요 |
| Orchestrator | `implement` 스킬을 실행한 메인 세션. 에이전트를 차례로 실행하고 머지할 작업 PR을 보고해요 |
| issuer | reviewer가 P1, P2, 결정, 확인으로 표시한 판단 사항을 묶어 이슈로 올리는 에이전트 |
| Iteration | GitHub Project의 스프린트 기간 필드. 내가 직접 정해요 |
| stacked PR | 앞 번호 브랜치를 대상으로 연 PR. 앞 PR부터 차례로 머지해요 |

## 구조

| 용어 | 뜻 |
|---|---|
| 공통 정의(원본) | `AGENTS.md`와 `.agents/`. 실행 환경과 관계없이 하나만 둬요 |
| 단일 원본 | 같은 내용을 한 곳에만 쓰고, 다른 곳은 그것을 불러오거나 그것에서 만드는 방식 |
| 동기화 | `.agents/scripts/sync.py`로 원본에서 생성 파일을 다시 만드는 일 |
| 생성 파일 | 동기화 스크립트가 만든 파일. 맨 위에 원본 경로가 적혀 있고, 직접 고치지 않아요 |
| 실행 환경(플랫폼) | 에이전트를 실행하는 도구. Claude Code, Codex, Gemini CLI 등 |
| 어댑터 | 공통 정의를 실행 환경의 형식으로 바꾸는 코드. `.agents/adapters/<실행 환경>/`에 있어요 |
| 호환 계층 | 실행 환경이 읽는 폴더(`.claude/`, `.codex/`, `.gemini/`) |
| `AGENTS.md` | 여러 AI 도구가 읽는 공통 지침 파일 이름. [agents.md](https://agents.md/) 참고 |
| Agent Skills | 스킬 폴더와 `SKILL.md` 형식을 정한 공개 규격. [agentskills.io](https://agentskills.io/specification) 참고 |
| frontmatter | Markdown 파일 맨 위 `---` 사이에 적는 YAML 형식의 속성 |
| manifest | 동기화 스크립트가 만든 파일과 해시를 적은 기록(`.<실행 환경>/.sync-manifest.json`) |
| settings.json | 에이전트마다 쓸 실행 환경과 실행 환경 전용 값을 적는 파일(`.agents/settings.json`) |
| effort | 모델이 답하기 전에 얼마나 생각할지 정하는 값. 높을수록 시간과 토큰을 더 써요 |
| `metadata.rules` | 스킬이나 에이전트가 읽을 규칙을 공백으로 나눈 파일 이름으로 적는 frontmatter 필드 |
| 병합 파일 | 내가 가진 파일이지만 동기화가 설정 하나만 맞추는 파일. 예: `.gemini/settings.json`의 `context.fileName` |

---

이전: [12. 규칙이나 실행 환경을 더하고 싶어요](12-extending.md) · 처음: [README](../../../README.ko.md)
