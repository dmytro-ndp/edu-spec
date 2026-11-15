---
name: "develop-study-aid"
description: "Створювати або оновлювати навчальні посібники, роздаткові матеріали, розв’язані приклади, збірники кейсів, ілюстрації та впорядковані каталоги освітніх ресурсів."
---

# Розроблення навчального ресурсу

Read [artifact routing](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md), the
project constitution, applicable IDs in `specification.md`, and the single
`checklists/requirements.md`. Use this for a reusable explanatory/reference
resource that is not a lecture, guided activity, assignment, assessment or
normative course document.

State the outcome level explicitly. **ПРН** are the programme's verbatim
outcomes; **ДРН** are the constitution's and specification's decomposition and
must each trace to at least one ПРН. A resource may be organized around ДРН, but
its declared alignment must reach ПРН.

Define users, learning purpose, scope, prerequisites, intended use, alignment
and accessibility. Provide accurate explanation, appropriate worked examples or
cases, navigation, terminology and boundaries.

Map claims and non-original media to specific sources; distinguish authoritative,
recommended, illustrative, inherited and synthetic content. Verify licenses,
attribution and practical access. Inspect the exact distributed format using the
relevant artifact skill.

Record criterion-level evidence by page, section, item or asset. Publication or
technical readability does not establish `ready for use`; missing accuracy,
source, access, accessibility or authorized-review evidence keeps it incomplete.

## Артефакт містить лише те, що потрібно його адресатові

Готовий артефакт — навчальний документ, а не звіт про його виготовлення. Не вноси
до нього службових деталей процесу: тип артефакту й виконавця skill, стан чернетки,
номер редакції, шляхи до файлів репозиторію, ідентифікатори вимог (`IR-…`, `CC-…`,
`ДРН-…`), рядки походження на кшталт «за `drafts/…`», пояснення методичних рішень
укладача, переліки прогалин, метатекст про те, як матеріал узгоджено з результатами
навчання, і розділи «Стан доказу».

Простежуваність, стан, прогалини й докази ведуться в `specification.md`, `checklists/`,
`reviews/`, записах походження та `artifacts/registry.yaml` — не в матеріалі, який
отримує здобувач освіти або викладач-користувач. Виняток — відомості, яких вимагає
сама форма документа: бібліографічні посилання, рядок «Джерело:» під таблицею чи
рисунком, вихідні дані видання, гриф і реквізити затвердження.

Перед здачею перечитай артефакт очима адресата: кожен абзац має відповідати на
питання «що робити, як робити, за чим оцінять». Абзац, який пояснює, чому матеріал
саме такий або як його створювали, вилучають.

## Позначення про використання ШІ

Кожний навчальний артефакт, створений або суттєво змінений за допомогою ШІ, MUST містити
**внизу титульної сторінки** (титульного слайда, першої сторінки документа) позначення:

> Підготовлено за допомогою {AI}; зміст перевірено й відредаговано автором.

`{AI}` — назва саме того ШІ-асистента, який фактично виконував цей skill і генерував
артефакт (наприклад: `Claude`, `GPT-5`, `Gemini`). Назву не вигадують і не успадковують
з інших артефактів: якщо артефакт створювався кількома асистентами, перелічують тих,
чий внесок є в поточній версії.

Вимоги до оформлення:

- розміщення — нижня частина титульної сторінки, окремим рядком;
- кегль менший за основний текст, колір із достатнім контрастом до тла;
- позначення не замінює авторства: автор артефакту залишається зазначеним окремо;
- формулювання не пом'якшують і не розширюють — відповідальність за зміст несе автор,
  який його перевірив і відредагував;
- позначення оновлюють, якщо артефакт суттєво змінює інший асистент.

Артефакт без цього позначення не вважається готовим до передавання чи публікації.

Позначення стверджує, що автор перевірив і відредагував зміст, тому воно набуває чинності лише після
фактичної перевірки: доки рішення викладача щодо цього артефакту не зафіксовано в `reviews/`, артефакт
лишається чернеткою і не отримує статусів `approved`, `published` чи `ready for use`, навіть якщо
позначення вже розміщено.
