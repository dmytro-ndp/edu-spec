---
name: "plan"
description: "Plan implementation of a module edition and its Educational Needs, including artifact systems of record, traceability, pedagogical alignment, controlled integrations, provenance, and review gates."
---

## Module Lifecycle Core Profile

If the plan concerns a module, read and apply [the shared lifecycle profile](${CLAUDE_PLUGIN_ROOT}/references/educational-component-lifecycle.md). Plan artifact authoring in the authoritative system, repository registry updates, source and learning-outcome traceability, downstream impact, controlled external writes, and meaningful educator review. Classify whether the change affects context/material only, reusable skill behavior, intended purpose/risk, or multiple layers.


## Three levels of learning outcomes

Distinguish **programme learning outcomes (PLO)** — the qualification objectives of the degree programme in the SPO, module handbook or accreditation documents — from **module learning outcomes (MLO)** in the module description of the module handbook, and both from **detailed learning outcomes (DLO)** defined by the constitution and the edition specification. PLOs and MLOs are normative: their codes and wording are reproduced verbatim from the source, never renumbered or rephrased (unnumbered MLOs are referred to as `MLO1`, `MLO2`, ... in their order of appearance). DLOs are the educator's methodological decomposition; every DLO MUST trace to at least one MLO, and the `MLO → PLO` mapping is taken from the programme where it exists. In normative documents the list of learning outcomes consists of MLOs only; in teaching and assessment materials DLOs are permitted provided their link to MLOs is visible.

The plan MUST include a task to check the MLOs against the module handbook and to maintain the `DLO → MLO` (and, where available, `MLO → PLO`) mapping in the alignment matrix. Plan normative documents and teaching materials as different targets: the former use MLOs only.

## Planning specialised development

Read the [routing of educational artifacts](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md). In the plan create an unambiguous mapping `Artifact type → Executor → system of record → profile tool → evidence → decision role`. Do not duplicate normative criteria from `requirements.md`; refer to their IDs. Plan separately accepted artifacts as separate units.

## A single edition checklist

For each edition use only `checklists/requirements.md`. Do not create parallel `release-readiness.md`, domain-specific checklists or separate gate files. If such files are inherited, move all unique requirements into `requirements.md`, merge overlaps semantically without losing traceability and remove duplicates. Do not introduce gate A/B labels or other names for additional verification levels: the status of the items of `requirements.md` is sufficient.

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before planning)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_plan` key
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

1. **Setup**: Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/python/setup_plan.py --json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH.

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. If the constitution is missing or is an unfilled template, STOP and recommend `/edu-spec:principles`; continue without it only when the educator explicitly accepts planning without governing principles, and record that decision and the resulting gap in the plan's Constitution Check. Load IMPL_PLAN template (already copied). For an educational edition, also load `artifacts/registry.yaml` if present and the required authoritative sources referenced by the spec.

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Re-evaluate Constitution Check post-design
   - For an educational edition, use research.md for source/context and policy decisions; create only the design artifacts that fit the work rather than forcing a software data model or API contract
   - Map every output to its authoritative system, plan least-privilege external access, define educator review/decision gates, and plan registry/provenance updates

## Mandatory Post-Execution Hooks

**You MUST complete this section before reporting completion to the user.**

Check if `.specify/extensions.yml` exists in the project root.
- If it does not exist, or no hooks are registered under `hooks.after_plan`, skip to the Completion Report.
- If it exists, read it and look for entries under the `hooks.after_plan` key.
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

The command ends after Phase 1 (design); task generation is done by `/edu-spec:tasks`. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research work** (use subagents only when explicitly permitted by the active instructions):

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {edition context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from the edition spec** → `data-model.md` only when a persistent data model is actually involved:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable
   - For educational authoring without a data model, skip this file and capture artifact/source relationships in the plan and registry instead

2. **Define interface contracts** (if project has external interfaces) → `/contracts/`:
   - Identify what controlled interfaces the module integration exposes to authorized roles or external systems
   - Document the contract format appropriate for the project type
   - Examples: public APIs for libraries, command schemas for CLI tools, endpoints for web services, grammars for parsers, UI contracts for applications
   - Skip if project is purely internal (build scripts, one-off tools, etc.)

3. **Create quickstart validation guide** → `quickstart.md`:
   - Document runnable validation cases that prove the edition works end-to-end
   - Include prerequisites, setup commands, test/run commands, and expected outcomes
   - Use links or references to contracts and data model details instead of duplicating them
   - Do not include full implementation code, model/service/controller bodies, migrations, or complete test suites
   - Keep this artifact as a validation/run guide; implementation details belong in `tasks.md` and the implementation phase

**Output**: data-model.md, /contracts/*, quickstart.md

## Key rules

- Use absolute paths for filesystem operations; use project-relative paths for references in documentation
- ERROR on gate failures or unresolved clarifications

## Done When

- [ ] Plan workflow executed and design artifacts generated
- [ ] Extension hooks dispatched or skipped according to the rules in Mandatory Post-Execution Hooks above
- [ ] Completion reported to user with branch, plan path, and generated artifacts
