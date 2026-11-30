---
paths:
  - "README*.md"
  - ".agents/docs/**"
---

# Documentation writing rules

Apply when writing or changing the root README (`README.md`, `README.<language>.md`) and `.agents/docs/`.

## Style guides

Follow these style guides in every document, whatever its language.

- [Toss's 8 writing principles](https://toss.tech/article/8-writing-principles-of-toss)
- [toss/technical-writing](https://github.com/toss/technical-writing)
- [Google developer documentation style guide](https://developers.google.com/style)

Some items hold only for the language a guide was written for, such as sentence endings, capitalization or punctuation. Skip an item that does not hold for the language you write in, and apply the rest. Rules below that come from a principle carry the principle's name.

## Languages

Keep one copy of the user documentation (README and `.agents/docs/`) per supported language. Do not split the agent definitions (`AGENTS.md` and `.agents/` except `.agents/docs/`) by language; keep only one source.

| Language | Code | README | docs |
|---|---|---|---|
| English | `en` | `README.md` | `.agents/docs/en/` |
| 한국어 | `ko` | `README.ko.md` | `.agents/docs/ko/` |

- The default public language is English. `README.md`, shown first on GitHub, is in English.
- Keep the same file names and directory structure in every language. If `.agents/docs/en/<file>` exists, `.agents/docs/ko/<file>` exists too.
- The first line of every document is the language switch line. List every supported language, make the current language bold, and link the others to the matching documents.
  - Example (`.agents/docs/ko/01-setup.md`): `[English](../en/01-setup.md) | **한국어**`
- When adding or changing a document, apply the same change to every supported language. Never open a PR that changes only one language.
- When translating, follow "Translation" below.
- Relative links in a language's documents point to documents of the same language. Point to documents of another language only from the language switch line.
- To add a new language, add a row to this table, create `README.<code>.md` and `.agents/docs/<code>/`, and add the language to the language switch line of every document.

"Reader", "Sentences" and "Titles" below apply the style guides to these documents, with examples in one language. In another language, apply each rule the way that language expresses it, and skip a rule that holds only for the language of its example. Address the reader in the form that language usually uses for "the reader" of "Reader", and keep each chapter title the same question that its counterparts ask.

## Reader

- The reader is a junior developer new to the project. Write so that someone without deep technical background can follow by reading in order.
  - Example: instead of "동기화 후 검증하세요.", write "공통 정의를 고친 뒤 동기화 스크립트를 실행해요."
- Call the reader "나" or "개발자". The glossary explains that "관리자", used in skill and agent documents, is the same person.
  - Example: instead of "관리자는 PR을 검토한다.", write "나는 AI가 올린 PR을 검토할 때 이 규칙을 기준으로 봐요."

## Sentences

- Write in the 해요체 style.
  - Example: instead of "설정을 동기화합니다.", write "설정을 동기화해요."
- Write in the active voice, with the reader as the subject.
  - Example: instead of "공통 정의는 동기화를 통해 반영됩니다.", write "공통 정의를 고친 뒤에는 동기화해야 반영돼요."
- Make the tool the subject only when describing what the tool does.
  - Example: "`sync.py`는 내용이 같은 파일을 다시 쓰지 않아요."
- Use verbs instead of nouns such as "진행" and "수행".
  - Example: instead of "동기화 수행 후 검증 진행", write "동기화한 뒤 검증하세요."
- Write conditions and numbers instead of vague expressions such as "경우에 따라" and "필요할 수도".
  - Example: instead of "경우에 따라 규격에 맞지 않을 수 있어요.", write "스킬 `description`이 1,024자를 넘으면 Agent Skills 규격에 맞지 않아요."
- Put one message in one sentence (Easy to speak).
  - Example: instead of "스크립트를 실행한 뒤 확인하면 되는데 충돌이 나오면 파일을 봐야 해요.", write "스크립트를 실행한 뒤 결과를 확인해요. 충돌이 나오면 그 파일을 보세요."
- Remove words whose removal does not change the meaning (Weed cutting).
  - Example: instead of "앞으로 반드시 꼭 경로를 지정해요.", write "경로를 지정해요."
- Explain a technical term the first time it appears, and add it to the glossary in the appendix (Universal words).
  - Example: instead of "stacked PR로 올려요.", write "앞 번호 브랜치로 PR을 열어요. GitHub에서는 이것을 stacked PR이라고 불러요."
- Put the explanation of a concept before commands or code. Write only commands and examples that actually run.
  - Example: do not start with a command block; put the command after "생성 파일은 직접 고치지 않아요. 원본을 고친 뒤 동기화하세요."
- Never invent numbers, names or file locations that look real. Write unchecked values as placeholders such as `<N>` and `<file>:<line>`.
  - Example: instead of "파일 12개를 만들었어요.", write "파일 `<N>`개를 만들었어요."
- Never write that a feature whose support you have not checked is supported. State it when something was checked only against official documentation.

## Titles

- Write chapter titles as the question the reader asks. Write them softly, as in "~나요?", "~궁금해요", "~싶어요", and do not use a challenging tone such as "~해야 하나요?".
  - Example: instead of "어떤 규칙을 지켜야 하나요?", write "공통 규칙이 궁금해요"
- Do not add "~볼까요?" to a title that already contains the action.
  - Example: instead of "새 플랫폼을 추가해 볼까요?", write "새 플랫폼을 추가하고 싶어요"
- If a question sounds awkward, the title does not have to be a question.
  - Example: instead of "낯선 용어는 무슨 뜻인가요?", write "용어의 뜻이 궁금해요"
- Include the key term and keep it within 30 characters.
  - Example: instead of "막혔을 때는 어떻게 하나요?", write "작업이 멈췄을 때 해결 방법이 궁금해요"
- Write part titles and section headings inside a chapter as statements, with a consistent style at the same level. Do not add explanations in parentheses.
  - Example: instead of "1부. 구조 (minimal)", write "1부. 구조 알아보기"

## Translation

Apply when you write a document in one language from its counterpart in another.

These are references for translation quality. Never change the meaning, rules or structure of the source to follow them.

- MQM: https://www.themqm.org/mqm-pillars/typology/, https://www.w3.org/community/mqmcg/
- European Commission translation quality: https://translation.ec.europa.eu/languages-and-translation-european-commission/translation-quality_en
- Google developer documentation style: https://developers.google.com/style/translation, https://developers.google.com/style/prescriptive-documentation
- Microsoft localization: https://learn.microsoft.com/en-us/globalization/localization/localize-software
- Requirement levels: RFC 2119, RFC 8174

### Keep the meaning

- Keep the meaning and purpose of the source.
- Keep the strength of every statement. Obligation stays obligation, prohibition stays prohibition, recommendation stays recommendation, and permission stays permission.

  | Strength | English | Korean |
  |---|---|---|
  | Obligation | must, always, imperative | ~해야 해요, ~하세요 |
  | Prohibition | never, do not | ~하지 않아요, ~하지 마세요 |
  | Recommendation | should, prefer | ~하는 것이 좋아요 |
  | Permission | may, can | ~할 수 있어요 |

- Do not drop or change conditions, exceptions, negations, order or scope.
- Do not summarize, merge, reinterpret or add content.
- Keep code, commands, settings, file names, paths and anchors as they are.
- Use one term for one concept, the same term the other documents of that language use.

### Write naturally

- Write as a native writer of the target language would. Do not translate word for word.
- Follow the style guides and "Sentences" above in the target language.

### Check

Before committing, compare the source and the translation sentence by sentence. Look for these problems:

- omission or addition
- mistranslation
- a change of strength, scope or logic
- wrong terms
- a changed structure
- unnatural sentences

Fix what you find. Report what you could not resolve.

For anything else about writing documents, follow the format of the existing documents where possible.
