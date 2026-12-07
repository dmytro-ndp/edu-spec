---
description: "Task template for a module edition"
---

# Module Edition Tasks: [EDITION NAME]

> The document is written in academic English. German is used only for the verbatim titles and quotations of German legal and institutional instruments.

**Input**: documents from `/specs/[###-edition-name]/`
**Prerequisites**: `plan.md`, `specification.md`, and where present `research.md`, `quickstart.md` and other design material
**Organisation**: tasks are grouped by educational need `EN#`, so that each need can be implemented and verified independently.

## Mandatory lifecycle coverage

Create specific tasks for: checking the required context; traceability of sources, educational needs and learning outcomes; authoring or updating the artifact in its system of record; checking alignment and quality; educator decisions; synchronising dependencies; provenance and `artifacts/registry.yaml`; verifying the external state. For external systems (office suite, LMS) tasks MUST name the access route set by the module constitution (for example, an office-suite CLI or an MCP service) or record a permitted exception and its justification. Every check MUST be named explicitly in a task or required by an active skill; an additional check may be performed only after the user's separate explicit consent. Never store credentials, student submissions or grades in Git.

## Format: `[ID] [P?] [EN#?] [Routing?] Description with exact path`

- `[P]` — the task can run in parallel in another file without depending on unfinished work.
- `[EN1]`, `[EN2]`, ... — the educational need from `specification.md`; the label is mandatory only in the need phases.
- Routing — `Artifact type: <type>; Executor: /edu-spec:develop-<specialisation>` — is mandatory for every task that creates, changes or substantively checks an educational artifact; the type and executor come from the routing profile. Tasks without an artifact (context registration, educator decision, registry, provenance) do not carry it.
- Every task starts with `- [ ]`, has a sequential `T###` and an exact file path or the stable ID of an external artifact.

Examples:

- [ ] T001 Register the required sources in `specs/001-edition/context/source-inventory.md`
- [ ] T002 [P] [EN1] `Artifact type: guided-activity; Executor: /edu-spec:develop-guided-activity` — prepare draft exercise guidance in `specs/001-edition/drafts/guidance.md`
- [ ] T003 [EN1] Record the educator's decision in `specs/001-edition/reviews/guidance-approval.md`

## Phase 1. Setup

**Goal**: create the edition structure and register the context.

- [ ] TXXX Create the working structure in `specs/[###-edition-name]/`
- [ ] TXXX [P] Register sources, versions, gaps and owners in `specs/[###-edition-name]/context/source-inventory.md`
- [ ] TXXX [P] Register the affected artifacts and dependencies in `artifacts/registry.yaml`

## Phase 2. Foundational prerequisites

**Goal**: settle shared blocking decisions before the educational needs are implemented.

- [ ] TXXX Check the programme and module context (SPO, ABPO, module handbook, semester announcements) in `specs/[###-edition-name]/context/authority-review.md`
- [ ] TXXX [P] Create the traceability matrix in `specs/[###-edition-name]/matrices/alignment.md`
- [ ] TXXX Record the educator's foundational decision in `specs/[###-edition-name]/reviews/foundation-decision.md`

## Phase 3. Educational Need EN1 — [TITLE] (Priority: P1) 🎯 MVP

**Participant and value**: [for whom, what is needed and why]
**Independent verification**: [how to show that EN1 is satisfied]

- [ ] TXXX [P] [EN1] `Artifact type: [type]; Executor: /edu-spec:develop-[specialisation]` — prepare the draft artifact in `specs/[###-edition-name]/drafts/[artifact].md`
- [ ] TXXX [EN1] Check the conformance criteria in `specs/[###-edition-name]/reviews/[artifact]-review.md`
- [ ] TXXX [EN1] Record the educator's decision in `specs/[###-edition-name]/reviews/[artifact]-approval.md`
- [ ] TXXX [EN1] After explicit consent, update the external artifact `[STABLE-ID]` and the log `specs/[###-edition-name]/provenance/external-writes.md`
- [ ] TXXX [EN1] Verify the external state and update `artifacts/registry.yaml`

## Phase 4. Educational Need EN2 — [TITLE] (Priority: P2)

**Participant and value**: [for whom, what is needed and why]
**Independent verification**: [how to show that EN2 is satisfied]

- [ ] TXXX [P] [EN2] `Artifact type: [type]; Executor: /edu-spec:develop-[specialisation]` — prepare the draft in `specs/[###-edition-name]/drafts/[artifact].md`
- [ ] TXXX [EN2] Carry out the review and record the result in `specs/[###-edition-name]/reviews/[artifact]-review.md`
- [ ] TXXX [EN2] Record the human decision and the external state in `specs/[###-edition-name]/reviews/[artifact]-approval.md` and `artifacts/registry.yaml`

[Add a separate phase for each further educational need EN3, EN4, ...]

## Final phase. Cross-cutting quality and governance

- [ ] TXXX [P] Run the verification in `specs/[###-edition-name]/quickstart.md` if the plan provides one
- [ ] TXXX Check the alignment of needs, outcomes, activities, assessment and evidence in `specs/[###-edition-name]/matrices/alignment.md`
- [ ] TXXX Record the educator's final decision in `specs/[###-edition-name]/reviews/final-approval.md`
- [ ] TXXX Update provenance, versions, statuses and dependencies in `artifacts/registry.yaml`
- [ ] TXXX Verify the external state and the absence of secrets and personal data in `specs/[###-edition-name]/reviews/final-verification.md`

## Dependencies and order

- Setup → foundational prerequisites → `EN#` phases → final phase.
- After the foundational prerequisites, independent educational needs may be implemented in parallel.
- An external write always depends on the corresponding human decision and explicit consent.

## Implementation strategy

**MVP**: setup, foundational prerequisites and `EN1`, followed by independent verification and a stop before any unauthorised external write.

**Increments**: add `EN2`, `EN3`, ... by priority; each increment must preserve the alignment of the needs already implemented.
