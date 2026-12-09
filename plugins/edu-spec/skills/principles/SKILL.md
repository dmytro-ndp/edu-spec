---
name: "principles"
description: "Create or update project governance or a module's durable engineering-methodological constitution, keeping templates and dependent artifacts consistent without replacing the module description."
---

## Module Lifecycle Core Profile

If the constitution governs a module, read and apply [the shared lifecycle profile](${CLAUDE_PLUGIN_ROOT}/references/educational-component-lifecycle.md). Capture durable authorial pedagogical vision, student-centred teaching/learning/assessment principles, academic-integrity and AI-use boundaries, permitted variability, traceability, artifact governance, and proportional oversight. Reference rather than duplicate the module description. Treat inferred principles from prior materials as proposals requiring educator confirmation.


## Three levels of learning outcomes

Distinguish **programme learning outcomes (PLO)** — the qualification objectives of the degree programme in the SPO, module handbook or accreditation documents — from **module learning outcomes (MLO)** in the module description of the module handbook, and both from **detailed learning outcomes (DLO)** defined by the constitution and the edition specification. PLOs and MLOs are normative: their codes and wording are reproduced verbatim from the source, never renumbered or rephrased (unnumbered MLOs are referred to as `MLO1`, `MLO2`, ... in their order of appearance). DLOs are the educator's methodological decomposition; every DLO MUST trace to at least one MLO, and the `MLO → PLO` mapping is taken from the programme where it exists. In normative documents the list of learning outcomes consists of MLOs only; in teaching and assessment materials DLOs are permitted provided their link to MLOs is visible.

DLOs are defined in the edition specification; the constitution sets the rules for formulating and tracing them and may keep a stable module-wide list of DLOs to which editions refer, but MUST NOT set, change or duplicate PLOs or MLOs: they belong to the programme regulations and the module handbook and are only quoted.

## Governing specialised development

Read the [routing of educational artifacts](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md). For artifact governance, fix routing by pedagogical function, a single source of requirements, the prohibition on equating technical state with readiness, and the need for specific evidence. Do not duplicate the edition criteria of an individual module.

## A single edition checklist

For each edition use only `checklists/requirements.md`. Do not create parallel `release-readiness.md`, domain-specific checklists or separate gate files. If such files are inherited, move all unique requirements into `requirements.md`, merge overlaps semantically without losing traceability and remove duplicates. Do not introduce gate A/B labels or other names for additional verification levels: the status of the items of `requirements.md` is sufficient.

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before constitution update)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_constitution` key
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

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[EDUCATIONAL_COMPONENT_NAME]`, `[PRINCIPLE_1_DESCRIPTION]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

**Note**: If `.specify/memory/constitution.md` does not exist yet, create `.specify/memory/` in the course repository and copy `${CLAUDE_PLUGIN_ROOT}/templates/constitution-template.md` (or the course override `.specify/templates/constitution-template.md`) there first.

Follow this execution flow:

1. Load the existing constitution at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.
   - For a module, locate the module description in the module handbook and the relevant programme sources (SPO, study plan, ABPO). If unavailable, keep source placeholders explicit and do not manufacture their content.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.
   - For a module, reference rather than duplicate the module description; distinguish durable pedagogical principles from edition-specific requirements; require educator confirmation for principles inferred from prior materials.

4. Consistency propagation checklist (convert prior checklist into active validations). The bundled templates under `${CLAUDE_PLUGIN_ROOT}/templates/` are shared by every course and are READ-ONLY here: never edit them for one component.
   - Read the active plan, specification, and tasks templates: the course override in `.specify/templates/<name>-template.md` when it exists, otherwise the bundled copy. Check that the "Constitution Check" and any principle-driven rules still agree with the updated principles.
   - If the constitution adds or removes a mandatory section, constraint, or task type, propose creating or updating the corresponding override in the course repository under `.specify/templates/`, and list it in the Sync Impact Report as pending until the educator approves it.
   - Review the existing editions under `specs/` and `artifacts/registry.yaml` for references to changed principles; list editions that need a follow-up edition instead of rewriting completed ones.
   - Read runtime guidance of the course repository (for example `README.md` and the course plugin's skill files) and flag references to principles that changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Course template overrides requiring updates (✅ updated / ⚠ pending) with file paths; bundled plugin templates are never listed as updated
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

## Post-Execution Checks

**Check for extension hooks (after constitution update)**:
Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.after_constitution` key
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
