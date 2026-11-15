---
name: "checklist"
description: "Generate a requirements-quality checklist for an educational-component edition, its Educational Needs, and its normative Educational Component Profile, including semesters, workload, educational-process forms, class types, assessment, traceability, pedagogy, AI oversight, privacy, provenance, and change impact."
---

## Educational Component Core Profile

If the checklist concerns an educational component, read and apply [the shared lifecycle profile](${CLAUDE_PLUGIN_ROOT}/references/educational-component-lifecycle.md), including its Educational Component Profile. Select applicable dimensions from normative-profile completeness and semester sensitivity, authority/source traceability, learning alignment, authorial pedagogical vision, assessment reproducibility and fairness, ambiguity/escalation, academic integrity and AI transparency, oversight, privacy/data governance, artifact registry, provenance, and downstream impact. Keep items as tests of requirement quality rather than implementation steps.


## Два рівні результатів навчання

Розрізняй **програмні результати навчання (ПРН)**, визначені затвердженою ОПП та її матрицею відповідності, і **деталізовані результати навчання (ДРН)**, визначені конституцією та специфікацією редакції. ПРН нормативні: коди й формулювання відтворюються дослівно за рядком компонента в матриці ОП, не перенумеровуються й не переформульовуються. ДРН — авторська методична декомпозиція; кожен ДРН MUST трасуватися щонайменше до одного ПРН. У нормативних документах перелік результатів складається лише з ПРН; у навчальних і контрольних матеріалах ДРН допустимі за видимого зв'язку з ПРН.

Додавай до `requirements.md` пункти на обидва рівні окремо: чи звірено ПРН дослівно з матрицею ОП, чи визначено ДРН, чи має кожен ДРН трасування до ПРН і чи не містить нормативний документ ДРН у переліку результатів.

## Якість вимог до спеціалізованих артефактів

Прочитай [маршрутизацію освітніх артефактів](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md). Додавай до єдиного `requirements.md` питання про те, чи визначені для кожного застосовного типу артефакту його аудиторія, використання, достатність, педагогічна структура, джерела, доступність, докази й уповноважене рішення. Позначка `[X]` підтверджує лише якість формулювання вимоги й ніколи не є доказом відповідності реалізованого артефакту.

## Checklist Purpose: "Unit Tests for English"

**CRITICAL CONCEPT**: Checklists are **UNIT TESTS FOR REQUIREMENTS WRITING** - they validate the quality, clarity, and completeness of requirements in a given domain.

**NOT for verification/testing**:

- ❌ NOT "Verify the button clicks correctly"
- ❌ NOT "Test error handling works"
- ❌ NOT "Confirm the API returns 200"
- ❌ NOT checking if code/implementation matches the spec

**FOR requirements quality validation**:

- ✅ "Are visual hierarchy requirements defined for all card types?" (completeness)
- ✅ "Is 'prominent display' quantified with specific sizing/positioning?" (clarity)
- ✅ "Are hover state requirements consistent across all interactive elements?" (consistency)
- ✅ "Are accessibility requirements defined for keyboard navigation?" (coverage)
- ✅ "Чи визначено у специфікації дії за недоступності авторитетного артефакта?" (особливі випадки)

**Metaphor**: If your spec is code written in English, the checklist is its unit test suite. You're testing whether the requirements are well-written, complete, unambiguous, and ready for implementation - NOT whether the implementation works.

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before checklist generation)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_checklist` key
- If the YAML cannot be parsed or is invalid, skip hook checking silently and continue normally
- Filter out hooks where `enabled` is explicitly `false`. Treat hooks without an `enabled` field as enabled by default.
- For each remaining hook, do **not** attempt to interpret or evaluate hook `condition` expressions:
  - If the hook has no `condition` field, or it is null/empty, treat the hook as executable
  - If the hook defines a non-empty `condition`, skip the hook and leave condition evaluation to the HookExecutor implementation
- When constructing slash commands from hook command names, replace dots (`.`) with hyphens (`-`). For example, `speckit.git.commit` → `/speckit-git-commit`.
- For each executable hook, output the following based on its `optional` flag:
  - **Optional hook** (`optional: true`):
    ```
    ## Extension Hooks

    **Optional Pre-Hook**: {extension}
    Command: `/{command}`
    Description: {description}

    Prompt: {prompt}
    To execute: `/{command}`
    ```
  - **Mandatory hook** (`optional: false`):
    ```
    ## Extension Hooks

    **Automatic Pre-Hook**: {extension}
    Executing: `/{command}`
    EXECUTE_COMMAND: {command}

    Wait for the result of the hook command before proceeding to the Execution Steps.
    ```
    After emitting the block above you MUST actually invoke the hook and wait for it to finish before continuing. Run it the same way you would run the command yourself in this agent/session (the invocation may differ from the literal `{command}` id shown above, e.g. a skills-mode agent runs it as `/edu-spec:...`). Emitting the block alone does not run the hook.
- If no hooks are registered or `.specify/extensions.yml` does not exist, skip silently

## Execution Steps

1. **Setup**: Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/python/check_prerequisites.py --json --paths-only` from repo root and parse JSON for FEATURE_DIR, FEATURE_SPEC, IMPL_PLAN and TASKS. The checklist precedes planning in the edition life cycle, so `plan.md` and `tasks.md` may not exist yet: treat them as optional context and never require them here.
   - All file paths must be absolute.
   - For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **IF EXISTS**: Load `.specify/memory/constitution.md` for project principles and governance constraints.

3. **Clarify intent (dynamic)**: Derive up to THREE initial contextual clarifying questions (no pre-baked catalog). They MUST:
   - Be generated from the user's phrasing + extracted signals from spec/plan/tasks
   - Only ask about information that materially changes checklist content
   - Be skipped individually if already unambiguous in `$ARGUMENTS`
   - Prefer precision over breadth

   Generation algorithm:
   1. Extract signals: educational component type, programme context, semester count, workload, forms of educational process, class types, assessment, normative risk, stakeholder roles, and explicit deliverables. Use software-specific signals only when the edition actually includes software.
   2. Cluster signals into candidate focus areas (max 4) ranked by relevance.
   3. Identify probable audience & timing (author, reviewer, QA, release) if not explicit.
   4. Detect missing dimensions: scope breadth, depth/rigor, risk emphasis, exclusion boundaries, measurable критерії відповідності вимогам.
   5. Formulate questions chosen from these archetypes:
      - Scope refinement (e.g., "Should this include integration touchpoints with X and Y or stay limited to local module correctness?")
      - Risk prioritization (e.g., "Which of these potential risk areas should receive mandatory gating checks?")
      - Depth calibration (e.g., "Is this a lightweight pre-commit sanity list or a formal release gate?")
      - Audience framing (e.g., "Will this be used by the author only or peers during PR review?")
      - Boundary exclusion (e.g., "Should we explicitly exclude performance tuning items this round?")
      - Scenario class gap (e.g., "No recovery flows detected—are rollback / partial failure paths in scope?")

   Question formatting rules:
   - If presenting options, generate a compact table with columns: Option | Candidate | Why It Matters
   - Limit to A–E options maximum; omit table if a free-form answer is clearer
   - Never ask the user to restate what they already said
   - Avoid speculative categories (no hallucination). If uncertain, ask explicitly: "Confirm whether X belongs in scope."

   Defaults when interaction impossible:
   - Depth: Standard
   - Audience: Reviewer (PR) if code-related; Author otherwise
   - Focus: Top 2 relevance clusters

   Output the questions (label Q1/Q2/Q3). After answers: if ≥2 scenario classes (Alternate / Exception / Recovery / Non-Functional domain) remain unclear, you MAY ask up to TWO more targeted follow‑ups (Q4/Q5) with a one-line justification each (e.g., "Unresolved recovery path risk"). Do not exceed five total questions. Skip escalation if user explicitly declines more.

4. **Understand user request**: Combine `$ARGUMENTS` + clarifying answers:
   - Derive checklist theme (e.g., security, review, deploy, ux)
   - Consolidate explicit must-have items mentioned by user
   - Map focus selections to category scaffolding
   - Infer any missing context from spec/plan/tasks (do NOT hallucinate)

5. **Load edition context**: Read from FEATURE_DIR:
   - specification.md: Educational Needs, edition requirements, and scope
   - plan.md (if exists): Technical details, dependencies
   - tasks.md (if exists): Implementation tasks
   - authoritative programme, curriculum, syllabus/work-programme references needed to evaluate the Educational Component Profile; if unavailable, require the checklist to expose the gap rather than infer values

   **Context Loading Strategy**:
   - Load only necessary portions relevant to active focus areas (avoid full-file dumping)
   - Prefer summarizing long sections into concise scenario/requirement bullets
   - Use progressive disclosure: add follow-on retrieval only if gaps detected
   - If source docs are large, generate interim summary items instead of embedding raw text

6. **Generate checklist** - Create "Unit Tests for Requirements":
   - Create `FEATURE_DIR/checklists/` directory if it doesn't exist
   - Use exactly one cumulative checklist file: `FEATURE_DIR/checklists/requirements.md`.
   - Never create domain-specific, readiness, release, assessment, security, or other parallel checklist files for the same edition unless the user explicitly requests multiple files.
   - File handling behavior:
     - If file does NOT exist: Create new file and number items starting from CHK001
     - If file exists: inspect existing items first; update or strengthen the matching item when the new concern overlaps, and append a new globally numbered item only when the concern is genuinely distinct.
   - Preserve decisions and traceability, but merge duplicates instead of accumulating repeated formulations.
   - Use only the completed/incomplete status of items in `requirements.md`; do not introduce gate A/B or another named verification level.
   - Write the items generated by this command under the section `## Якість вимог`. Never write requirement-quality items into `## Відповідність результату`: that section records conformance of delivered artifacts with addressed evidence and is maintained by `/edu-spec:develop-*` and `/edu-spec:complete`. If the file has no such sections yet, create both headings and leave the second one empty.

   **CORE PRINCIPLE - Test the Requirements, Not the Implementation**:
   Every checklist item MUST evaluate the REQUIREMENTS THEMSELVES for:
   - **Completeness**: Are all necessary requirements present?
   - **Clarity**: Are requirements unambiguous and specific?
   - **Consistency**: Do requirements align with each other?
   - **Measurability**: Can requirements be objectively verified?
   - **Coverage**: Чи охоплено всі освітні потреби та особливі випадки?

   **Category Structure** - Group items by requirement quality dimensions:
   - **Повнота нормативного профілю освітнього компонента**
   - **Семестрова чутливість і навчальне навантаження**
   - **Форми освітнього процесу та види навчальних занять**
   - **Requirement Completeness** (Are all necessary requirements documented?)
   - **Requirement Clarity** (Are requirements specific and unambiguous?)
   - **Requirement Consistency** (Do requirements align without conflicts?)
   - **Якість критеріїв відповідності вимогам** (Чи є вони вимірюваними?)
   - **Термінологічна межа** (Чи не змішані критерії відповідності вимогам із критеріями оцінювання результатів навчання?)
   - **Scenario Coverage** (Are all flows/cases addressed?)
   - **Edge Case Coverage** (Are boundary conditions defined?)
   - **Нефункціональні вимоги до реалізації** (продуктивність, безпека, доступність тощо — чи визначені вони?)
   - **Dependencies & Assumptions** (Are they documented and validated?)
   - **Ambiguities & Conflicts** (What needs clarification?)
   - **Готовність навчальних артефактів** (Чи визначено, що відрізняє структуру/чернетку від завершеного й придатного до використання матеріалу?)
   - **Джерела та атрибуція навчальних артефактів** (Чи визначено необхідні джерела, їхню авторитетність, актуальність, простежуваність і правила використання?)

   **Обов’язкове покриття готовності навчальних артефактів**:
   - Чи визначено для кожного типу артефакту цільову аудиторію, сценарій використання, очікуваний рівень деталізації та стан життєвого циклу? [Completeness]
   - Чи відмежовано outline/каркас/чернетку, змістово схвалений матеріал, технічно опублікований файл і готовий до навчального використання артефакт? [Clarity, Consistency]
   - Чи задано вимірювані критерії змістової повноти, педагогічної придатності, узгодження з РН/активностями/оцінюванням, форматної та доступнісної якості? [Measurability, Coverage]
   - Чи визначено артефакт-специфічну повноту: для презентацій — наратив, достатній навчальний зміст, приклади, навмисний візуальний підхід і фактична візуальна перевірка; для методичних матеріалів — повні інструкції, входи, результати, процедура, приклади/шаблони, критерії, правила подання/захисту та механізми перевірки? [Completeness, Gap]
   - Чи визначено докази, які мають бути перевірені в кінцевому артефакті перед схваленням, публікацією та зміною статусу? [Traceability, Measurability]
   - Чи забороняють вимоги вважати сам факт створення файла, ненульовий readback, правильну папку або MIME-тип достатнім доказом готовності? [Clarity, Gap]
   - Чи визначено поведінку за непроходження критерію: точний неповний статус, незакриті залежні задачі, перелік залишкової роботи й окреме прийняття викладачем навмисно неповної публікації? [Exception Flow, Recovery]

   **Обов’язкове покриття джерел**:
   - Чи вимагають специфікація або план джерела для перевірних тверджень, визначень, статистики, стандартів, фактичних прикладів, даних, цитат, зображень, діаграм і адаптованих фрагментів? [Completeness, Gap]
   - Чи визначено ієрархію авторитетності та перевагу первинних/офіційних джерел для нормативних, технічних, наукових і продукт-специфічних тверджень? [Clarity, Authority]
   - Чи задано мінімальні метадані джерела: автор/організація, назва, стабільний URL/ID/шлях, версія або дата чинності/публікації та дата доступу для змінних онлайн-матеріалів? [Completeness, Traceability]
   - Чи визначено зв’язок цитати або посилання з конкретним твердженням чи елементом, а не лише наявність загальної бібліографії? [Measurability, Traceability]
   - Чи відмежовано авторитетні джерела вимог, рекомендовану літературу, ілюстративні джерела, оригінальні педагогічні конструкції та синтетичні приклади? [Clarity, Consistency]
   - Чи визначено правила ліцензування й атрибуції стороннього тексту, даних, зображень і медіа? [Compliance, Gap]
   - Чи забороняють вимоги вигадані, неперевірені, нерелевантні або механічно успадковані посилання, що не підтримують новий матеріал? [Integrity, Coverage]
   - Чи визначено, що відсутнє, недоступне, застаріле або неоднозначне джерело блокує готовність відповідної частини артефакту або потребує явного прийняття обмеження викладачем? [Exception Flow, Authority]

   **Обов’язкове покриття профілю освітнього компонента**:
   - Чи визначено заклад, назву й код компонента, рівень/ступінь, галузь, спеціальність, ОП/ОПП, форму здобуття освіти, мову та статус компонента або наведено однозначні authoritative references?
   - Чи визначено курс, номери й кількість семестрів, кредити ЄКТС, загальні години та розподіл навантаження?
   - Чи перелічено застосовні форми освітнього процесу: навчальні заняття, самостійну роботу, практичну підготовку й контрольні заходи?
   - Чи визначено наявність і години лекцій, лабораторних, практичних, семінарських, індивідуальних занять, консультацій та інших встановлених видів?
   - Чи визначено компетентності, результати навчання, змістову послідовність, передумови, форми контролю, систему й критерії оцінювання?
   - Чи визначено період дії, відповідальних осіб, структурний підрозділ, LMS, методи навчання, політики, комунікацію та джерела, коли вони застосовні?
   - Для кількох семестрів: чи окремо й несуперечливо задано години, види занять, зміст, контроль, оцінювані роботи й максимальні бали кожного семестру?
   - Для кожного поля: чи є конкретне значення, однозначне джерело або обґрунтована позначка `не застосовується`; чи позначено невідомі й суперечливі значення без AI-припущень?

   **HOW TO WRITE CHECKLIST ITEMS - "Unit Tests for English"**:

   ❌ **WRONG** (Testing implementation):
   - "Verify landing page displays 3 episode cards"
   - "Test hover states work on desktop"
   - "Confirm logo click navigates home"

   ✅ **CORRECT** (Testing requirements quality):
   - "Are the exact number and layout of featured episodes specified?" [Completeness]
   - "Is 'prominent display' quantified with specific sizing/positioning?" [Clarity]
   - "Are hover state requirements consistent across all interactive elements?" [Consistency]
   - "Are keyboard navigation requirements defined for all interactive UI?" [Coverage]
   - "Чи визначено резервну процедуру за недоступності авторитетного артефакта?" [Особливі випадки]
   - "Are loading states defined for asynchronous episode data?" [Completeness]
   - "Does the spec define visual hierarchy for competing UI elements?" [Clarity]

   **ITEM STRUCTURE**:
   Each item should follow this pattern:
   - Question format asking about requirement quality
   - Focus on what's WRITTEN (or not written) in the spec/plan
   - Include quality dimension in brackets [Completeness/Clarity/Consistency/etc.]
   - Reference spec section `[Spec §X.Y]` when checking existing requirements
   - Use `[Gap]` marker when checking for missing requirements

   **EXAMPLES BY QUALITY DIMENSION**:

   Нормативний профіль:
   - "Чи визначено кількість семестрів і номери семестрів реалізації компонента? [Completeness, Gap]"
   - "Чи розподілено години лекцій, лабораторних, практичних, семінарських, індивідуальних занять, консультацій і самостійної роботи за семестрами? [Coverage, Gap]"
   - "Чи узгоджено назви видів занять між навчальним планом, силабусом і методичними матеріалами? [Consistency]"
   - "Чи визначено форму контролю, оцінювані роботи й максимальні бали окремо для кожного семестру? [Completeness, Gap]"
   - "Чи має кожна нормативно значуща характеристика значення, authoritative reference або обґрунтовану позначку `не застосовується`? [Traceability]"

   Completeness:
   - "Are error handling requirements defined for all API failure modes? [Gap]"
   - "Are accessibility requirements specified for all interactive elements? [Completeness]"
   - "Are mobile breakpoint requirements defined for responsive layouts? [Gap]"

   Clarity:
   - "Is 'fast loading' quantified with specific timing thresholds? [Clarity, Spec §NFR-2]"
   - "Are 'related episodes' selection criteria explicitly defined? [Clarity, Spec §IR-5]"
   - "Is 'prominent' defined with measurable visual properties? [Ambiguity, Spec §IR-4]"

   Consistency:
   - "Do navigation requirements align across all pages? [Consistency, Spec §IR-10]"
   - "Are card component requirements consistent between landing and detail pages? [Consistency]"

   Coverage:
   - "Are requirements defined for zero-state scenarios (no episodes)? [Coverage, Edge Case]"
   - "Are concurrent user interaction scenarios addressed? [Coverage, Gap]"
   - "Are requirements specified for partial data loading failures? [Coverage, Exception Flow]"

   Measurability:
   - "Чи є вимоги до структури матеріалу вимірюваними й перевірними? [Критерії відповідності вимогам, Spec §IR-1]"
   - "Can 'balanced visual weight' be objectively verified? [Measurability, Spec §IR-2]"
   - "Чи можна об’єктивно відрізнити завершену презентацію від текстового каркаса за визначеними вимогами до змісту, прикладів, наративу, візуальної системи та перевірки макета? [Measurability, Gap]"

   **Scenario Classification & Coverage** (Requirements Quality Focus):
   - Check if requirements exist for: Primary, Alternate, Exception/Error, Recovery, Non-Functional scenarios
   - For each scenario class, ask: "Are [scenario type] requirements complete, clear, and consistent?"
   - If scenario class missing: "Are [scenario type] requirements intentionally excluded or missing? [Gap]"
   - Include resilience/rollback when state mutation occurs: "Are rollback requirements defined for migration failures? [Gap]"

   **Traceability Requirements**:
   - MINIMUM: ≥80% of items MUST include at least one traceability reference
   - Each item should reference: spec section `[Spec §X.Y]`, or use markers: `[Gap]`, `[Ambiguity]`, `[Conflict]`, `[Assumption]`
   - If no ID system exists: "Чи встановлено схему ID для вимог і критеріїв відповідності вимогам? [Traceability]"

   **Surface & Resolve Issues** (Requirements Quality Problems):
   Ask questions about the requirements themselves:
   - Ambiguities: "Is the term 'fast' quantified with specific metrics? [Ambiguity, Spec §NFR-1]"
   - Conflicts: "Do navigation requirements conflict between §IR-10 and §IR-10a? [Conflict]"
   - Assumptions: "Is the assumption of 'always available podcast API' validated? [Assumption]"
   - Dependencies: "Are external podcast API requirements documented? [Dependency, Gap]"
   - Missing definitions: "Is 'visual hierarchy' defined with measurable criteria? [Gap]"

   **Content Consolidation**:
   - Soft cap: If raw candidate items > 40, prioritize by risk/impact
   - Merge near-duplicates checking the same requirement aspect
   - If >5 low-impact special cases, create one item: "Чи враховано особливі випадки X, Y, Z у вимогах? [Coverage]"

   **🚫 ABSOLUTELY PROHIBITED** - These make it an implementation test, not a requirements test:
   - ❌ Any item starting with "Verify", "Test", "Confirm", "Check" + implementation behavior
   - ❌ References to code execution, user actions, system behavior
   - ❌ "Displays correctly", "works properly", "functions as expected"
   - ❌ "Click", "navigate", "render", "load", "execute"
   - ❌ Test cases, test plans, QA procedures
   - ❌ Implementation details (frameworks, APIs, algorithms)

   **✅ REQUIRED PATTERNS** - These test requirements quality:
   - ✅ "Are [requirement type] defined/specified/documented for [scenario]?"
   - ✅ "Is [vague term] quantified/clarified with specific criteria?"
   - ✅ "Are requirements consistent between [section A] and [section B]?"
   - ✅ "Can [requirement] be objectively measured/verified?"
   - ✅ "Чи враховано [особливі випадки] у вимогах?"
   - ✅ "Does the spec define [missing aspect]?"

7. **Structure Reference**: Generate the checklist following the canonical template in `${CLAUDE_PLUGIN_ROOT}/templates/checklist-template.md` for title, meta section, category headings, and ID formatting. If template is unavailable, use: H1 title, purpose/created meta lines, `##` category sections containing `- [ ] CHK### <requirement item>` lines with globally incrementing IDs starting at CHK001.

8. **Report**: Output full path to checklist file, item count, and summarize whether the run created a new file or appended to an existing one. Summarize:
   - Focus areas selected
   - Depth level
   - Actor/timing
   - Any explicit user-specified must-have items incorporated

**Important**: Every `/edu-spec:checklist` invocation for an edition updates the same `checklists/requirements.md`. Before writing, compare the proposed items semantically with existing ones and consolidate overlaps. This file and the completion status of its items are the entire requirements-quality check.

## Sample Items by Focus Area

All focus areas are written into the single `checklists/requirements.md`, section `## Якість вимог`; a focus area is a group of items, never a separate file.

**Профіль освітнього компонента**

- "Чи визначено форму семестрового контролю окремо для кожного семестру? [Completeness, Spec §Профіль]"
- "Чи має кожна характеристика профілю значення, посилання на авторитетне джерело або позначку «не застосовується» з обґрунтуванням? [Completeness]"
- "Чи зафіксовано суперечності між ОП, навчальним планом і силабусом разом із власником рішення? [Consistency, Gap]"

**Результати навчання та узгодження**

- "Чи відтворено ПРН дослівно за матрицею ОП і чи має кожен ДРН трасування щонайменше до одного ПРН? [Traceability]"
- "Чи визначено для кожного ДРН навчальну активність і спосіб отримання свідчень досягнення? [Coverage]"

**Оцінювання**

- "Чи сформульовано критерії оцінювання кожного виду роботи вимірюваними ознаками? [Measurability, Spec §IR-…]"
- "Чи відмежовано критерії відповідності вимогам `CC-###` від критеріїв оцінювання здобувачів? [Clarity]"
- "Чи визначено вимоги до зіставності варіантів завдання? [Completeness, Gap]"

**ШІ, нагляд і дані**

- "Чи визначено глибину інтеграції ШІ, режим людського нагляду та точку рішення для кожного ризикового результату? [Completeness]"
- "Чи визначено у вимогах дії за недоступності авторитетного артефакта або зовнішньої системи? [Edge Case, Gap]"
- "Чи заборонено у вимогах копіювання робіт, оцінок і персональних даних здобувачів до репозиторію? [Coverage]"

## Anti-Examples: What NOT To Do

**❌ WRONG - These test implementation, not requirements:**

```markdown
- [ ] CHK001 - Verify landing page displays 3 episode cards [Spec §IR-001]
- [ ] CHK002 - Test hover states work correctly on desktop [Spec §IR-003]
- [ ] CHK003 - Confirm logo click navigates to home page [Spec §IR-010]
- [ ] CHK004 - Check that related episodes section shows 3-5 items [Spec §IR-005]
```

**✅ CORRECT - These test requirements quality:**

```markdown
- [ ] CHK001 - Are the number and layout of featured episodes explicitly specified? [Completeness, Spec §IR-001]
- [ ] CHK002 - Are hover state requirements consistently defined for all interactive elements? [Consistency, Spec §IR-003]
- [ ] CHK003 - Are navigation requirements clear for all clickable brand elements? [Clarity, Spec §IR-010]
- [ ] CHK004 - Is the selection criteria for related episodes documented? [Gap, Spec §IR-005]
- [ ] CHK005 - Are loading state requirements defined for asynchronous episode data? [Gap]
- [ ] CHK006 - Can "visual hierarchy" requirements be objectively measured? [Measurability, Spec §IR-001]
```

**Key Differences:**

- Wrong: Tests if the system works correctly
- Correct: Tests if the requirements are written correctly
- Wrong: Verification of behavior
- Correct: Validation of requirement quality
- Wrong: "Does it do X?"
- Correct: "Is X clearly specified?"

## Post-Execution Checks

**Check for extension hooks (after checklist generation)**:
Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.after_checklist` key
- If the YAML cannot be parsed or is invalid, skip hook checking silently and continue normally
- Filter out hooks where `enabled` is explicitly `false`. Treat hooks without an `enabled` field as enabled by default.
- For each remaining hook, do **not** attempt to interpret or evaluate hook `condition` expressions:
  - If the hook has no `condition` field, or it is null/empty, treat the hook as executable
  - If the hook defines a non-empty `condition`, skip the hook and leave condition evaluation to the HookExecutor implementation
- When constructing slash commands from hook command names, replace dots (`.`) with hyphens (`-`). For example, `speckit.git.commit` → `/speckit-git-commit`.
- For each executable hook, output the following based on its `optional` flag:
  - **Optional hook** (`optional: true`):
    ```
    ## Extension Hooks

    **Optional Hook**: {extension}
    Command: `/{command}`
    Description: {description}

    Prompt: {prompt}
    To execute: `/{command}`
    ```
  - **Mandatory hook** (`optional: false`):
    ```
    ## Extension Hooks

    **Automatic Hook**: {extension}
    Executing: `/{command}`
    EXECUTE_COMMAND: {command}
    ```
    After emitting the block above you MUST actually invoke the hook and wait for it to finish before continuing. Run it the same way you would run the command yourself in this agent/session (the invocation may differ from the literal `{command}` id shown above, e.g. a skills-mode agent runs it as `/edu-spec:...`). Emitting the block alone does not run the hook.
- If no hooks are registered or `.specify/extensions.yml` does not exist, skip silently
