# edu-spec

**Edu.Spec is [GitHub Spec Kit](https://github.com/github/spec-kit) adapted for
educational purposes.** Spec Kit establishes a specification-driven approach to
software development: the specification comes first, followed by the plan, the
tasks, and the implementation. Edu.Spec transfers this approach to the lifecycle
of a module (*Modul*) of a degree programme, so that the module description, the
course syllabus, lectures, exercises, assessment instruments, and learning
resources are developed and maintained in the same manner.

The plugin is bound to the German higher-education system as practised at
**Hochschule Fulda – University of Applied Sciences** (Hesse): the module
handbook (*Modulhandbuch*) defines the formal identity of the module, the
General Examination Regulations of Hochschule Fulda (ABPO) and the programme's
examination regulations (SPO) govern examinations and grading on the German scale
1.0–5.0, and workload is expressed in ECTS credits. All artifacts are written in
academic English.

Both the object of work and the quality criteria are shifted accordingly. Code is
replaced by learning artifacts, and tests are replaced by traceability to
authoritative sources, pedagogical alignment, academic integrity, transparency
of AI use, and mandatory educator decision points.

The conceptual foundation is *Specification-Driven AI Integration for Educational
Component Lifecycle*.

The project is distributed as the Claude Code plugin marketplace **`dmytro-ndp`**.

## Central Thesis

The approach **does not alter the normative structure of the educational
process**, nor does it introduce a new normative cycle. Rather, it overlays AI
tooling on the normatively determined processes of developing, delivering,
monitoring, and updating the degree programme and the module documents derived
from it — processes governed by the Hessian Higher Education Act (HessHG), the
accreditation framework, and the statutes of Hochschule Fulda.

The managed framework — specifications, skills, versions, context, and
traceability — is employed **by the educator themselves** for the authorial
design and further development of the module. Git, Spec Kit, the plugins,
and the AI agent constitute an instrumental environment **and are not a subject
of educational activity**.

There is no monolithic document entitled "module specification". The formal
identity of the module is defined by its **module description** in the module
handbook; flexible governing principles are recorded in `constitution.md`; and
individual substantial pieces of work are described by the specifications in
`specs/`.

## Canonical Terminology Mapping

Software engineering terms have been adapted to educational activity. This is
not a mere translation but a domain convention: it distinguishes the need of a
participant in the educational process, a coherent body of work that changes the
module, individual tasks, and a recorded state.

| SDD / Spec Kit term | Domain term | Meaning |
|---|---|---|
| User Story | **Educational Need** | the need of a learner, an educator, or another participant: who requires a result, which result precisely, and what educational, methodological, or organisational value it carries. It is neither a task nor a learning outcome |
| Functional Requirements | **Implementation Requirements** | verifiable requirements that must be satisfied as a result of the edition |
| Edge Cases | **Special Cases** | atypical, boundary, or exceptional situations that must be explicitly taken into account |
| Acceptance Criteria | **Conformance Criteria** | conditions under which the conformance of the result to the needs and requirements is determined |
| Epic / Feature | **Edition** | a named, coherent body of work that creates, updates, or modifies the module or its artifacts; one edition corresponds to one `specs/NNN-<short-name>/` directory |
| Task | **Task** | a unit of work within an edition, elaborated in `tasks.md` |
| Version / Revision | **Version** | a recorded, published state of the module's materials; several editions may be included in a single version |

The canonical specification chain is as follows:

```
educational need → implementation requirements → special cases
    → conformance criteria → plan → tasks
```

**Conformance criteria ≠ assessment criteria.** The former concern the result of
an edition, whereas the latter concern the learning outcomes attained by
learners. The two terms are deliberately kept distinct.

## Three Levels of Learning Outcomes

| Level | Where it is defined | Role |
|---|---|---|
| **PLO** (Programme Learning Outcomes) | the qualification objectives (*Qualifikationsziele*) of the degree programme in the SPO, module handbook or accreditation documents, aligned with the HQR | inherited authoritative context; **not redefined** within an edition |
| **MLO** (Module Learning Outcomes) | the learning outcomes of the module description in the module handbook | normative for the module; quoted verbatim; changing them requires the faculty's procedure for amending the module handbook, which lies outside an edition |
| **DLO** (Detailed Learning Outcomes) | the edition specification; a stable list for the module may be maintained in `constitution.md` | operationalise the MLOs for specific content, activities, and assessment; sufficiently concrete to serve as a basis for artifact design |

A single MLO may be elaborated into several DLOs, and each DLO is linked to at
least one MLO; the `MLO → PLO` mapping is taken from the programme where it
exists. **Coverage claims are formulated at the MLO level**: coverage of DLOs
proves nothing in itself until the mapping has been demonstrated. A DLO may
neither covertly create a new module outcome nor contradict the module
description.

```
degree programme → PLO → module description → MLO → DLO → content and activities
    → assignments and assessment instruments → evidence of attainment → review
```

## Module Profile

The mandatory programme context of every edition is the **module profile**: a
structured representation of the characteristics derived from statutory,
institutional (ABPO), programme (SPO, module handbook, study plan), and semester
(examination announcements) sources — among them the module number, ECTS credits
and workload, teaching formats and SWS, language, the examination
(*Prüfungsleistung*), coursework (*Studienleistung*) and examination
prerequisites (*Prüfungsvorleistung*), the grading scale and the examiner's
points-to-grade conversion.

The profile is **semester-sensitive**: where the examination form, the grading
scheme, the teaching formats, or the workload differ between semesters or runs,
they are recorded separately for each.

The profile **is not a new normative document** and does not replace the SPO,
the module handbook, or the examination announcements. It need not be reproduced
in full in every specification — stable references are permitted — but all
relevant characteristics must be unambiguously defined at the time of execution.
Several versions of the ABPO and SPO may be in force for different cohorts; the
profile names the one that applies. **The AI does not fill in unknown or
contradictory characteristics with assumptions.**

## Skills Model

| Level | Purpose |
|---|---|
| **Core skills** | the infrastructure level: working with specifications and context — analysis, consistency checking, traceability, change-impact analysis, and the creation of applied skills. They contain no subject-matter content |
| **Methodological** | "how to teach, organise learning, and assess" |
| **Subject-matter** | "what to teach": objects of study, theoretical content, methods, tools, typical errors, indicators of correctness |
| **Applied (combined)** | combine the methodological and subject-matter components for a specific operation — for example, the review of a practical assignment |

### Edition Lifecycle

```
principles → specify → clarify → checklist → plan → tasks → analyze → develop → complete
```

The skill names describe the work of the educator rather than the software
development process. Their correspondence to Spec Kit commands is as follows:

| Edu.Spec skill | Spec Kit command | Function |
|---|---|---|
| `principles` | `constitution` | the stable principles of the module in `constitution.md`; does not replace the module description |
| `specify` | `specify` | the edition specification in `specs/NNN-<name>/specification.md` |
| `clarify` | `clarify` | refinement of the specification through questions to the educator |
| `checklist` | `checklist` | quality review of the requirements in `checklists/requirements.md` |
| `plan` | `plan` | how the edition will be carried out: artifacts, systems of record, educator decision points |
| `tasks` | `tasks` | tasks ordered by their dependencies |
| `analyze` | `analyze` | consistency of the specification, plan, and tasks, including the alignment of outcomes, activities, and assessment |
| `develop` | `implement` | development of artifacts through specialisations |
| `complete` | `converge` | reconciliation of the produced work against the specification and appending of outstanding tasks |

`implement` was deliberately renamed `develop`: in normative usage, the
"implementation" of a module denotes its delivery (teaching),
whereas these skills perform the **development** of artifacts. The Spec Kit
command `taskstoissues` has not been carried over: `tasks.md` remains the sole
record of the tasks of an edition.

### Development: An Orchestrator and Six Specialisations

`/edu-spec:develop` is an **orchestrator**: it determines the artifact type for
each task in `tasks.md` and delegates its execution to the appropriate
specialisation. If a task combines several artifact types or lacks an
unambiguous executor, this constitutes a **decomposition defect**, and
`tasks.md` must be refined before execution.

| Specialisation | Artifact class | Key distinction in requirements |
|---|---|---|
| `develop-course-document` | normative module document: module description, course syllabus, examination announcement | precedence of authoritative sources (ABPO, SPO, module handbook), the module handbook's field structure, approval boundaries of the faculty and the examiner, verbatim MLOs |
| `develop-lecture` | lecture | coherent narrative, fit to the allotted duration, speaker notes, anchoring of claims and visuals to sources |
| `develop-guided-activity` | guided class session | a shared framework with a mandatory mode: exercise, seminar, or laboratory |
| `develop-assignment` | learning assignment | complete learner-facing instructions, deliverables, integrity; for variant-based assignments, solvability and comparability |
| `develop-assessment` | assessment instrument | blueprint, validity, fairness, DLO coverage traced to MLOs, separation of instruments from answer keys, the German grade scale and the examiner's announced conversion |
| `develop-study-aid` | learning resource | accuracy, navigability, accessibility, traceability to sources, licensing and attribution |

A new specialisation is created **only** when a class of artifacts emerges whose
readiness criteria differ substantially and cannot be expressed through the mode
or context of an existing specialisation. A specialisation is not bound to a
file format: DOCX, Google Slides, Markdown, or an LMS resource determines the
storage method, not the pedagogical criteria.

> **Current completeness.** The plugin contains all six specialisations. Their
> institution-specific content is the frame of Hochschule Fulda (ABPO, SPO,
> module handbook); content tied to a single module belongs in the course plugin
> (see [scope of applicability](#scope-of-applicability)).

## Types of Context

Context is **the role of a source in a particular operation**, not a class of
entities. The same document may be the output of one skill and the input context
of another.

| Type | Examples |
|---|---|
| Normative and legal | HessHG, the accreditation framework and the HQR, the Hochschule Fulda ABPO and guidelines (including the guidance on generative AI), rules of good scientific practice, GDPR |
| Programme | the SPO, the qualification objectives (PLOs), the module handbook, the study plan, module–objective matrices |
| Module | the module description, MLOs and DLOs, the examination announcement, the grading scheme and its conversion, the course syllabus |
| Teaching and methodological | lecture notes, presentations, exercise sheets, laboratory guides, assignments, assessment materials |
| Subject-matter | scholarly and professional sources, industry standards, technologies, tools |
| Operational | the class type, the current topic, the learner's work, prior feedback, the available environment |
| Technical | skill versions, specifications, AI tooling configuration, provenance information |

## Plugins

| Plugin | Contents | Details |
|---|---|---|
| `edu-spec` | 15 skills covering the lifecycle of a module at Hochschule Fulda | [Plugin README](plugins/edu-spec/README.md) |

```bash
claude plugin marketplace add git@github.com:dmytro-ndp/edu-spec.git
claude plugin install edu-spec@dmytro-ndp
```

The plugin is self-contained: templates and scripts are bundled, and the
`specify` CLI is not required. The contract with the course repository is
described in the [plugin README](plugins/edu-spec/README.md).

## Principles Governing Skill Behaviour

- **Normative primacy.** Specifications neither create independent normative
  requirements nor form a tier of the normative hierarchy; they are a managed
  projection of decisions.
- **Academic freedom.** The author's methodological vision is recorded
  explicitly; conclusions inferred from earlier materials are **proposals** that
  require confirmation.
- **Integration rather than substitution.** The AI does not replace the educator
  in decisions concerning content, methods, and assessment.
- **Proportionate human oversight.** A skill's report does not constitute
  approval.
- **Alignment** of outcomes, teaching, and assessment is a cross-cutting check.
- **Integrity and AI transparency.** An artifact with a title page carries, at
  the bottom of its first page, the statement "Prepared with the assistance of
  {AI}; content reviewed and edited by the author." The name is
  determined from the **actual** execution of the current edition; it is
  neither invented nor inherited from a previous version.
- **Change traceability.** A substantial change proceeds flow-forward, as a new
  edition, rather than by rewriting the historical intent of a completed one.
- **Learner data is runtime context.** Learners' submissions, personal data,
  credentials, and grades are never committed to the repository or included in
  the plugin package (GDPR).
- **Grades belong to the examiner.** Review tools report points and, only through
  the conversion table the examiner announced, a proposed grade on the German
  scale; decisions on grades, deception, and disadvantage compensation are taken
  by the examiner and the examination board under the ABPO.

## Scope of Applicability

The plugin carries the institution-wide frame of Hochschule Fulda — the ABPO, the
structure of SPOs and module handbooks, the German grade scale, and the
university's guidance on generative AI — but no details specific to a single
module. Everything that is module-specific — the module description itself, the
examiner's grading scheme and conversion table, the rubrics, and tools for
reviewing student work in a particular module — belongs in the plugin of the
corresponding course.

The recommended topology is **one course — one repository — one repo-scoped
marketplace**, with a shared core in a separate repository. The present
repository is that core.

## Provenance

These skills previously resided in the repository of the "Databases" course
under the name `edu-speckit-*` and depended on the `specify` CLI. They were
originally written for the Ukrainian higher-education system and have since been
translated into academic English and rebound to the German system as practised
at Hochschule Fulda (version 2.0.0). Both
dependencies have since been removed: the namespace is now `edu-spec:*`, and the
templates and scripts are bundled with the plugin.

The skills were subsequently given education-oriented names (see [Edition
Lifecycle](#edition-lifecycle)), and the specification file received the full
name `specification.md`. Editions created earlier with `spec.md` continue to
work without migration, as the plugin recognises the legacy file.
