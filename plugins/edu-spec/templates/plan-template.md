# План редакції освітнього компонента: [РЕДАКЦІЯ]

> План ведеться українською мовою. Англійська застосовується лише для усталених
> предметних термінів і точних технічних позначень.

**Редакція**: `[###-назва-редакції]` | **Дата**: [ДАТА] | **Специфікація**: [посилання]

**Вхід**: специфікація редакції з `/specs/[###-назва-редакції]/specification.md`

**Note**: This template is filled in by the `/edu-spec:plan` command; the execution workflow is defined in that skill.

## Summary

[Освітні потреби редакції, головний очікуваний результат і обраний спосіб його досягнення — за специфікацією та research.md]

## Technical Context

<!--
  Заповніть лише те, що стосується редакції. Невідоме позначайте NEEDS CLARIFICATION;
  нормативні значення не вгадуйте — посилайтеся на профіль освітнього компонента.
-->

**Артефакти редакції**: [перелік із типом за профілем маршрутизації: course-document / lecture / guided-activity / assignment / assessment / learning-resource / assessment-tooling]

**Системи обліку**: [де зберігається кожен артефакт: офісний пакет, LMS, репозиторій; стабільні ID або шляхи]

**Формати**: [документ, презентація, таблиця, Markdown, ресурс LMS — як спосіб зберігання, не як критерій готовності]

**Інструменти й маршрути доступу**: [CLI офісного пакета, MCP-сервіс LMS, локальні скрипти — за конституцією компонента; або NEEDS CLARIFICATION]

**Перевірка**: [як перевіряється кожен тип артефакту: рендеринг, звірка джерел, матриця узгодження, читання зовнішнього стану після запису]

**Обмеження**: [обсяг, тривалість занять, строки, доступність, ліцензії джерел, межі затвердження]

**Програмна складова** *(лише якщо редакція містить код або плагін курсу)*: [мова й версія, залежності, тести, цільове середовище; інакше — «не застосовується»]

## Educational Lifecycle Context

**Lifecycle operation**: [develop / deliver / monitor / review / update]

**Authoritative inputs**: [IDs, paths/URLs, versions, effective dates]

**Outputs and authoritative systems**: [artifact -> system of record]

**Routing**: [Artifact type -> Executor (`/edu-spec:develop-*`) -> system of record -> tool -> evidence -> decision role]

**Alignment impact**: [ПРН як успадкований контекст; ДРН редакції з відображенням ДРН -> ПРН; зачеплені активності й оцінювання]

**AI and oversight profile**: [integration depth, risk rationale, oversight mode/decision point/escalation]

**Data boundaries**: [learner/personal data, least-privilege access, retention, prohibited copies]

**Change classification**: [context/material only / reusable behavior / intended purpose or risk / mixed]

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

[Gates determined based on the constitution file. If the educator accepted planning without a constitution, record that decision and the resulting gap here.]

Also gate on: no conflict with the authoritative syllabus; complete source traceability; preserved authorial pedagogical vision; aligned outcomes/activities/assessment; proportionate human oversight; academic-integrity, privacy, and provenance requirements; external systems accessed only through the route defined by the constitution, or a documented constitution-compliant exception; every planned verification is explicitly required by a task or active skill, otherwise separately authorized by the user.

## Project Structure

### Documentation (this edition)

```text
specs/[###-назва-редакції]/
├── specification.md     # /edu-spec:specify
├── checklists/
│   └── requirements.md  # єдиний checklist: «Якість вимог» і «Відповідність результату»
├── plan.md              # this file (/edu-spec:plan)
├── research.md          # Phase 0 output: sources, context and policy decisions
├── quickstart.md        # Phase 1 output: how to verify the edition end to end (if applicable)
├── data-model.md        # Phase 1 output, only when a persistent data model is involved
├── contracts/           # Phase 1 output, only when controlled interfaces are involved
├── context/             # source inventory, profile, data boundaries
├── matrices/            # alignment: ПРН -> ДРН -> activity -> assessment -> evidence
├── drafts/              # local authoring drafts, never the system of record
├── reviews/             # review records and educator decisions
├── provenance/          # log of external writes and source provenance
└── tasks.md             # /edu-spec:tasks (NOT created by /edu-spec:plan)
```

### Artifacts and implementation (repository root)

<!--
  Replace the tree below with the concrete layout of this course repository and delete what
  is unused. Never copy credentials, learner work, or grades here.
-->

```text
artifacts/registry.yaml      # link between editions and authoritative external artifacts
integrations/                # non-sensitive integration metadata (IDs, scopes), no secrets
plugins/<course-plugin>/     # course-specific teaching/runtime skills, if the edition changes them
tests/skill-fixtures/        # control examples for course skills, if applicable
```

**Structure Decision**: [Document the selected structure, the systems of record, and the stable identifiers of external artifacts]

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., external write without the constitution-defined route] | [current need] | [why the defined route is insufficient] |
