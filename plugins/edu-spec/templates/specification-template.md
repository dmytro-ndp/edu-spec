# Module Edition Specification: [EDITION NAME]

> The specification is written in academic English. German is used only for the verbatim titles and quotations of German legal and institutional instruments (e.g. *Modulhandbuch*, *Prüfungsordnung*), official names, and machine-readable keys.

**Edition**: `[###-edition-name]`
**Created**: [DATE]
**Status**: Draft
**Input description**: "$ARGUMENTS"
**Lifecycle operation**: [development / delivery / monitoring / review / update]
**Module**: [title, module number, degree programme and degree, Fachbereich]
**Authoritative sources**: [module description in the module handbook, SPO and ABPO (versions and effective dates), study plan, semester announcements, Hochschule Fulda guidelines]
**Outputs and systems of record**: [document/material/skill/integration → authoritative system]

> One edition may cover one or more educational needs. An educational need is neither a task nor a learning outcome. An edition does not replace the module description and does not specify the module as a whole.

## Educational Needs *(mandatory)*

<!--
  An Educational Need briefly states:
  1) for whom — a learner, an educator or another participant in the educational process;
  2) what is needed — the desired result or capability;
  3) why — the educational, methodological or organisational value.

  Use EN1, EN2, ... . Order the needs by priority. Every need must have an
  independent means of verification. An educational need is a source of
  implementation requirements but does not replace them and does not contain CC
  criteria directly.
-->

### Educational Need EN1 — [short title] (Priority: P1)

**Participant**: [learner / educator / other authorised role]

**Need**: [which result or capability is needed]

**Value**: [educational, methodological or organisational value]

**Why this priority**: [justification]

**Independent verification**: [how to verify that EN1 is satisfied on its own]

**Verifiable examples of the need**:

1. **Given** [initial state], **when** [action or check], **then** [expected result].
2. **Given** [initial state], **when** [action or check], **then** [expected result].

---

### Educational Need EN2 — [short title] (Priority: P2)

**Participant**: [participant in the educational process]

**Need**: [desired result or capability]

**Value**: [educational, methodological or organisational value]

**Why this priority**: [justification]

**Independent verification**: [means of verification]

**Verifiable examples of the need**:

1. **Given** [initial state], **when** [action or check], **then** [expected result].

---

[Add further educational needs EN3, EN4, ... as necessary]

## Requirements *(mandatory)*

### Context and traceability *(mandatory)*

- **Required context**: [sources without which the work cannot be completed]
- **Optional context**: [sources that improve the result]
- **Missing or contradictory context**: [gap, owner, means of resolution/escalation]
- **Traceability chain**: [educational need EN → requirement IR → special case → conformance criterion CC → plan → task → evidence]
- **Affected artifacts**: [ID, location, dependencies and system of record]

### Implementation Requirements

- **IR-001**: The edition MUST [specific verifiable result].
- **IR-002**: The artifact MUST [specific property or alignment].
- **IR-003**: The authorised role MUST [decision or check].

### Special Cases

- [Conflict between authoritative sources or a boundary of authority]
- [Unavailability of an environment or artifact]
- [Exception, ambiguity or insufficient evidence]

### Conformance Criteria

> The `CC-###` criteria determine whether the result of the edition satisfies the educational needs and the `IR-###` requirements. They are not criteria for assessing learners' achievement.

- **CC-001** `[EN1, IR-001]`: [verifiable condition for the conformance of the edition's result].
- **CC-002** `[EN2, IR-002]`: [verifiable condition for the conformance of an artifact].

### Pedagogical, AI and governance requirements

- **Learning alignment**: [PLO → MLO → DLO and the alignment of teaching, learning and assessment]
- **Assessment frame**: [examination (*Prüfungsleistung*), coursework (*Studienleistung*), examination prerequisites, grading scale and conversion as fixed by the ABPO, SPO and module description]
- **Authorial methodological vision**: [principles and decisions reserved for the educator]
- **Academic integrity and AI use**: [permitted, prohibited, declaration (*Eigenständigkeitserklärung*)]
- **Depth of AI integration**: [minimal / assistive / context-adaptive / formalised-deep, with justification]
- **Human oversight**: [mode, responsible role, decision point, override, escalation]
- **Data governance**: [minimisation under the GDPR, access, retention, prohibited copies]
- **Provenance**: [sources, versions, configuration, result and review decision]

### Key Entities *(if applicable)*

- **[Entity]**: [meaning, main attributes and relationships, without implementation detail]

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: [share of educational needs with complete criteria and traceability]
- **SC-002**: [share of learning outcomes linked to an activity, assessment and evidence]
- **SC-003**: [completeness and consistency of the affected artifacts]
- **SC-004**: [result of the human and external review]

## Assumptions

- [A justified assumption that creates no normative requirement]
- [Dependency on a source, environment or decision]

## Out of Scope and Reserved Decisions

- [What the edition does not change]
- [Decisions of the educator, examiner or another authorised role]
