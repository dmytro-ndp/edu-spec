---
name: "tasks"
description: "Generate actionable, dependency-ordered tasks for a module edition, organized by Educational Need and including context, artifact, alignment, review, provenance, and change-control work."
---

## Module Lifecycle Core Profile

If the tasks concern a module, read and apply [the shared lifecycle profile](${CLAUDE_PLUGIN_ROOT}/references/educational-component-lifecycle.md). Include executable tasks for required-context resolution, authoritative artifact updates, alignment checks, educator decision points, downstream synchronization, provenance/registry updates, and external-state verification. Never task an agent with committing credentials or learner submissions/grades to Git.


## Three levels of learning outcomes

Distinguish **programme learning outcomes (PLO)** — the qualification objectives of the degree programme in the SPO, module handbook or accreditation documents — from **module learning outcomes (MLO)** in the module description of the module handbook, and both from **detailed learning outcomes (DLO)** defined by the constitution and the edition specification. PLOs and MLOs are normative: their codes and wording are reproduced verbatim from the source, never renumbered or rephrased (unnumbered MLOs are referred to as `MLO1`, `MLO2`, ... in their order of appearance). DLOs are the educator's methodological decomposition; every DLO MUST trace to at least one MLO, and the `MLO → PLO` mapping is taken from the programme where it exists. In normative documents the list of learning outcomes consists of MLOs only; in teaching and assessment materials DLOs are permitted provided their link to MLOs is visible.

A task that mentions learning outcomes MUST name the level explicitly. Wording such as "full titles of the outcomes" without a level MUST NOT be used: it hides the substitution of normative outcomes by detailed ones.

## Routing tasks by artifact type

Read the [routing of educational artifacts](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md). Every task that creates, changes or substantively checks an educational artifact MUST contain the `Artifact type`, the exact `Executor`, the target ID/path, the IDs of the applicable `IR`/`CC`/CHK, the expected specific evidence and the decision role. Do not copy the text of criteria from `requirements.md`. Separate independently verifiable artifacts. An external write and a technical readback do not replace substantive readiness.

## A single edition checklist

For each edition use only `checklists/requirements.md`. Do not create parallel `release-readiness.md`, domain-specific checklists or separate gate files. If such files are inherited, move all unique requirements into `requirements.md`, merge overlaps semantically without losing traceability and remove duplicates. Do not introduce gate A/B labels or other names for additional verification levels: the status of the items of `requirements.md` is sufficient.

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before tasks generation)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_tasks` key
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
    
    Wait for the result of the hook command before proceeding to the Outline.
    ```
    After emitting the block above you MUST actually invoke the hook and wait for it to finish before continuing. Run it the same way you would run the command yourself in this agent/session (the invocation may differ from the literal `{command}` id shown above, e.g. a skills-mode agent runs it as `/edu-spec:...`). Emitting the block alone does not run the hook.
- If no hooks are registered or `.specify/extensions.yml` does not exist, skip silently

## Outline

1. **Setup**: Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/python/setup_tasks.py --json` from repo root and parse FEATURE_DIR, TASKS_TEMPLATE, and AVAILABLE_DOCS list. `FEATURE_DIR` and `TASKS_TEMPLATE` must be absolute paths when provided. `AVAILABLE_DOCS` is a list of document names/relative paths available under `FEATURE_DIR` (for example `research.md` or `contracts/`).

2. **Load design documents**: Read from FEATURE_DIR:
   - **Required**: plan.md (artifact approach and structure), specification.md (Educational Needs with priorities)
   - **Optional**: data-model.md (entities), contracts/ (interface contracts), research.md (decisions), quickstart.md (test scenarios)
   - **IF EXISTS**: Load `.specify/memory/constitution.md` for project principles and governance constraints
   - **For educational editions**: Load `artifacts/registry.yaml` if present and the source/artifact references named in specification.md and plan.md
   - Note: Not all projects have all documents. Generate tasks based on what's available.

3. **Execute task generation workflow**:
   - Load plan.md and extract artifacts, systems of record, tools, and the `Artifact type → Executor` mapping
   - Load specification.md and extract Educational Needs (`EN1`, `EN2`, ...) with their priorities
   - Validate that each Educational Need states the participant, desired result/capability, and educational, methodological, or organizational value
   - Extract Implementation Requirements (`IR-###`), Special Cases, and Conformance Criteria (`CC-###`)
   - If data-model.md exists: Extract entities and map them to Educational Needs
   - If contracts/ exists: Map interface contracts to Educational Needs
   - If research.md exists: Extract decisions for setup tasks
   - Generate tasks organized by Educational Need, tracing applicable `IR-###` and `CC-###` identifiers (see Task generation rules below)
   - Generate dependency graph showing Educational Need completion order
   - Create parallel execution examples per Educational Need
   - Validate task completeness (each Educational Need has all needed tasks and is independently verifiable)
   - For educational editions, validate lifecycle coverage: context, traceability, authoring/system update, alignment and quality checks, educator decision points, downstream sync, provenance/registry, and post-write verification

4. **Generate tasks.md**: Read the tasks template from TASKS_TEMPLATE (from the JSON output above) and use it as structure. If TASKS_TEMPLATE is empty, fall back to `${CLAUDE_PLUGIN_ROOT}/templates/tasks-template.md`. Fill with:
   - Correct edition name from plan.md
   - Phase 1: Setup tasks (project initialization)
   - Phase 2: Foundational tasks (blocking prerequisites for all Educational Needs)
   - Phase 3+: One phase per Educational Need (in priority order from specification.md)
   - Each phase includes: need, participant/value statement, independent verification criteria, verification work, and implementation tasks
   - Final Phase: Polish & cross-cutting concerns
   - All tasks must follow the strict checklist format (see Task generation rules below)
   - Clear file paths for each task
   - Dependencies section showing Educational Need completion order
   - Parallel execution examples per Educational Need
   - Implementation strategy section (MVP first, incremental delivery)

## Mandatory Post-Execution Hooks

**You MUST complete this section before reporting completion to the user.**

Check if `.specify/extensions.yml` exists in the project root.
- If it does not exist, or no hooks are registered under `hooks.after_tasks`, skip to the Completion Report.
- If it exists, read it and look for entries under the `hooks.after_tasks` key.
- If the YAML cannot be parsed or is invalid, skip hook checking silently and continue to the Completion Report.
- Filter out hooks where `enabled` is explicitly `false`. Treat hooks without an `enabled` field as enabled by default.
- For each remaining hook, do **not** attempt to interpret or evaluate hook `condition` expressions:
  - If the hook has no `condition` field, or it is null/empty, treat the hook as executable
  - If the hook defines a non-empty `condition`, skip the hook and leave condition evaluation to the HookExecutor implementation
- When constructing slash commands from hook command names, replace dots (`.`) with hyphens (`-`). For example, `speckit.git.commit` → `/speckit-git-commit`.
- For each executable hook, output the following based on its `optional` flag:
  - **Mandatory hook** (`optional: false`) — **You MUST emit `EXECUTE_COMMAND:` for each mandatory hook**:
    ```
    ## Extension Hooks

    **Automatic Hook**: {extension}
    Executing: `/{command}`
    EXECUTE_COMMAND: {command}
    ```
    After emitting the block above you MUST actually invoke the hook and wait for it to finish before continuing. Run it the same way you would run the command yourself in this agent/session (the invocation may differ from the literal `{command}` id shown above, e.g. a skills-mode agent runs it as `/edu-spec:...`). Emitting the block alone does not run the hook.
  - **Optional hook** (`optional: true`):
    ```
    ## Extension Hooks

    **Optional Hook**: {extension}
    Command: `/{command}`
    Description: {description}

    Prompt: {prompt}
    To execute: `/{command}`
    ```

## Completion Report

Output path to generated tasks.md and summary:
- Total task count
- Number of tasks per Educational Need
- Parallel opportunities identified
- Independent verification criteria for each Educational Need
- Suggested MVP scope (typically just Educational Need 1)
- Format validation: Confirm ALL tasks follow the checklist format (checkbox, ID, labels, file paths)

Context for task generation: $ARGUMENTS

The tasks.md should be immediately executable - each task must be specific enough that an LLM can complete it without additional context.

## Task generation rules

**CRITICAL**: Tasks MUST be organized by Educational Need (`EN#`) to enable independent implementation and verification.

**Verification tasks are mandatory when the specification defines conformance evidence.**

### Checklist Format (REQUIRED)

Every task MUST strictly follow this format:

```text
- [ ] [TaskID] [P?] [EN#?] [Routing?] Description with file path
```

**Format Components**:

1. **Checkbox**: ALWAYS start with `- [ ]` (markdown checkbox)
2. **Task ID**: Sequential number (T001, T002, T003...) in execution order
3. **[P] marker**: Include ONLY if task is parallelizable (different files, no dependencies on incomplete tasks)
4. **[Need] label**: REQUIRED for Educational Need phase tasks only
   - Format: [EN1], [EN2], [EN3], etc. (maps to Educational Needs from specification.md)
   - Setup phase: NO `EN#` label
   - Foundational phase: NO `EN#` label
   - Educational Need phases: MUST have an `EN#` label
   - Final phase: NO `EN#` label
5. **Routing annotation**: REQUIRED for every task that creates, changes, or substantively checks an educational artifact; written literally as
   `Artifact type: <type>; Executor: /edu-spec:develop-<specialisation>` followed by ` — `.
   Take the type and executor from the routing reference. Omit it only for tasks that touch no artifact (context registration, a recorded educator decision, registry or provenance updates).
6. **Description**: Clear action with exact file path or stable external ID, the applicable `IR`/`CC`/CHK identifiers, the expected evidence and where it is recorded

**Examples**:

- ✅ CORRECT: `- [ ] T001 Register required sources in specs/001-edition/context/source-inventory.md`
- ✅ CORRECT: `- [ ] T012 [P] [EN1] `Artifact type: guided-activity; Executor: /edu-spec:develop-guided-activity` — draft practical work 1 guidance in specs/001-edition/drafts/practical-01.md (IR-004, CC-002); evidence: specs/001-edition/reviews/practical-01-review.md`
- ✅ CORRECT: `- [ ] T014 [EN1] Record educator approval in specs/001-edition/reviews/practical-01-approval.md`
- ❌ WRONG: `- [ ] Create material` (missing ID and Educational Need label)
- ❌ WRONG: `T001 [EN1] Create material` (missing checkbox)
- ❌ WRONG: `- [ ] [EN1] Create material` (missing Task ID)
- ❌ WRONG: `- [ ] T001 [EN1] Create material` (missing file path)
- ❌ WRONG: `- [ ] T013 [EN1] Draft lecture 2 in specs/001-edition/drafts/lecture-02.md` (artifact task without routing annotation)

### Task organisation

1. **From Educational Needs (specification.md)** - PRIMARY ORGANIZATION:
   - Each Educational Need (`EN#`, P1/P2/P3...) gets its own phase
   - Map all related artifacts and decisions to the need:
     - Artifacts to create or change, one task per independently reviewable artifact
     - Verification of conformance criteria and the educator decision for each artifact
     - Controlled external write, post-write verification, and registry/provenance update
   - Mark need dependencies (most needs should be independently verifiable)

2. **From Contracts**:
   - Map each interface contract → to the Educational Need it serves
   - If tests requested: Each interface contract → contract test task [P] before implementation in that story's phase

3. **From Data Model**:
   - Map each entity to the Educational Need(s) that require it
   - If an entity serves multiple needs: put it in the earliest need or Setup phase
   - Relationships → appropriate artifact or integration tasks in the relevant need phase

4. **From Setup/Infrastructure**:
   - Shared infrastructure → Setup phase (Phase 1)
   - Foundational/blocking tasks → Foundational phase (Phase 2)
   - Need-specific setup → within that need's phase

### Phase Structure

- **Phase 1**: Setup (project initialization)
- **Phase 2**: Foundational (blocking prerequisites - MUST complete before Educational Needs)
- **Phase 3+**: Educational Needs in priority order (P1, P2, P3...)
  - Within each need: context/artifact preparation → verification → educator decision → controlled external update → post-write verification
  - Each phase should be a complete, independently testable increment
- **Final Phase**: Polish & Cross-Cutting Concerns

## Done When

- [ ] tasks.md generated with all phases, task IDs, and file paths
- [ ] Extension hooks dispatched or skipped according to the rules in Mandatory Post-Execution Hooks above
- [ ] Completion reported to user with task count, Educational Need breakdown, and MVP scope
