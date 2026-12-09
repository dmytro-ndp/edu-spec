---
name: "checklist"
description: "Generate a requirements-quality checklist for a module edition, its Educational Needs, and its normative module profile, including semesters, workload, educational-process forms, class types, assessment, traceability, pedagogy, AI oversight, privacy, provenance, and change impact."
---

## Module Lifecycle Core Profile

If the checklist concerns a module, read and apply [the shared lifecycle profile](${CLAUDE_PLUGIN_ROOT}/references/educational-component-lifecycle.md), including its module profile. Select applicable dimensions from normative-profile completeness and semester sensitivity, authority/source traceability, learning alignment, authorial pedagogical vision, assessment reproducibility and fairness, ambiguity/escalation, academic integrity and AI transparency, oversight, privacy/data governance, artifact registry, provenance, and downstream impact. Keep items as tests of requirement quality rather than implementation steps.


## Three levels of learning outcomes

Distinguish **programme learning outcomes (PLO)** — the qualification objectives of the degree programme in the SPO, module handbook or accreditation documents — from **module learning outcomes (MLO)** in the module description of the module handbook, and both from **detailed learning outcomes (DLO)** defined by the constitution and the edition specification. PLOs and MLOs are normative: their codes and wording are reproduced verbatim from the source, never renumbered or rephrased (unnumbered MLOs are referred to as `MLO1`, `MLO2`, ... in their order of appearance). DLOs are the educator's methodological decomposition; every DLO MUST trace to at least one MLO, and the `MLO → PLO` mapping is taken from the programme where it exists. In normative documents the list of learning outcomes consists of MLOs only; in teaching and assessment materials DLOs are permitted provided their link to MLOs is visible.

Add separate items to `requirements.md` for each level: whether the MLOs were checked verbatim against the module description, whether the PLOs supported by the module were taken from the programme, whether DLOs are defined, whether every DLO traces to an MLO, and whether a normative document contains DLOs in its outcome list.

## Quality of requirements for specialised artifacts

Read the [routing of educational artifacts](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md). Add to the single `requirements.md` questions on whether, for each applicable artifact type, its audience, use, sufficiency, pedagogical structure, sources, accessibility, evidence and authorised decision are defined. The `[X]` mark confirms only the quality of the requirement's wording and is never evidence that the produced artifact conforms.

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
- ✅ "Does the specification define what to do when an authoritative artifact is unavailable?" (special cases)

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
   1. Extract signals: module type, programme context (SPO, module handbook), semester count, workload, teaching formats, assessment categories and grading, normative risk, stakeholder roles, and explicit deliverables. Use software-specific signals only when the edition actually includes software.
   2. Cluster signals into candidate focus areas (max 4) ranked by relevance.
   3. Identify probable audience & timing (author, reviewer, QA, release) if not explicit.
   4. Detect missing dimensions: scope breadth, depth/rigor, risk emphasis, exclusion boundaries, measurable conformance criteria.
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
   - authoritative programme and module references (SPO, ABPO, module handbook, semester announcements) needed to evaluate the module profile; if unavailable, require the checklist to expose the gap rather than infer values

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
   - Write the items generated by this command under the section `## Requirement quality`. Never write requirement-quality items into `## Result conformance`: that section records conformance of delivered artifacts with addressed evidence and is maintained by `/edu-spec:develop-*` and `/edu-spec:complete`. If the file has no such sections yet, create both headings and leave the second one empty.

   **CORE PRINCIPLE - Test the Requirements, Not the Implementation**:
   Every checklist item MUST evaluate the REQUIREMENTS THEMSELVES for:
   - **Completeness**: Are all necessary requirements present?
   - **Clarity**: Are requirements unambiguous and specific?
   - **Consistency**: Do requirements align with each other?
   - **Measurability**: Can requirements be objectively verified?
   - **Coverage**: Are all educational needs and special cases covered?

   **Category Structure** - Group items by requirement quality dimensions:
   - **Completeness of the normative module profile**
   - **Semester sensitivity and ECTS workload**
   - **Teaching formats and assessment categories** (lecture, exercise, seminar, laboratory, project; *Prüfungsleistung*, *Studienleistung*, *Prüfungsvorleistung*)
   - **Requirement Completeness** (Are all necessary requirements documented?)
   - **Requirement Clarity** (Are requirements specific and unambiguous?)
   - **Requirement Consistency** (Do requirements align without conflicts?)
   - **Quality of conformance criteria** (Are they measurable?)
   - **Terminological boundary** (Are conformance criteria kept apart from the criteria for assessing learning outcomes?)
   - **Scenario Coverage** (Are all flows/cases addressed?)
   - **Edge Case Coverage** (Are boundary conditions defined?)
   - **Non-functional implementation requirements** (performance, security, accessibility, etc. — are they defined?)
   - **Dependencies & Assumptions** (Are they documented and validated?)
   - **Ambiguities & Conflicts** (What needs clarification?)
   - **Readiness of teaching artifacts** (Is it defined what distinguishes a structure/draft from a complete material fit for use?)
   - **Sources and attribution of teaching artifacts** (Are the required sources, their authority, currency, traceability and terms of use defined?)

   **Mandatory coverage of teaching-artifact readiness**:
   - Are the target audience, usage scenario, expected level of detail and lifecycle state defined for each artifact type? [Completeness]
   - Are outline/skeleton/draft, substantively approved material, a technically published file and an artifact ready for teaching use kept distinct? [Clarity, Consistency]
   - Are measurable criteria set for substantive completeness, pedagogical usability, alignment with learning outcomes/activities/assessment, and format and accessibility quality? [Measurability, Coverage]
   - Is artifact-specific completeness defined: for presentations — narrative, sufficient teaching content, examples, an intentional visual approach and actual visual inspection; for exercise and laboratory guidance — complete instructions, inputs, outputs, procedure, examples/templates, criteria, submission/defence rules and checking mechanisms? [Completeness, Gap]
   - Is the evidence defined that must be checked in the final artifact before approval, publication and a change of status? [Traceability, Measurability]
   - Do the requirements forbid treating the mere creation of a file, a non-empty readback, the correct folder or MIME type as sufficient evidence of readiness? [Clarity, Gap]
   - Is the behaviour on failing a criterion defined: the exact incomplete status, open dependent tasks, a list of remaining work and the educator's separate acceptance of an intentionally incomplete publication? [Exception Flow, Recovery]

   **Mandatory coverage of sources**:
   - Do the specification or plan require sources for verifiable claims, definitions, statistics, standards, factual examples, data, quotations, images, diagrams and adapted fragments? [Completeness, Gap]
   - Are an authority hierarchy and a preference for primary/official sources defined for normative, technical, scientific and product-specific claims? [Clarity, Authority]
   - Are minimum source metadata set: author/organisation, title, stable URL/ID/path, version or effective/publication date, and access date for changeable online material? [Completeness, Traceability]
   - Is the link between a citation or reference and a specific claim or element defined, rather than only the presence of a general bibliography? [Measurability, Traceability]
   - Are authoritative sources of requirements, recommended literature, illustrative sources, original pedagogical constructions and synthetic examples kept distinct? [Clarity, Consistency]
   - Are licensing and attribution rules defined for third-party text, data, images and media, including the German copyright limits for teaching (UrhG § 60a)? [Compliance, Gap]
   - Do the requirements forbid invented, unverified, irrelevant or mechanically inherited references that do not support the new material? [Integrity, Coverage]
   - Is it defined that a missing, unavailable, outdated or ambiguous source blocks the readiness of the corresponding part of the artifact or requires the educator's explicit acceptance of the limitation? [Exception Flow, Authority]

   **Mandatory coverage of the module profile**:
   - Are the faculty, degree programme and degree, the applicable SPO and ABPO versions, the module title and number, the module coordinator, the module type and the language of instruction and examination defined, or are unambiguous authoritative references given?
   - Are the semester of study, frequency of offer, number of semesters, ECTS credits, hours per credit, total workload and its split into contact hours and self-study defined?
   - Are the applicable teaching formats (lecture, exercise, seminar, laboratory/practical, project, tutorial) and their hours (SWS) defined?
   - Are the examination (*Prüfungsleistung*) form, scope and grading, ungraded coursework (*Studienleistung*), examination prerequisites (*Prüfungsvorleistung*), the grading scale and any announced points-to-grade conversion, the retake regime and the examiners defined?
   - Are the PLOs supported, the MLOs (verbatim), the content sequence and the formal and recommended prerequisites defined?
   - Are the period of validity, LMS, permitted aids and AI-use rules, disadvantage-compensation procedure, communication channels and literature defined where applicable?
   - For several semesters or runs: are the hours, teaching formats, content, examination form and grading set separately and without contradiction for each?
   - For each field: is there a concrete value, an unambiguous source or a justified `not applicable` mark; are unknown and contradictory values flagged without AI assumptions?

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
   - "Is a fallback procedure defined for when an authoritative artifact is unavailable?" [Special Cases]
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

   Normative profile:
   - "Are the number of semesters and the semesters in which the module runs defined? [Completeness, Gap]"
   - "Are the hours of lectures, exercises, seminars, laboratory sessions, projects and self-study distributed by semester? [Coverage, Gap]"
   - "Are the names of teaching formats consistent between the module handbook, the study plan and the teaching materials? [Consistency]"
   - "Are the examination form, assessed work and grading defined separately for each semester or run? [Completeness, Gap]"
   - "Does every normatively significant characteristic have a value, an authoritative reference or a justified `not applicable` mark? [Traceability]"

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
   - "Are the requirements on the structure of the material measurable and verifiable? [Conformance Criteria, Spec §IR-1]"
   - "Can 'balanced visual weight' be objectively verified? [Measurability, Spec §IR-2]"
   - "Can a finished presentation be objectively distinguished from a text skeleton by the defined requirements on content, examples, narrative, visual system and layout inspection? [Measurability, Gap]"

   **Scenario Classification & Coverage** (Requirements Quality Focus):
   - Check if requirements exist for: Primary, Alternate, Exception/Error, Recovery, Non-Functional scenarios
   - For each scenario class, ask: "Are [scenario type] requirements complete, clear, and consistent?"
   - If scenario class missing: "Are [scenario type] requirements intentionally excluded or missing? [Gap]"
   - Include resilience/rollback when state mutation occurs: "Are rollback requirements defined for migration failures? [Gap]"

   **Traceability Requirements**:
   - MINIMUM: ≥80% of items MUST include at least one traceability reference
   - Each item should reference: spec section `[Spec §X.Y]`, or use markers: `[Gap]`, `[Ambiguity]`, `[Conflict]`, `[Assumption]`
   - If no ID system exists: "Is an ID scheme established for requirements and conformance criteria? [Traceability]"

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
   - If >5 low-impact special cases, create one item: "Are special cases X, Y, Z addressed in the requirements? [Coverage]"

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
   - ✅ "Are [special cases] addressed in the requirements?"
   - ✅ "Does the spec define [missing aspect]?"

7. **Structure Reference**: Generate the checklist following the canonical template in `${CLAUDE_PLUGIN_ROOT}/templates/checklist-template.md` for title, meta section, category headings, and ID formatting. If template is unavailable, use: H1 title, purpose/created meta lines, `##` category sections containing `- [ ] CHK### <requirement item>` lines with globally incrementing IDs starting at CHK001.

8. **Report**: Output full path to checklist file, item count, and summarize whether the run created a new file or appended to an existing one. Summarize:
   - Focus areas selected
   - Depth level
   - Actor/timing
   - Any explicit user-specified must-have items incorporated

**Important**: Every `/edu-spec:checklist` invocation for an edition updates the same `checklists/requirements.md`. Before writing, compare the proposed items semantically with existing ones and consolidate overlaps. This file and the completion status of its items are the entire requirements-quality check.

## Sample Items by Focus Area

All focus areas are written into the single `checklists/requirements.md`, section `## Requirement quality`; a focus area is a group of items, never a separate file.

**Module profile**

- "Is the examination form defined separately for each semester or run? [Completeness, Spec §Profile]"
- "Does every profile characteristic have a value, a reference to an authoritative source or a "not applicable" mark with justification? [Completeness]"
- "Are contradictions between the SPO, the module handbook and the semester announcements recorded together with the owner of the decision? [Consistency, Gap]"

**Learning outcomes and alignment**

- "Are the MLOs reproduced verbatim from the module description, and does every DLO trace to at least one MLO? [Traceability]"
- "Is a learning activity and a means of obtaining evidence of attainment defined for each DLO? [Coverage]"

**Assessment**

- "Are the assessment criteria for each type of work formulated as measurable indicators, and is the conversion to the German grade scale the one announced by the examiner? [Measurability, Spec §IR-…]"
- "Are the conformance criteria `CC-###` kept apart from the criteria for assessing learners? [Clarity]"
- "Are requirements on the comparability of assignment variants defined? [Completeness, Gap]"

**AI, oversight and data**

- "Are the depth of AI integration, the human-oversight mode and the decision point defined for every risky output? [Completeness]"
- "Do the requirements define what to do when an authoritative artifact or external system is unavailable? [Edge Case, Gap]"
- "Do the requirements forbid copying learners' work, grades and personal data into the repository (GDPR)? [Coverage]"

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
