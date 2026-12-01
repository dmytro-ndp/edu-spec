# edu-spec

**Edu.Spec is [GitHub Spec Kit](https://github.com/github/spec-kit) adapted for
educational purposes.** Spec Kit establishes a specification-driven approach to
software development: the specification comes first, followed by the plan, the
tasks, and the implementation. Edu.Spec transfers this approach to the lifecycle
of an educational component, so that the syllabus, lectures, practical
assignments, assessment instruments, and learning resources are developed and
maintained in the same manner.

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
tooling on the normatively determined processes of developing, implementing,
monitoring, and updating the educational programme and the documents of the
component derived from it.

The managed framework — specifications, skills, versions, context, and
traceability — is employed **by the educator themselves** for the authorial
design and further development of the component. Git, Spec Kit, the plugins,
and the AI agent constitute an instrumental environment **and are not a subject
of educational activity**.

There is no monolithic document entitled "educational component specification".
The formal identity of the course is defined by the **syllabus**; flexible
governing principles are recorded in `constitution.md`; and individual
substantial pieces of work are described by the specifications in `specs/`.

## Canonical Terminology Mapping

Software engineering terms have been adapted to educational activity. This is
not a mere translation but a domain convention: it distinguishes the need of a
participant in the educational process, a coherent body of work that changes the
component, individual tasks, and a recorded state.

| SDD / Spec Kit term | Domain term | Meaning |
|---|---|---|
| User Story | **Educational Need** | the need of a learner, an educator, or another participant: who requires a result, which result precisely, and what educational, methodological, or organisational value it carries. It is neither a task nor a learning outcome |
| Functional Requirements | **Implementation Requirements** | verifiable requirements that must be satisfied as a result of the edition |
| Edge Cases | **Special Cases** | atypical, boundary, or exceptional situations that must be explicitly taken into account |
| Acceptance Criteria | **Conformance Criteria** | conditions under which the conformance of the result to the needs and requirements is determined |
| Epic / Feature | **Edition** | a named, coherent body of work that creates, updates, or modifies the component or its artifacts; one edition corresponds to one `specs/NNN-<short-name>/` directory |
| Task | **Task** | a unit of work within an edition, elaborated in `tasks.md` |
| Version / Revision | **Version** | a recorded, published state of the component; several editions may be included in a single version |

The canonical specification chain is as follows:

```
educational need → implementation requirements → special cases
    → conformance criteria → plan → tasks
```

**Conformance criteria ≠ assessment criteria.** The former concern the result of
an edition, whereas the latter concern the learning outcomes attained by
learners. The two terms are deliberately kept distinct.

## Two Levels of Learning Outcomes

| Level | Where it is defined | Role |
|---|---|---|
| **PLO** (Programme Learning Outcomes) | the educational programme of the specialty | inherited authoritative context; PLOs are **not redefined** within an edition — the edition determines which of them the component supports and how this is traced |
| **DLO** (Detailed Component Learning Outcomes) | the edition specification; a stable list for the component may be maintained in `constitution.md` | operationalise the related PLOs for specific content, activities, and assessment; they are sufficiently concrete to serve as a basis for artifact design |

A single PLO may be elaborated into several DLOs, and each DLO is linked to at
least one PLO. **Coverage claims are formulated at the PLO level**: coverage of
DLOs proves nothing in itself until the mapping has been demonstrated. A DLO may
neither covertly create a new programme outcome nor contradict the programme.

```
educational programme → PLO → DLO → content and activities
    → assignments and assessment instruments → evidence of attainment → review
```

## Educational Component Profile

The mandatory programme context of every edition is the **Educational Component
Profile**: a structured representation of the characteristics derived from
normative, programme-level, organisational, and local authoritative sources.

The profile is **semester-sensitive**: where the form of assessment, the
distribution of points, the class types, or the workload differ between
semesters, they are recorded separately for each semester.

The profile **is not a new normative document** and does not replace the
educational programme, the curriculum, the course work programme, or the
syllabus. It need not be reproduced in full in every specification — stable
references are permitted — but all relevant characteristics must be
unambiguously defined at the time of execution. **The AI does not fill in
unknown or contradictory characteristics with assumptions.**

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
| `principles` | `constitution` | the stable principles of the component in `constitution.md`; does not replace the syllabus |
| `specify` | `specify` | the edition specification in `specs/NNN-<name>/specification.md` |
| `clarify` | `clarify` | refinement of the specification through questions to the educator |
| `checklist` | `checklist` | quality review of the requirements in `checklists/requirements.md` |
| `plan` | `plan` | how the edition will be carried out: artifacts, systems of record, educator decision points |
| `tasks` | `tasks` | tasks ordered by their dependencies |
| `analyze` | `analyze` | consistency of the specification, plan, and tasks, including the alignment of outcomes, activities, and assessment |
| `develop` | `implement` | development of artifacts through specialisations |
| `complete` | `converge` | reconciliation of the produced work against the specification and appending of outstanding tasks |

`implement` was deliberately renamed `develop`: in normative usage, the
"implementation of an educational component" denotes its delivery (teaching),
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
| `develop-course-document` | normative document of the component | precedence of authoritative sources, institutionally prescribed structure, approval boundaries, distinction between PLOs and DLOs |
| `develop-lecture` | lecture | coherent narrative, fit to the allotted duration, speaker notes, anchoring of claims and visuals to sources |
| `develop-guided-activity` | guided class session | a shared framework with a mandatory mode: practical, seminar, or laboratory |
| `develop-assignment` | learning assignment | complete learner-facing instructions, deliverables, integrity; for variant-based assignments, solvability and comparability |
| `develop-assessment` | assessment instrument | blueprint, validity, fairness, DLO coverage traced to PLOs, separation of instruments from answer keys |
| `develop-study-aid` | learning resource | accuracy, navigability, accessibility, traceability to sources, licensing and attribution |

A new specialisation is created **only** when a class of artifacts emerges whose
readiness criteria differ substantially and cannot be expressed through the mode
or context of an existing specialisation. A specialisation is not bound to a
file format: DOCX, Google Slides, Markdown, or an LMS resource determines the
storage method, not the pedagogical criteria.

> **Current completeness.** The plugin contains all six specialisations;
> however, `develop-course-document` and `develop-guided-activity` still
> contain institution-specific content (the syllabus template and the section
> structure of the methodological guidelines of ЧДБК, Cherkasy State Business
> College). According to the [scope of applicability](#scope-of-applicability),
> such content belongs in the course plugin; generalising these specialisations
> is a separate undertaking.

## Types of Context

Context is **the role of a source in a particular operation**, not a class of
entities. The same document may be the output of one skill and the input context
of another.

| Type | Examples |
|---|---|
| Normative and legal | laws, educational standards, professional standards, local regulations, academic integrity requirements |
| Programme | the educational programme, competences, PLOs, the curriculum, alignment matrices |
| Component | the course work programme, the syllabus, DLOs, the assessment system and criteria |
| Teaching and methodological | lecture notes, presentations, methodological guidelines, assignments, assessment materials |
| Subject-matter | scholarly and professional sources, industry standards, technologies, tools |
| Operational | the class type, the current topic, the learner's work, prior feedback, the available environment |
| Technical | skill versions, specifications, AI tooling configuration, provenance information |

## Plugins

| Plugin | Contents | Details |
|---|---|---|
| `edu-spec` | 15 skills covering the lifecycle of an educational component | [Plugin README](plugins/edu-spec/README.md) |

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
  the bottom of its first page, the statement "Підготовлено за допомогою {AI};
  зміст перевірено й відредаговано автором" ("Prepared with the assistance of
  {AI}; the content has been reviewed and edited by the author"). The name is
  determined from the **actual** execution of the current edition; it is
  neither invented nor inherited from a previous version.
- **Change traceability.** A substantial change proceeds flow-forward, as a new
  edition, rather than by rewriting the historical intent of a completed one.
- **Learner data is runtime context.** Learners' submissions, personal data,
  credentials, and grades are never committed to the repository or included in
  the plugin package.

## Scope of Applicability

The plugin is generalised and contains no details specific to any educational
institution. Everything that is institution-specific — the syllabus template,
the section structure of methodological guidelines, a particular college's
assessment criteria, and tools for reviewing student work in a particular
course — belongs in the plugin of the corresponding course.

The recommended topology is **one course — one repository — one repo-scoped
marketplace**, with a shared core in a separate repository. The present
repository is that core.

## Provenance

These skills previously resided in the repository of the "Databases" course
under the name `edu-speckit-*` and depended on the `specify` CLI. Both
dependencies have since been removed: the namespace is now `edu-spec:*`, and the
templates and scripts are bundled with the plugin.

The skills were subsequently given education-oriented names (see [Edition
Lifecycle](#edition-lifecycle)), and the specification file received the full
name `specification.md`. Editions created earlier with `spec.md` continue to
work without migration, as the plugin recognises the legacy file.
