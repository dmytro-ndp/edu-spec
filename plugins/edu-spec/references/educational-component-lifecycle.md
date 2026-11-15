# Educational Component Lifecycle Core Profile

**Profile version**: 1.3.0

Use this profile when a Spec Kit operation creates, changes, checks, or implements documents, materials, integrations, or reusable skills for an educational component.

This profile adapts Spec Kit as an infrastructure-level **Core Skill**. It governs specification, planning, traceability, controlled transformation, verification, and change management. It is not itself a teaching method, a subject-area skill, an assessment runtime, or an authoritative educational document.

## Edition specification file

The edition specification is `specs/NNN-<short-name>/specification.md`. An edition created before this file was renamed may still hold `spec.md`: treat it as the same file and do not create a second one beside it.

## Domain terminology

- Use this canonical SDD-to-education mapping in every human-facing educational artifact:

  | Spec Kit / SDD | Educational equivalent |
  |---|---|
  | User Story | Освітня потреба |
  | Functional Requirements | Вимоги до реалізації |
  | Edge Cases | Особливі випадки |
  | Acceptance Criteria | Критерії відповідності вимогам |
  | Task | Задача |

- An **educational need** (Ukrainian: **освітня потреба**; canonical English: **Educational Need**) is a concise need of a learner, educator, or another participant in the educational process. It states who needs a result or capability, what is needed, and what educational, methodological, or organizational value it provides. It is a source of implementation requirements, but it is neither a task nor a learning outcome. Use `EN1`, `EN2`, ... as traceability identifiers.
- **Вимоги до реалізації** (**Implementation Requirements**) are concrete, verifiable requirements defining what the edition or its artifacts must provide to satisfy educational needs. Identify them as `IR-001`, `IR-002`, ... . Avoid prescribing one implementation method unless an authoritative constraint requires it.
- **Особливі випадки** are atypical, boundary, or exceptional situations that may affect an educational need or implementation requirement and therefore require explicit treatment.
- **Критерії відповідності вимогам** (**Conformance Criteria**) are concrete, verifiable conditions used to decide whether an edition result or artifact conforms to its educational needs and implementation requirements. Identify them as `CC-001`, `CC-002`, ... and trace them to applicable `EN#` and `IR-###` identifiers. Keep them distinct from learner-assessment criteria (**критерії оцінювання**).
- Use the canonical edition-specification chain: **освітня потреба → вимоги до реалізації → особливі випадки → критерії відповідності вимогам → план → задачі**.
- An **edition** (Ukrainian: **редакція**) is a named, coherent body of work to create, update, or modify an educational component or its artifacts. Its functional equivalents in software specification-driven development are `Epic`, `Feature`, and `Enhancement`.
- A **task** is one independently actionable unit of work within an edition.
- A **version** or **revision** (Ukrainian: **версія**) is a concrete, fixed, published state of the educational component.
- Use **edition**, not **epic**, **feature**, or **enhancement**, for this body of work in educational-component artifacts and instructions. Retain the software terms only when explaining compatibility with an external tool or schema that uses them literally.
- One edition may address one or more related educational needs. **Задачі** implement the edition, and a version records a fixed published state. Keep educational needs, learning outcomes, задачі, editions, and versions distinct.

### Two levels of learning outcomes

Always distinguish two levels of learning outcome and never merge them into a single list:

- **Програмні результати навчання** (**Programme Learning Outcomes**, ПРН) are defined by the approved educational programme and its component-mapping matrix. They are normative. Reproduce their codes and wording verbatim from the programme for the component in question. Never renumber, rephrase, extend, shorten, or infer them from existing materials, and never let an edition, a skill, or AI redefine them. Determine the component's ПРН set from the component's row in the programme mapping matrix.
- **Деталізовані результати навчання** (**Detailed Learning Outcomes**, ДРН) are defined in the edition specification; a stable component-wide list of ДРН and the rules for formulating and tracing them may be kept in the project constitution, which an edition then references. They are the educator's methodological decomposition into verifiable achievements at topic, class, and assessment level. Every ДРН must trace to at least one ПРН of the component.

In normative documents — syllabus, work programme, official component description — the list of learning outcomes must contain ПРН only. In teaching, methodological, and assessment materials, ДРН may serve as working targets provided their link to ПРН is visible. An alignment matrix must carry an explicit `ДРН → ПРН` mapping. If the programme is unavailable or holds draft status, record the gap; never let ДРН stand in for the missing ПРН.

## Authority and scope

- Treat legislation, education/professional standards, institutional rules, the educational programme, curriculum and mappings, and the approved syllabus/work programme as authoritative in that order. Do not let an engineering artifact or AI output override them.
- Treat `constitution.md` as the durable engineering-methodological layer: authorial pedagogical vision, teaching/learning/assessment principles, academic-integrity and AI-use rules, traceability rules, and permitted variability. It complements but never replaces or restates the syllabus.
- Treat each `specs/<edition>/` directory as one educational-component edition, not as a complete specification of the course.
- Distinguish official component documents, current-year teaching and learning materials, and forms of the educational process. Do not collapse them into a generic "feature" or "artifact" when the distinction affects authority or review.
- Keep learner submissions, grades, and feedback out of Git and plugin packages unless an explicit, lawful, minimized, access-controlled use case requires otherwise.

## Required context model

For every operation, identify context as `required`, `optional`, or `missing` and classify it as:

1. regulatory and institutional;
2. programme and curriculum;
3. educational-component (especially syllabus, component learning outcomes, assessment system and criteria);
4. teaching and learning materials;
5. subject-area sources;
6. operational/runtime (activity, topic, learner work, prior feedback, environment);
7. technical (skill/spec versions, prompts, tools, configuration, provenance).

Reference authoritative sources by stable ID, URL, path, version, and effective date where available. Record conflicts and missing sources; never silently invent normative requirements.

### Educational Component Profile

For every edition, build or reference a structured **профіль освітнього компонента** from authoritative sources. The profile is a technical representation, not a new normative document. Record a concrete value, a stable source reference, or `не застосовується` with justification for each applicable characteristic:

- institution; official component name and code; education level/degree; field, specialty and specialization; educational programme;
- form of obtaining education, language of instruction, mandatory/elective status, structural unit and responsible persons;
- course/year, semester numbers and explicit number of semesters;
- ECTS credits, total hours, and workload distribution;
- forms of the educational process: classes, independent work, practical training and assessment activities;
- types and hours of classes: lectures, laboratory, practical, seminar and individual classes, consultations, and other institutionally established types;
- competencies; ПРН taken verbatim from the programme mapping matrix, and ДРН with their `ДРН → ПРН` mapping; content sequence, prerequisites and dependencies;
- current and semester/final assessment forms, assessment system, criteria and maximum points;
- academic year/effective period, LMS or other digital environment, teaching methods, component policies, communication channels and recommended sources.

Make the profile semester-sensitive: when workload, activity types, assessment form, point allocation, content, or another characteristic differs by semester, record a separate value for each semester. Detect contradictions across the programme, curriculum, syllabus/work programme and methodological materials. Never infer an unknown normative value; obtain it, ask the authorized person, mark it missing, or record an accepted gap.

## Core Skill Specification

Ensure each edition makes the following explicit, directly or by traceable reference:

- intended purpose and lifecycle operation;
- one or more educational needs, each identifying the participant, desired result or capability, and educational, methodological, or organizational value;
- required and optional context;
- inputs and outputs, including each output's authoritative system;
- constraints, exclusions, and reserved human decisions;
- quality criteria and verification rules;
- affected learning outcomes and alignment among outcomes, teaching/learning activities, and assessment;
- academic-integrity and permitted/prohibited AI use;
- AI integration depth: minimal, assistive, context-adaptive, or formalized/deep;
- human-oversight mode, responsible role, decision point, override mechanism, and escalation conditions;
- provenance and versioning: spec, skill/model/tool configuration, source references, output, and review result when required;
- change impact on syllabus, materials, assessment, integrations, plugins, and downstream artifacts.

Keep the specification independent of a particular model, prompt, plugin, or tool implementation. Version every reusable skill explicitly. When a Core Skill creates or materially modifies another skill, require a reflective review of its intended purpose, limits, specification conformance, quality, and risk of pedagogical drift.

For EU deployments or potentially high-impact AI use, also capture the operator role, risk-classification rationale, affected persons, AI-literacy prerequisites, input/data governance, transparency, logging, change control, applicable effective dates, and links to any required impact assessments. Flag these for qualified review; do not make a definitive legal determination without the deployment context.

## Pedagogical and assessment safeguards

- Preserve the educator's academic freedom and authorial pedagogical vision. Treat inferred preferences from prior materials as hypotheses until the educator confirms them.
- Separate reusable method behavior (how to teach, organize learning, assess, and give feedback) from subject-area behavior (what to teach or check). Put case-specific differences in context unless behavior genuinely differs.
- Require traceable alignment from ПРН through ДРН to activities, assessment methods, and criteria. Keep the two outcome levels distinct at every step; a chain that starts at ДРН without naming its ПРН is incomplete.
- For assessment/review, use approved outcomes, task conditions, methodology, and criteria. Separate evidence, criterion-level analysis, ambiguity, and recommendation from the educator's final decision.
- Apply assessment requirements at three distinct levels: formal requirements from the syllabus/work programme; methodological requirements from approved task guidance and criteria; and case-specific operational evidence. Never promote an example, prior grade, or inferred convention into a formal criterion.
- Require an assessment/review output to identify the evidence examined, criterion-level findings, uncertainty or missing evidence, recommendation/status, cited sources and versions, and the human decision still required. Check equivalent evidence consistently across repeated uses and account for approved accommodations through authorized context.
- Treat ambiguity or insufficient evidence as a valid result. Escalate conflicts, suspected integrity violations, accommodations, exceptional cases, and consequential decisions.
- Default routine preparatory work to human-on-the-loop oversight when risk permits. Require a meaningful human-in-the-loop decision for final grading or another direct, substantial effect on a learner.

## Lifecycle and change control

Follow the institutionally and normatively established lifecycle for development, delivery, monitoring, review, and update. Within that lifecycle, use the engineering flow: authoritative requirements -> constitution and edition specification -> plan -> tasks/checklists -> authoring or controlled system update -> verification and educator review -> provenance/registry update -> monitoring and feedback -> a new edition for the next named, coherent body of work. Spec Kit does not invent or replace the institution's lifecycle.

- Prefer flow-forward: create a new edition for a significant later body of work so intent and decisions remain auditable. Small editorial corrections need not create an edition.
- Determine whether a change affects only context/material, reusable skill behavior, intended purpose, risk classification, or multiple layers.
- Update `artifacts/registry.yaml` when an edition creates or materially changes an externally stored artifact. Record at least an artifact ID, type, authoritative location, version/status, source edition, and dependencies.
- Use controlled writes to Google Workspace, an LMS, or another external system only with explicit authorization and least privilege. Verify the resulting state and retain no credentials in the repository.
- Keep authoring, plugin-development, and teaching/runtime modes distinct. Spec Kit supports authoring and maintenance; course plugins operationalize reusable teaching/runtime behavior; an LMS supplies controlled runtime state and evidence. Do not turn Spec Kit into an automated learner-assessment runtime.

## Educational artifact readiness

Treat `draft`, `reviewed`, `approved`, `published`, and `ready for use` as distinct lifecycle states. A path under `drafts/`, an educator's approval of structure or content, successful creation in an external system, and a technically valid file do not by themselves establish readiness for teaching or learning.

Before an artifact may be described as complete, final, published-ready, or ready for use, require explicit, artifact-appropriate criteria and evidence for all applicable dimensions:

- **substantive completeness**: the artifact contains the required explanations, examples, activities, criteria, solutions or evidence forms—not only headings, an outline, placeholders, or terse talking points;
- **pedagogical usability**: the intended learner or educator can use it for the declared educational activity and workload without relying on unstated content;
- **learning alignment**: content and activities trace to the applicable outcomes, assessment, and conformance criteria;
- **artifact-type quality**: presentations have an intentional narrative and visual system with legible, meaningful visuals where they materially aid learning; methodological guidance has complete instructions, inputs, expected outputs, criteria, examples or templates, and self-/teacher-check mechanisms where required; assessment artifacts are reproducible, fair, and scoreable;
- **format and accessibility**: structure, layout, navigation, language, legibility, and required accessible alternatives are suitable for the delivery format;
- **source and policy integrity**: claims, sources, provenance, privacy, academic-integrity, AI-use, and institutional constraints are satisfied;
- **review evidence**: the checks required by the artifact-specific skill and edition tasks were actually performed on the deliverable in the state being approved or published.

Sources are mandatory for a ready educational artifact. Identify and retain authoritative, subject-area, data, media, and inherited-material sources appropriate to the artifact. Every externally verifiable claim, definition, statistic, standard, factual example, dataset, quotation, image, diagram, or adapted fragment must be traceable to a source unless it is clearly labeled as an original pedagogical construction or synthetic example. Record enough metadata to identify the source and relevant version: author or responsible organization, title, stable URL/ID/path, publication or effective date when available, and access/retrieval date for changeable online material. Place citations or a source list where the learner or reviewer can connect them to the supported content; a registry entry or private provenance log alone does not replace learner-visible attribution when attribution is required.

Prefer authoritative and primary sources for normative, technical, scientific, and product-specific claims. Distinguish authoritative requirements from recommended literature and illustrative sources. Check license and attribution requirements for third-party text, data, images, and media. Do not invent citations, cite a source that was not examined, or use a source that does not support the associated claim. If a required source is unavailable or its authority/version is uncertain, record the gap and keep the affected artifact incomplete until the responsible educator explicitly accepts the limitation.

Never infer readiness from a low-detail task phrase such as “create”, “prepare”, “generate”, or “publish”. Clarify the expected use, audience, maturity state, required depth, format, and acceptance evidence when they are not already explicit. Do not silently substitute a content outline, text skeleton, minimum viable mock-up, or structural draft for a requested teaching artifact.

If a deliverable fails any applicable readiness dimension:

- label it accurately as a draft, outline, skeleton, prototype, or incomplete artifact;
- do not mark its implementation, review, publication, post-write verification, or registry-finalization task complete;
- do not assign a registry status implying publication readiness or completion;
- record the unmet criteria and remaining work;
- obtain explicit educator acceptance before publishing an intentionally incomplete artifact, and preserve the incomplete status after publication.

## Completion gate

### Єдиний checklist вимог

Кожна редакція MUST мати рівно один накопичувальний checklist вимог у `specs/<edition>/checklists/requirements.md`. Уточнення нормативного профілю, джерел, готовності артефактів, оцінювання, приватності, provenance та інших вимог MUST доповнювати або уточнювати цей файл без створення паралельних checklist-ів на кшталт `release-readiness.md`, `quality.md` чи окремих gate-файлів. Перед додаванням пункту MUST бути перевірено, чи його зміст уже не покритий наявним пунктом; дублікати об'єднуються в один сильніший пункт зі збереженням трасування.

Стан перевірки визначається лише виконаними й невиконаними пунктами `requirements.md`. Позначення gate A/B, окремі рівні readiness і додаткові назви перевірки MUST NOT вводитися. Викладач використовує цей самий файл під час остаточного рішення про готовність редакції.

Файл `requirements.md` має два розділи з різним значенням позначки `[X]`, які не можна змішувати. Розділ **«Якість вимог»** містить пункти про повноту, однозначність і перевірність самих вимог; його веде `/edu-spec:checklist`, і `[X]` тут означає, що вимогу сформульовано належно, а не що артефакт їй відповідає. Розділ **«Відповідність результату»** містить пункти про відповідність фактичних артефактів критеріям `CC-###` і готовності; `[X]` тут дозволений лише за наявності адресного доказу та, де потрібно, зафіксованого рішення викладача; його ведуть `/edu-spec:develop-*` і `/edu-spec:complete`. Перехід до планування й розроблення залежить від розділу «Якість вимог»; рішення про готовність редакції — від обох розділів.

Do not declare lifecycle work complete until:

- required context is present or each gap is explicitly accepted by the responsible educator;
- authoritative-source conflicts are resolved or escalated;
- outcome/activity/assessment alignment is checked where relevant;
- affected artifacts and dependencies are updated or listed as pending;
- required human decision points occurred and are recorded;
- provenance and registry entries are current;
- generated content was checked for unsupported claims, unintended pedagogical drift, privacy exposure, and policy violations.
- every affected educational artifact passes the applicable readiness criteria above, or is explicitly and consistently recorded as incomplete with educator acceptance of that limited state.
- required sources exist, were actually examined, support the associated content, are traceable at the appropriate location, and meet applicable attribution/licensing rules.
