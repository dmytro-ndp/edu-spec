---
name: "develop"
description: "Execute tasks for a module edition while respecting Educational Needs, authoritative sources, controlled external systems, educator decision gates, privacy, provenance, and artifact traceability."
---

## Module Lifecycle Core Profile

If implementation affects a module, read and apply [the shared lifecycle profile](${CLAUDE_PLUGIN_ROOT}/references/educational-component-lifecycle.md). Before each task, confirm its required context and system of record. Do not substitute engineering files for approved educational documents, bypass educator decisions, or copy learner data/credentials into Git. After writes, verify the resulting artifact or external-system state and update provenance and `artifacts/registry.yaml` when applicable.

## Mandatory routing of development

Read the [routing of educational artifacts](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md). This skill is an orchestrator and does not replace substantive development. Before executing a task, determine its `Artifact type` and apply the specified specialised `/edu-spec:develop-*`. If a task combines several types or has no unambiguous executor, first correct the decomposition in `tasks.md`. The specialised skill returns specific evidence; only that evidence, together with the authorised decision and a synchronised registry, can justify completion or `ready for use`.

## The artifact contains only what its audience needs

A finished artifact is a teaching document, not a report on how it was made. Do
not put process details into it: the artifact type and the executing skill, draft
status, edition number, repository file paths, requirement identifiers (`IR-…`,
`CC-…`, `DLO-…`), provenance lines such as "based on `drafts/…`", explanations of
the author's methodological decisions, lists of gaps, meta-text on how the
material was aligned with the learning outcomes, or "Evidence status" sections.

Traceability, status, gaps and evidence are kept in `specification.md`,
`checklists/`, `reviews/`, provenance records and `artifacts/registry.yaml` — not
in the material that the learner or the educator-user receives. The exception is
information required by the form of the document itself: bibliographic
references, a "Source:" line under a table or figure, publication details, and
the approval details of an official document.

Before handing over, reread the artifact through the eyes of its audience: every
paragraph must answer "what to do, how to do it, and against what it will be
assessed". A paragraph that explains why the material is the way it is, or how it
was produced, is removed.

## Three levels of learning outcomes

Distinguish **programme learning outcomes (PLO)** — the qualification objectives of the degree programme in the SPO, module handbook or accreditation documents — from **module learning outcomes (MLO)** in the module description of the module handbook, and both from **detailed learning outcomes (DLO)** defined by the constitution and the edition specification. PLOs and MLOs are normative: their codes and wording are reproduced verbatim from the source, never renumbered or rephrased (unnumbered MLOs are referred to as `MLO1`, `MLO2`, ... in their order of appearance). DLOs are the educator's methodological decomposition; every DLO MUST trace to at least one MLO, and the `MLO → PLO` mapping is taken from the programme where it exists. In normative documents the list of learning outcomes consists of MLOs only; in teaching and assessment materials DLOs are permitted provided their link to MLOs is visible.

If a task requires putting detailed outcomes into a normative document, the requirement is wrong: stop that branch, inform the educator and do not replace the MLOs. Before marking `[X]` for an artifact with learning outcomes, check the level, the verbatim wording of the MLOs and the presence of DLO traces.

## Educational Artifact Readiness Gate

Apply the shared profile's educational artifact readiness rules before any task is marked complete and again before publication or a status change implying readiness.

- Distinguish a local authoring draft, outline, slide script, text skeleton, prototype, approved content, published file, and teaching-ready artifact. Never collapse these states.
- Do not treat presence in `drafts/`, successful API/CLI creation, non-empty content, correct MIME type, correct folder, valid links, or educator approval of only structure/content as proof that the finished artifact is pedagogically and format-ready.
- For every educational artifact, resolve the applicable readiness criteria from the spec, plan, tasks, shared profile, and artifact-specific skill. If the criteria are missing or materially ambiguous, stop at the draft state and route the ambiguity to educator clarification; do not choose a minimum implementation silently.
- Inspect the actual deliverable in the state that will be handed off. Perform every content, pedagogical, structural, visual/format, accessibility, and technical verification required by the task or active artifact skill. A metadata-only or text-only readback cannot satisfy a visual or layout criterion.
- For presentations, a list of titles and terse bullets is an outline unless the approved requirement explicitly calls for that format. Require a coherent narrative, sufficient teaching content, appropriate examples, intentional layouts, and meaningful visual support; follow the presentation skill's render-and-inspect requirements when it applies.
- For methodological materials, require complete learner-facing instructions, prerequisites/inputs, expected outputs, workload or scope, procedure, examples/templates where applicable, assessment criteria, submission/defense rules, academic-integrity and AI rules, and verification mechanisms required by the edition.
- Require sources as part of the artifact, not as optional cleanup. Before readiness or publication, confirm that required authoritative and subject-area sources were actually examined; claims, definitions, examples, data, quotations, visuals, and adapted material are supported and traceable; citations identify the relevant version/date where available; and licensing/attribution requirements are satisfied. Clearly label original pedagogical constructions and synthetic examples.
- A bibliography copied from an inherited artifact is not sufficient evidence: retain only sources that support the new deliverable, add sources for new content, and remove or flag unsupported references. Never fabricate a citation or claim source verification that did not occur.
- If required sources are missing, inaccessible, stale, ambiguous in authority, or do not support the content, keep the artifact and dependent tasks incomplete unless the educator explicitly accepts the documented limitation.
- If any applicable gate fails, report the artifact as incomplete, keep dependent review/publication/post-write tasks unchecked, and keep registry/provenance status accurate. Publishing an explicitly accepted incomplete artifact does not make it ready or complete.
- Never claim a verification was performed when only a proxy was checked. Record the evidence actually examined and the unmet checks.


## A single edition checklist

For each edition use only `checklists/requirements.md`. Do not create parallel `release-readiness.md`, domain-specific checklists or separate gate files. If such files are inherited, move all unique requirements into `requirements.md`, merge overlaps semantically without losing traceability and remove duplicates. Do not introduce gate A/B labels or other names for additional verification levels: the status of the items of `requirements.md` is sufficient.

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before implementation)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_implement` key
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

1. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/python/check_prerequisites.py --json --require-tasks --include-tasks` from repo root and parse FEATURE_DIR and AVAILABLE_DOCS list. All paths must be absolute.

2. **Check checklists status** (if FEATURE_DIR/checklists/ exists):
   - Read only `FEATURE_DIR/checklists/requirements.md`, the edition's single cumulative checklist.
   - If other checklist files exist, report them as a consolidation defect; do not treat them as additional gates and do not continue implementation until their unique requirements are merged into `requirements.md` without duplication.
   - Count items separately in the two sections of the file (see the shared profile, "A single requirements checklist"):
     - `## Requirement quality`: total, completed (`- [X]` / `- [x]`), incomplete (`- [ ]`)
     - `## Result conformance`: total, completed, incomplete
     - A legacy file without these sections is treated entirely as "Requirement quality"; report this and propose adding the sections.
   - Create a status table:

     ```text
     | Section of requirements.md | Total | Completed | Incomplete | Status |
     |----------------------------|-------|-----------|------------|--------|
     | Requirement quality             | 24    | 22        | 2          | ✗ FAIL |
     | Result conformance         | 11    | 0         | 11         | (filled during development) |
     ```

   - The gate before development uses only "Requirement quality":
     - **PASS**: 0 incomplete items in "Requirement quality" → proceed to step 3.
     - **FAIL**: display the table, **STOP** and ask: "Some requirement-quality items are incomplete. Do you want to proceed with development anyway? (yes/no)"; continue only on an explicit yes.
   - Incomplete items in "Result conformance" never block the start of development: they are closed during development, each only with addressed evidence and, where required, a recorded educator decision.

3. Load and analyze the implementation context:
   - **REQUIRED**: Read `tasks.md` for the complete task list and execution plan
   - **REQUIRED**: Read plan.md for tech stack, architecture, and file structure
   - **IF EXISTS**: Read data-model.md for entities and relationships
   - **IF EXISTS**: Read contracts/ for API specifications and test requirements
   - **IF EXISTS**: Read research.md for technical decisions and constraints
   - **IF EXISTS**: Read .specify/memory/constitution.md for governance constraints
   - **IF EXISTS**: Read quickstart.md for integration scenarios
   - **For educational editions**: Read `artifacts/registry.yaml` if present and resolve only the required authoritative sources. Treat learner work as runtime context with explicit access and minimization, never as repository content.

4. **Project Setup Verification**:
   - Apply this code/tooling setup section only when the plan actually includes software or plugin implementation. For document/material-only educational editions, skip irrelevant ignore-file and technology setup and proceed with the artifact workflow in tasks.md.
   - **REQUIRED**: Create/verify ignore files based on actual project setup:

   **Detection & Creation Logic**:
   - Check if the following command succeeds to determine if the repository is a git repo (create/verify .gitignore if so):

     ```sh
     git rev-parse --git-dir 2>/dev/null
     ```

   - Check if Dockerfile* exists or Docker in plan.md → create/verify .dockerignore
   - Check if .eslintrc* exists → create/verify .eslintignore
   - Check if eslint.config.* exists → ensure the config's `ignores` entries cover required patterns
   - Check if .prettierrc* exists → create/verify .prettierignore
   - Check if .npmrc or package.json exists → create/verify .npmignore (if publishing)
   - Check if terraform files (*.tf) exist → create/verify .terraformignore
   - Check if .helmignore needed (helm charts present) → create/verify .helmignore

   **If ignore file already exists**: Verify it contains essential patterns, append missing critical patterns only
   **If ignore file missing**: Create with full pattern set for detected technology

   **Common Patterns by Technology** (from plan.md tech stack):
   - **Node.js/JavaScript/TypeScript**: `node_modules/`, `dist/`, `build/`, `*.log`, `.env*`
   - **Python**: `__pycache__/`, `*.pyc`, `.venv/`, `venv/`, `dist/`, `*.egg-info/`
   - **Java**: `target/`, `*.class`, `*.jar`, `.gradle/`, `build/`
   - **C#/.NET**: `bin/`, `obj/`, `*.user`, `*.suo`, `packages/`
   - **Go**: `*.exe`, `*.test`, `vendor/`, `*.out`
   - **Ruby**: `.bundle/`, `log/`, `tmp/`, `*.gem`, `vendor/bundle/`
   - **PHP**: `vendor/`, `*.log`, `*.cache`, `*.env`
   - **Rust**: `target/`, `debug/`, `release/`, `*.rs.bk`, `*.rlib`, `*.prof*`, `.idea/`, `*.log`, `.env*`
   - **Kotlin**: `build/`, `out/`, `.gradle/`, `.idea/`, `*.class`, `*.jar`, `*.iml`, `*.log`, `.env*`
   - **C++**: `build/`, `bin/`, `obj/`, `out/`, `*.o`, `*.so`, `*.a`, `*.exe`, `*.dll`, `.idea/`, `*.log`, `.env*`
   - **C**: `build/`, `bin/`, `obj/`, `out/`, `*.o`, `*.a`, `*.so`, `*.exe`, `*.dll`, `autom4te.cache/`, `config.status`, `config.log`, `.idea/`, `*.log`, `.env*`
   - **Swift**: `.build/`, `DerivedData/`, `*.swiftpm/`, `Packages/`
   - **R**: `.Rproj.user/`, `.Rhistory`, `.RData`, `.Ruserdata`, `*.Rproj`, `packrat/`, `renv/`
   - **Universal**: `.DS_Store`, `Thumbs.db`, `*.tmp`, `*.swp`, `.vscode/`, `.idea/`

   **Tool-Specific Patterns**:
   - **Docker**: `node_modules/`, `.git/`, `Dockerfile*`, `.dockerignore`, `*.log*`, `.env*`, `coverage/`
   - **ESLint**: `node_modules/`, `dist/`, `build/`, `coverage/`, `*.min.js`
   - **Prettier**: `node_modules/`, `dist/`, `build/`, `coverage/`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`
   - **Terraform**: `.terraform/`, `*.tfstate*`, `*.tfvars`, `.terraform.lock.hcl`
   - **Kubernetes/k8s**: `*.secret.yaml`, `secrets/`, `.kube/`, `kubeconfig*`, `*.key`, `*.crt`

5. Parse tasks.md structure and extract:
   - **Task phases**: preparation, foundational prerequisites, one phase per Educational Need (`EN#`), final cross-cutting phase, and any appended `Convergence` phases
   - **Task dependencies**: Sequential vs parallel execution rules
   - **Task details**: ID, `EN#` label, routing annotation (`Artifact type` / `Executor`), description, file paths or external IDs, parallel markers [P]
   - **Execution flow**: Order and dependency requirements

6. Execute implementation following the task plan:
   - **Phase-by-phase execution**: Complete each phase before moving to the next
   - **Respect dependencies**: Run sequential tasks in order, parallel tasks [P] can run together  
   - **Verification order**: run a verification task only after the artifact task it verifies; for software or plugin work, execute test tasks before the corresponding implementation tasks
   - **File-based coordination**: tasks that change the same files run sequentially
   - **Validation checkpoints**: Verify each phase completion before proceeding

7. Implementation execution rules:
   - **Preparation first**: edition structure, registered context, registry entries
   - **Software or plugin work only**: when the plan includes code, follow its setup, test, implementation, and integration tasks as written
   - **Educational artifacts**: Edit each output in its declared authoritative system, preserve source links and authorial pedagogical choices, and verify the written state
   - **Human decisions**: Pause at an explicit human-in-the-loop task; do not mark it complete until the authorized educator supplies the decision
   - **Traceability**: Update affected dependencies, provenance, and `artifacts/registry.yaml`; do not commit credentials or learner submissions/grades

8. Progress tracking and error handling:
   - Report progress after each completed task
   - Halt execution if any non-parallel task fails
   - For parallel tasks [P], continue with successful tasks, report failed ones
   - Provide clear error messages with context for debugging
   - Suggest next steps if implementation cannot proceed
   - **IMPORTANT** For completed tasks, make sure to mark the task off as [X] in the tasks file.
   - Mark an educational-artifact task `[X]` only after its declared output and all applicable readiness evidence exist. Creation, upload, or readback alone completes only the corresponding technical sub-operation.

9. Completion validation:
   - Verify all required tasks are completed
   - Check that delivered artifacts match the specification and the plan
   - For software or plugin work, validate that tests pass
   - For educational editions, apply the shared lifecycle completion gate, including authoritative-source consistency, learning alignment, required educator review, downstream impact, external-state verification, and registry/provenance currency
   - Confirm that no outline, skeleton, placeholder set, or minimally populated artifact is represented as a completed teaching artifact unless the requirements explicitly define that limited deliverable and the educator accepts its status

Note: This command assumes a complete breakdown of tasks exists in `tasks.md`. If tasks are incomplete or missing, suggest running `/edu-spec:tasks` first to regenerate the task list.

## Mandatory Post-Execution Hooks

**You MUST complete this section before reporting completion to the user.**

Check if `.specify/extensions.yml` exists in the project root.
- If it does not exist, or no hooks are registered under `hooks.after_implement`, skip to the Completion Report.
- If it exists, read it and look for entries under the `hooks.after_implement` key.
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

Report final status with summary of completed work.

## Done When

- [ ] Every task in tasks.md is either completed and marked `[X]` or explicitly left open at a recorded human decision point, external dependency, or accepted gap
- [ ] Delivered artifacts validated against the specification and plan; "Result conformance" items closed only with evidence
- [ ] Extension hooks dispatched or skipped according to the rules in Mandatory Post-Execution Hooks above
- [ ] Completion reported to user with summary of completed work

## AI-use statement

Every teaching artifact created or substantially changed with the help of AI MUST
carry, **at the bottom of the title page** (the title slide or the first page of
the document), the statement:

> Prepared with the assistance of {AI}; content reviewed and edited by the author.

`{AI}` is the name of the AI assistant that actually executed this skill and
generated the artifact (for example: `Claude`, `GPT-5`, `Gemini`). The name is
neither invented nor inherited from other artifacts: if several assistants worked
on the artifact, list those whose contribution is present in the current version.

Formatting requirements:

- placement — the lower part of the title page, on a separate line;
- a smaller type size than the body text, in a colour with sufficient contrast
  to the background;
- the statement does not replace authorship: the author of the artifact remains
  named separately;
- the wording is neither softened nor extended — responsibility for the content
  lies with the author who reviewed and edited it;
- the statement is updated if another assistant substantially changes the
  artifact.

An artifact without this statement is not considered ready for handover or
publication.

The statement asserts that the author reviewed and edited the content, so it takes
effect only after actual review: until the educator's decision on the artifact is
recorded in `reviews/`, the artifact remains a draft and does not receive the
statuses `approved`, `published` or `ready for use`, even if the statement has
already been placed.

