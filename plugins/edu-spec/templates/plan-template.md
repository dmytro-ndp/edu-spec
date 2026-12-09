# Module Edition Plan: [EDITION]

> The plan is written in academic English. German is used only for the verbatim
> titles and quotations of German legal and institutional instruments.

**Edition**: `[###-edition-name]` | **Date**: [DATE] | **Specification**: [link]

**Input**: edition specification from `/specs/[###-edition-name]/specification.md`

**Note**: This template is filled in by the `/edu-spec:plan` command; the execution workflow is defined in that skill.

## Summary

[Educational needs of the edition, the main expected result and the chosen means of achieving it — from the specification and research.md]

## Technical Context

<!--
  Fill in only what concerns the edition. Mark unknowns NEEDS CLARIFICATION;
  do not guess normative values — refer to the module profile.
-->

**Edition artifacts**: [list with the type from the routing profile: course-document / lecture / guided-activity / assignment / assessment / learning-resource / assessment-tooling]

**Systems of record**: [where each artifact is stored: office suite, LMS, repository; stable IDs or paths]

**Formats**: [document, presentation, spreadsheet, Markdown, LMS resource — as a means of storage, not a readiness criterion]

**Tools and access routes**: [office-suite CLI, LMS MCP service, local scripts — per the module constitution; or NEEDS CLARIFICATION]

**Verification**: [how each artifact type is verified: rendering, source check, alignment matrix, read-back of external state after writing]

**Constraints**: [ECTS workload, session duration, deadlines, accessibility, source licences, approval boundaries]

**Software component** *(only if the edition contains code or a course plugin)*: [language and version, dependencies, tests, target environment; otherwise "not applicable"]

## Educational Lifecycle Context

**Lifecycle operation**: [develop / deliver / monitor / review / update]

**Authoritative inputs**: [IDs, paths/URLs, versions, effective dates]

**Outputs and authoritative systems**: [artifact -> system of record]

**Routing**: [Artifact type -> Executor (`/edu-spec:develop-*`) -> system of record -> tool -> evidence -> decision role]

**Alignment impact**: [PLOs and MLOs as inherited context; the edition's DLOs with the DLO -> MLO mapping; affected activities and assessment]

**AI and oversight profile**: [integration depth, risk rationale, oversight mode/decision point/escalation]

**Data boundaries**: [learner/personal data, least-privilege access, retention, prohibited copies]

**Change classification**: [context/material only / reusable behavior / intended purpose or risk / mixed]

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

[Gates determined based on the constitution file. If the educator accepted planning without a constitution, record that decision and the resulting gap here.]

Also gate on: no conflict with the module description, the SPO or the ABPO; complete source traceability; preserved authorial pedagogical vision; aligned outcomes/activities/assessment; proportionate human oversight; academic-integrity, privacy, and provenance requirements; external systems accessed only through the route defined by the constitution, or a documented constitution-compliant exception; every planned verification is explicitly required by a task or active skill, otherwise separately authorized by the user.

## Project Structure

### Documentation (this edition)

```text
specs/[###-edition-name]/
├── specification.md     # /edu-spec:specify
├── checklists/
│   └── requirements.md  # single checklist: "Requirement quality" and "Result conformance"
├── plan.md              # this file (/edu-spec:plan)
├── research.md          # Phase 0 output: sources, context and policy decisions
├── quickstart.md        # Phase 1 output: how to verify the edition end to end (if applicable)
├── data-model.md        # Phase 1 output, only when a persistent data model is involved
├── contracts/           # Phase 1 output, only when controlled interfaces are involved
├── context/             # source inventory, profile, data boundaries
├── matrices/            # alignment: PLO -> MLO -> DLO -> activity -> assessment -> evidence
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
