# Educational Component (Module) Lifecycle Core Profile

**Profile version**: 2.0.0

Use this profile when a Spec Kit operation creates, changes, checks, or implements documents, materials, integrations, or reusable skills for an educational component.

This profile adapts Spec Kit as an infrastructure-level **Core Skill**. It governs specification, planning, traceability, controlled transformation, verification, and change management. It is not itself a teaching method, a subject-area skill, an assessment runtime, or an authoritative educational document.

## Edition specification file

The edition specification is `specs/NNN-<short-name>/specification.md`. An edition created before this file was renamed may still hold `spec.md`: treat it as the same file and do not create a second one beside it.

## Institutional frame: Hochschule Fulda

This profile is bound to the German higher-education system as practised at
**Hochschule Fulda – University of Applied Sciences** (Hesse). The educational
component is a **module** (*Modul*) of a degree programme (*Studiengang*), and
its courses (*Lehrveranstaltungen*) are delivered within that module.

- Treat the following as the canonical vocabulary. Write artifacts in academic
  English; give the German term in italics on first use where it names a legal
  or institutional instrument, and quote German source text verbatim when its
  wording is binding.

  | German instrument | English term used here | Role |
  |---|---|---|
  | *Hessisches Hochschulgesetz* (HessHG), *Studienakkreditierungsstaatsvertrag* and the Hessian accreditation ordinance, KMK common structural guidelines, *Qualifikationsrahmen für deutsche Hochschulabschlüsse* (HQR) | statutory and national framework | binding; the edition never interprets it beyond what the institution has implemented |
  | *Allgemeine Bestimmungen für Studien- und Prüfungsordnungen der Hochschule Fulda* (ABPO) | General Examination Regulations | institution-wide rules: ECTS, modules, examination types, grading scale, retakes, deception, disadvantage compensation, examiners |
  | *Studien- und Prüfungsordnung* (SPO, *Besondere Bestimmungen*) of the programme | programme regulations | programme-specific rules, study plan, qualification objectives |
  | *Modulhandbuch* / *Modulbeschreibung* (an annex to the SPO) | module handbook / module description | formal identity of the module: credits, workload, learning outcomes, content, examination, prerequisites, language |
  | *Studienverlaufsplan* | study plan | semester placement of the module |
  | announcements of the examiner and the *Prüfungsausschuss* for the semester | semester announcements | binding details for the current run: examination form and scope where the SPO leaves a choice, dates, permitted aids, AI-use rules |
  | *Lehrveranstaltung*, course page in the LMS | course | teaching and learning in the current semester |
  | *Prüfungsleistung*, *Studienleistung*, *Prüfungsvorleistung* | graded examination, ungraded coursework, examination prerequisite | the three assessment categories; never merge them |
  | *Prüfende*, *Zweitprüfende*, *Prüfungsausschuss*, *Prüfungsamt* | examiner, second examiner, examination board, examinations office | the persons and bodies who take assessment decisions |
  | *Nachteilsausgleich* | disadvantage compensation | approved accommodations; granted by the examination board, never by the tool or the educator alone |
  | *Täuschung*, *Eigenständigkeitserklärung* | deception (academic misconduct), declaration of independent work | integrity regime; consequences are decided by the examiner and examination board under the ABPO |
  | *Lehrevaluation*, (system) accreditation | course evaluation, accreditation | quality-assurance loop that feeds new editions |

- Values of the ABPO and SPO (grading scale, retake limits, deadlines,
  examination types, workload per credit) are read from the version that applies
  to the learner cohort and cited with version and effective date. Several
  amended versions of the ABPO are in force for different cohorts; never assume
  the latest one. Known reference points for orientation only, always to be
  confirmed against the applicable text: graded performances use the German scale
  1.0–5.0 with intermediate steps of ±0.3 (0.7, 4.3, 4.7 and 5.3 excluded),
  4.0 is the lowest pass grade, and failed examinations other than the thesis may
  be repeated at most twice. The Hochschule Fulda guidance *Prüfen in Zeiten von
  generativer KI* informs the design of AI-resilient assessment but does not
  replace the examiner's announced AI rules.
- **Language of artifacts.** Every learner-facing and educator-facing artifact is
  written in academic English. If the module description sets German as the
  language of instruction or examination, record the discrepancy as a gap for the
  educator; do not translate the artifact into German and do not silently ignore
  the module description.

## Domain terminology

- Use this canonical SDD-to-education mapping in every human-facing educational artifact:

  | Spec Kit / SDD | Educational equivalent |
  |---|---|
  | User Story | Educational Need |
  | Functional Requirements | Implementation Requirements |
  | Edge Cases | Special Cases |
  | Acceptance Criteria | Conformance Criteria |
  | Task | Task |

- An **educational need** is a concise need of a learner, educator, or another participant in the educational process. It states who needs a result or capability, what is needed, and what educational, methodological, or organizational value it provides. It is a source of implementation requirements, but it is neither a task nor a learning outcome. Use `EN1`, `EN2`, ... as traceability identifiers.
- **Implementation requirements** are concrete, verifiable requirements defining what the edition or its artifacts must provide to satisfy educational needs. Identify them as `IR-001`, `IR-002`, ... . Avoid prescribing one implementation method unless an authoritative constraint requires it.
- **Special cases** are atypical, boundary, or exceptional situations that may affect an educational need or implementation requirement and therefore require explicit treatment.
- **Conformance criteria** are concrete, verifiable conditions used to decide whether an edition result or artifact conforms to its educational needs and implementation requirements. Identify them as `CC-001`, `CC-002`, ... and trace them to applicable `EN#` and `IR-###` identifiers. Keep them distinct from learner **assessment criteria**.
- Use the canonical edition-specification chain: **educational need → implementation requirements → special cases → conformance criteria → plan → tasks**.
- An **edition** is a named, coherent body of work to create, update, or modify a module or its artifacts. Its functional equivalents in software specification-driven development are `Epic`, `Feature`, and `Enhancement`.
- A **task** is one independently actionable unit of work within an edition.
- A **version** or **revision** is a concrete, fixed, published state of the module's materials.
- Use **edition**, not **epic**, **feature**, or **enhancement**, for this body of work in educational artifacts and instructions. Retain the software terms only when explaining compatibility with an external tool or schema that uses them literally.
- One edition may address one or more related educational needs. Tasks implement the edition, and a version records a fixed published state. Keep educational needs, learning outcomes, tasks, editions, and versions distinct.

### Three levels of learning outcomes

Always distinguish three levels of learning outcome and never merge them into a single list:

- **Programme Learning Outcomes** (**PLO**) are the qualification objectives (*Qualifikationsziele*) of the degree programme as stated in the SPO, the module handbook or the accreditation documentation, aligned with the HQR. They are normative. Reproduce their codes and wording verbatim. Never renumber, rephrase, extend, shorten, or infer them from existing materials.
- **Module Learning Outcomes** (**MLO**) are the learning outcomes (*Lernergebnisse / Kompetenzziele*) of the module description in the module handbook. They are normative for the module. Reproduce them verbatim; if the module description does not number them, refer to them as `MLO1`, `MLO2`, ... in their order of appearance and record that numbering in the module profile. Determine the PLOs a module supports from the programme's module–objective matrix where one exists; otherwise record the mapping as a gap for the module coordinator rather than inferring it.
- **Detailed Learning Outcomes** (**DLO**) are defined in the edition specification; a stable module-wide list of DLOs and the rules for formulating and tracing them may be kept in the project constitution, which an edition then references. They are the educator's methodological decomposition into verifiable achievements at topic, session, and assessment level. Every DLO must trace to at least one MLO.

Neither an edition, a skill, nor AI may redefine PLOs or MLOs; changing an MLO requires amending the module handbook through the faculty (*Fachbereich*) procedure and is outside the edition. In normative documents — module description, examination announcements — the list of learning outcomes contains MLOs only. In teaching, methodological, and assessment materials, DLOs may serve as working targets provided their link to MLOs is visible. An alignment matrix must carry explicit `DLO → MLO` and, where the programme supplies it, `MLO → PLO` mappings. If the module description is unavailable or in draft, record the gap; never let DLOs stand in for missing MLOs. Coverage claims are made at MLO level.

## Authority and scope

- Treat the statutory and national framework, Hochschule Fulda statutes and guidelines (including the ABPO), the programme regulations (SPO), the module handbook and study plan, and the semester announcements of the examiner and examination board as authoritative in that order. Do not let an engineering artifact or AI output override them.
- Treat `constitution.md` as the durable engineering-methodological layer: authorial pedagogical vision, teaching/learning/assessment principles, academic-integrity and AI-use rules, traceability rules, and permitted variability. It complements but never replaces or restates the module description.
- Treat each `specs/<edition>/` directory as one edition of the module, not as a complete specification of the module.
- Distinguish official module documents, current-semester teaching and learning materials, and forms of the educational process. Do not collapse them into a generic "feature" or "artifact" when the distinction affects authority or review.
- Keep learner submissions, grades, and feedback out of Git and plugin packages unless an explicit, lawful (GDPR and Hessian data-protection law), minimized, access-controlled use case requires otherwise.

## Required context model

For every operation, identify context as `required`, `optional`, or `missing` and classify it as:

1. statutory and institutional (HessHG, ABPO, Hochschule Fulda guidelines);
2. programme (SPO, qualification objectives, module handbook, study plan);
3. module (module description, MLOs, examination and grading scheme, semester announcements);
4. teaching and learning materials;
5. subject-area sources;
6. operational/runtime (activity, topic, learner work, prior feedback, environment);
7. technical (skill/spec versions, prompts, tools, configuration, provenance).

Reference authoritative sources by stable ID, URL, path, version, and effective date where available. Record conflicts and missing sources; never silently invent normative requirements.

### Module profile

For every edition, build or reference a structured **module profile** from authoritative sources. The profile is a technical representation, not a new normative document. Record a concrete value, a stable source reference, or `not applicable` with justification for each applicable characteristic:

- institution (Hochschule Fulda) and faculty (*Fachbereich*); degree programme and degree (e.g. B.Sc., M.Sc., B.A., M.A.); applicable SPO and ABPO versions with effective dates;
- official module title and number/code; module coordinator (*Modulverantwortliche*) and teaching staff; module type (compulsory, compulsory elective, elective); language of instruction and of examination;
- semester of study (*Fachsemester*), frequency of offer (winter/summer semester), duration and explicit number of semesters;
- ECTS credits, workload hours per credit as fixed by the ABPO/SPO, total workload and its split into contact hours (*SWS*) and self-study;
- teaching formats and their hours: lecture (*Vorlesung*), exercise (*Übung*), seminar, laboratory/practical (*Praktikum*), project, tutorial, and other formats established by the faculty;
- PLOs supported (verbatim), MLOs (verbatim), DLOs with their `DLO → MLO` mapping; content; formal and recommended prerequisites and dependencies on other modules;
- assessment: examination (*Prüfungsleistung*) form, scope/duration and whether graded; ungraded coursework (*Studienleistung*) and examination prerequisites (*Prüfungsvorleistung*); grading scale and any announced conversion of points to grades; weight of the module grade in the final grade; retake regime; examiners;
- semester and period of validity, LMS or other digital environment, permitted aids and AI-use rules, disadvantage-compensation procedure, communication channels and recommended literature.

Make the profile semester-sensitive: when workload, teaching formats, examination form, grading scheme, content, or another characteristic differs between semesters of a multi-semester module or between runs, record a separate value for each. Detect contradictions across the SPO, module handbook, semester announcements and methodological materials. Never infer an unknown normative value; obtain it, ask the authorized person (module coordinator, examiner, examination board), mark it missing, or record an accepted gap.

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
- change impact on the module description, materials, assessment, integrations, plugins, and downstream artifacts.

Keep the specification independent of a particular model, prompt, plugin, or tool implementation. Version every reusable skill explicitly. When a Core Skill creates or materially modifies another skill, require a reflective review of its intended purpose, limits, specification conformance, quality, and risk of pedagogical drift.

Hochschule Fulda is an EU deployment. For potentially high-impact AI use (the EU AI Act lists AI systems that evaluate learning outcomes or detect prohibited behaviour during tests as high-risk), also capture the operator role, risk-classification rationale, affected persons, AI-literacy prerequisites, input/data governance, transparency, logging, change control, applicable effective dates, and links to any required impact assessments. Flag these for qualified review; do not make a definitive legal determination without the deployment context.

## Pedagogical and assessment safeguards

- Preserve the educator's academic freedom and authorial pedagogical vision. Treat inferred preferences from prior materials as hypotheses until the educator confirms them.
- Separate reusable method behavior (how to teach, organize learning, assess, and give feedback) from subject-area behavior (what to teach or check). Put case-specific differences in context unless behavior genuinely differs.
- Require traceable alignment from PLO through MLO and DLO to activities, assessment methods, and criteria. Keep the outcome levels distinct at every step; a chain that starts at a DLO without naming its MLO is incomplete.
- For assessment/review, use approved outcomes, task conditions, methodology, and criteria. Separate evidence, criterion-level analysis, ambiguity, and recommendation from the educator's final decision.
- Apply assessment requirements at three distinct levels: formal requirements from the ABPO, SPO, module description and the examiner's semester announcements; methodological requirements from approved task guidance and criteria; and case-specific operational evidence. Never promote an example, prior grade, or inferred convention into a formal criterion.
- Require an assessment/review output to identify the evidence examined, criterion-level findings, uncertainty or missing evidence, recommendation/status, cited sources and versions, and the human decision still required. Check equivalent evidence consistently across repeated uses and account for approved accommodations through authorized context.
- Treat ambiguity or insufficient evidence as a valid result. Escalate conflicts, suspected integrity violations, accommodations, exceptional cases, and consequential decisions.
- Default routine preparatory work to human-on-the-loop oversight when risk permits. Require a meaningful human-in-the-loop decision for final grading or another direct, substantial effect on a learner: under the ABPO, grades are awarded by the examiner, and decisions on deception and disadvantage compensation belong to the examiner and the examination board.
- Express learner grades only on the scale of the applicable ABPO. Where a rubric uses points, the conversion of points to grades is the one the examiner announced; never invent thresholds.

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

### A single requirements checklist

Every edition MUST have exactly one cumulative requirements checklist at `specs/<edition>/checklists/requirements.md`. Refinements of the module profile, sources, artifact readiness, assessment, privacy, provenance and other requirements MUST extend or refine this file and MUST NOT create parallel checklists such as `release-readiness.md`, `quality.md` or separate gate files. Before adding an item, check whether its content is already covered by an existing item; duplicates are merged into one stronger item with traceability preserved.

The verification state is determined solely by the checked and unchecked items of `requirements.md`. Gate labels A/B, separate readiness levels and additional names for the check MUST NOT be introduced. The educator uses this same file for the final decision on the edition's readiness.

`requirements.md` has two sections in which the `[X]` mark means different things, and they must not be mixed. The section **"Requirement quality"** contains items on the completeness, unambiguity and verifiability of the requirements themselves; it is maintained by `/edu-spec:checklist`, and `[X]` there means that the requirement is properly formulated, not that an artifact satisfies it. The section **"Result conformance"** contains items on the conformance of the actual artifacts to the `CC-###` criteria and readiness; `[X]` there is permitted only with specific evidence and, where required, a recorded educator decision; it is maintained by `/edu-spec:develop-*` and `/edu-spec:complete`. Progress to planning and development depends on the "Requirement quality" section; the decision on edition readiness depends on both sections.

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
