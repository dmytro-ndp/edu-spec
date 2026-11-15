---
name: "specify"
description: "Create or update a specification for an educational-component edition, organized around Educational Needs, with authoritative-source traceability, learning alignment, AI governance, and human-oversight requirements."
---

## Educational Component Core Profile

Read and apply [the shared lifecycle profile](${CLAUDE_PLUGIN_ROOT}/references/educational-component-lifecycle.md) before proceeding. Specify one edition—a named, coherent body of work to create, update, or modify the component or its artifacts—not the whole course. Organize value around **Освітні потреби (Educational Needs)** identified as `EN1`, `EN2`, ... . Each need must state whose need it is, the desired result or capability, and its educational, methodological, or organizational value. Educational needs source **Вимоги до реалізації**; the specification then records **Особливі випадки** and **Критерії відповідності вимогам**. An educational need is not a задача or learning outcome. Keep criteria of requirement conformance distinct from learner-assessment criteria. Use educational-component framing throughout.


## Два рівні результатів навчання

Розрізняй **програмні результати навчання (ПРН)**, визначені затвердженою ОПП та її матрицею відповідності, і **деталізовані результати навчання (ДРН)**, визначені конституцією та специфікацією редакції. ПРН нормативні: коди й формулювання відтворюються дослівно за рядком компонента в матриці ОП, не перенумеровуються й не переформульовуються. ДРН — авторська методична декомпозиція; кожен ДРН MUST трасуватися щонайменше до одного ПРН. У нормативних документах перелік результатів складається лише з ПРН; у навчальних і контрольних матеріалах ДРН допустимі за видимого зв'язку з ПРН.

Специфікація MUST наводити перелік ПРН компонента з посиланням на матрицю ОП, окремо визначати ДРН редакції та містити відображення `ДРН → ПРН`. Якщо ОПП недоступна або має статус проєкту, познач це як прогалину; ДРН MUST NOT підмінювати відсутні ПРН.

## Вимоги до типів освітніх артефактів

Прочитай [маршрутизацію освітніх артефактів](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md). Для кожного заторкнутого артефакту зафіксуй його педагогічний тип, аудиторію, сценарій використання, обсяг або тривалість, зв'язок із результатами навчання, джерела, доступність, уповноважену роль рішення та перевірні докази фактичної готовності. Формулюй вимоги до результату, а не процедуру спеціалізованого skill. Не змішуй якість формулювання вимоги з виконанням артефакту.

## Єдиний checklist редакції

Для кожної редакції використовуй лише `checklists/requirements.md`. Не створюй паралельні `release-readiness.md`, domain-specific checklist-и або окремі gate-файли. Якщо такі файли успадковані, перенеси всі унікальні вимоги до `requirements.md`, семантично об’єднай перетини без втрати трасування й вилучи дублікати. Не вводь позначення gate A/B або інші назви додаткових рівнів перевірки: достатньо статусів пунктів `requirements.md`.

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Pre-Execution Checks

**Check for extension hooks (before specification)**:
- Check if `.specify/extensions.yml` exists in the project root.
- If it exists, read it and look for entries under the `hooks.before_specify` key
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

The text the user typed after `/edu-spec:specify` in the triggering message **is** the edition description. Assume you always have it available in this conversation even if `$ARGUMENTS` appears literally below. Do not ask the user to repeat it unless they provided an empty command.

Given that edition description, do this:

1. **Generate a concise short name** (2-4 words) for the edition:
   - Analyze the edition description and extract the most meaningful keywords
   - Create a 2-4 word short name that captures the essence of the edition
   - Use action-noun format when possible (e.g., `update-assessment`, `create-practical-guidance`)
   - Preserve technical terms and acronyms (OAuth2, API, JWT, etc.)
   - Keep it concise but descriptive enough to understand the edition at a glance
   - Examples:
     - "Оновити систему оцінювання" → `update-assessment`
     - "Створити методичні рекомендації" → `create-practical-guidance`

2. **Branch creation** (optional, via hook):

   If a `before_specify` hook ran successfully in the Pre-Execution Checks above, it will have created/switched to a git branch and output JSON containing `BRANCH_NAME` and `FEATURE_NUM`. Note these values for reference, but the branch name does **not** dictate the spec directory name.

   If the user explicitly provided `GIT_BRANCH_NAME`, pass it through to the hook so the branch script uses the exact value as the branch name (bypassing all prefix/suffix generation).

3. **Create the spec feature directory**:

   Specs live under the default `specs/` directory unless the user explicitly provides `SPECIFY_FEATURE_DIRECTORY`.

   **Resolution order for `SPECIFY_FEATURE_DIRECTORY`**:
   1. If the user explicitly provided `SPECIFY_FEATURE_DIRECTORY` (e.g., via environment variable, argument, or configuration), use it as-is
   2. Otherwise, auto-generate it under `specs/`:
      - Check `.specify/init-options.json` for `feature_numbering` (preferred) or `branch_numbering` (deprecated, migration only — will be removed in a future release)
      - If `"timestamp"`: prefix is `YYYYMMDD-HHMMSS` (current timestamp)
      - If `"sequential"` or absent: prefix is `NNN` (next available 3-digit number after scanning existing directories in `specs/`)
      - Construct the directory name: `<prefix>-<short-name>` (e.g., `003-user-auth` or `20260319-143022-user-auth`)
      - Set `SPECIFY_FEATURE_DIRECTORY` to `specs/<directory-name>`
      - If `branch_numbering` was used (and `feature_numbering` was absent), emit a one-line warning: "⚠️ `branch_numbering` in init-options.json is deprecated. Rename to `feature_numbering`."

   **Create the directory and spec file**:
   - `mkdir -p SPECIFY_FEATURE_DIRECTORY`
   - Resolve the active `specification-template`: use `.specify/templates/specification-template.md` from the consuming repository if it exists, else the legacy `.specify/templates/spec-template.md` if it exists, otherwise `${CLAUDE_PLUGIN_ROOT}/templates/specification-template.md`
   - Copy the resolved `specification-template` file to `SPECIFY_FEATURE_DIRECTORY/specification.md` as the starting point
   - Set `SPEC_FILE` to `SPECIFY_FEATURE_DIRECTORY/specification.md`
   - Persist the resolved path to `.specify/feature.json`:
     ```json
     {
       "feature_directory": "<resolved feature dir>"
     }
     ```
     Write the actual resolved directory path value (for example, `specs/003-user-auth`), not the literal string `SPECIFY_FEATURE_DIRECTORY`.
     This allows downstream commands (`/edu-spec:plan`, `/edu-spec:tasks`, etc.) to locate the feature directory without relying on git branch name conventions.

   **IMPORTANT**:
   - You must only create one feature per `/edu-spec:specify` invocation
   - The spec directory name and the git branch name are independent — they may be the same but that is the user's choice
   - The spec directory and file are always created by this command, never by the hook

4. Load the resolved active `specification-template` file to understand required sections.

5. Load `.specify/memory/constitution.md` for the component's governing principles. If it does not exist or is still an unfilled template, tell the educator once, recommend `/edu-spec:principles`, record the absence under «Відсутній або суперечливий контекст», and continue.

   For educational-component editions, also load `artifacts/registry.yaml` if present and resolve the authoritative syllabus/work programme and relevant programme/curriculum sources before inventing requirements.

6. Follow this execution flow:
    1. Parse user description from arguments
       If empty: ERROR "No feature description provided"
    2. Extract key concepts from description
       Identify: actors, actions, data, constraints; for educational editions also identify lifecycle operation, required/optional context, learning outcomes, affected artifacts and systems of record, reserved educator decisions, and downstream impact
    3. For unclear aspects:
       - Make informed guesses only for non-normative details that do not change the normative, programme, assessment, or organizational context of the edition
       - NEVER guess a characteristic of the Educational Component Profile or another normative or programme value (credits, hours, semesters, forms of control, ПРН, point allocation): take it from an authoritative source, or record it under «Відсутній або суперечливий контекст» with an owner and leave it for `/edu-spec:clarify`
       - Only mark with [NEEDS CLARIFICATION: specific question] if:
         - The choice significantly impacts feature scope or user experience
         - Multiple reasonable interpretations exist with different implications
         - No reasonable default exists
       - **LIMIT: Maximum 3 [NEEDS CLARIFICATION] markers total**; this limit applies to design choices only and never justifies guessing a normative value — record such gaps as missing context instead
       - Prioritize clarifications by impact: scope > security/privacy > user experience > technical details
    4. Fill the **Освітні потреби** section
       If no educational need can be determined: ERROR "Cannot determine educational needs"
    5. Generate **Вимоги до реалізації**, each traceable to one or more `EN#` needs
       Each requirement must be testable
       Use reasonable defaults for unspecified details (document assumptions in Assumptions section)
    6. Identify **Особливі випадки** affecting needs or requirements
    7. Define **Критерії відповідності вимогам** as separate `CC-###` conditions traceable to `EN#` and `IR-###`; do not use these as learner-assessment criteria
    8. Define Success Criteria
       Create measurable, technology-agnostic outcomes
       Include both quantitative metrics (time, performance, volume) and qualitative measures (user satisfaction, task completion)
       Each criterion must be verifiable without implementation details
    9. Identify Key Entities (if data involved)
    10. Return: SUCCESS (spec ready for planning)

7. Write the specification to SPEC_FILE using the template structure, replacing placeholders with concrete details derived from the feature description (arguments) while preserving section order and headings.

8. **Specification Quality Validation**: After writing the initial spec, validate it against quality criteria:

   a. **Create Spec Quality Checklist**: Generate a checklist file at `SPECIFY_FEATURE_DIRECTORY/checklists/requirements.md` using the checklist template structure with these validation items:

      ```markdown
      # Checklist вимог редакції: [НАЗВА РЕДАКЦІЇ]

      ## Якість вимог
      
      **Purpose**: Validate specification completeness and quality before proceeding to planning
      **Created**: [DATE]
      **Feature**: [Link to specification.md]
      
      ### Content Quality
      
      - [ ] No implementation details (languages, frameworks, APIs)
      - [ ] Focused on educational, methodological, or organizational value
      - [ ] Written for non-technical stakeholders
      - [ ] All mandatory sections completed
      
      ### Requirement Completeness
      
      - [ ] No [NEEDS CLARIFICATION] markers remain
      - [ ] Requirements are testable and unambiguous
      - [ ] Success criteria are measurable
      - [ ] Success criteria are technology-agnostic (no implementation details)
      - [ ] Authoritative sources and required/optional/missing context are explicit
      - [ ] Affected learning outcomes, artifacts, and downstream dependencies are traceable
      - [ ] AI depth, data boundaries, oversight, escalation, and provenance are specified where applicable
      - [ ] Усі критерії відповідності вимогам визначені
      - [ ] Особливі випадки визначені
      - [ ] Scope is clearly bounded
      - [ ] Dependencies and assumptions identified
      
      ### Readiness for planning
      
      - [ ] Усі вимоги до реалізації мають чіткі критерії відповідності вимогам
      - [ ] Educational Needs cover the edition's intended value
      - [ ] Edition meets measurable outcomes defined in Success Criteria
      - [ ] No implementation details leak into specification
      
      ### Notes
      
      - Items marked incomplete require spec updates before `/edu-spec:clarify` or `/edu-spec:plan`
      - All sections above belong to «Якість вимог»

      ## Відповідність результату

      <!-- Filled during development: one item per conformance criterion or readiness requirement of a delivered artifact; `[X]` only with addressed evidence. -->
      ```

   b. **Run Validation Check**: Review the spec against each checklist item:
      - For each item, determine if it passes or fails
      - Document specific issues found (quote relevant spec sections)

   c. **Handle Validation Results**:

      - **If all items pass**: Mark checklist complete and proceed to the Mandatory Post-Execution Hooks section

      - **If items fail (excluding [NEEDS CLARIFICATION])**:
        1. List the failing items and specific issues
        2. Update the spec to address each issue
        3. Re-run validation until all items pass (max 3 iterations)
        4. If still failing after 3 iterations, document remaining issues in checklist notes and warn user

      - **If [NEEDS CLARIFICATION] markers remain**:
        1. Extract all [NEEDS CLARIFICATION: ...] markers from the spec
        2. **LIMIT CHECK**: If more than 3 markers exist, keep only the 3 most critical (by scope/security/UX impact) and make informed guesses for the rest
        3. For each clarification needed (max 3), present options to user in this format:

           ```markdown
           ## Question [N]: [Topic]
           
           **Context**: [Quote relevant spec section]
           
           **What we need to know**: [Specific question from NEEDS CLARIFICATION marker]
           
           **Suggested Answers**:
           
           | Option | Answer | Implications |
           |--------|--------|--------------|
           | A      | [First suggested answer] | [What this means for the feature] |
           | B      | [Second suggested answer] | [What this means for the feature] |
           | C      | [Third suggested answer] | [What this means for the feature] |
           | Custom | Provide your own answer | [Explain how to provide custom input] |
           
           **Your choice**: _[Wait for user response]_
           ```

        4. **CRITICAL - Table Formatting**: Ensure markdown tables are properly formatted:
           - Use consistent spacing with pipes aligned
           - Each cell should have spaces around content: `| Content |` not `|Content|`
           - Header separator must have at least 3 dashes: `|--------|`
           - Test that the table renders correctly in markdown preview
        5. Number questions sequentially (Q1, Q2, Q3 - max 3 total)
        6. Present all questions together before waiting for responses
        7. Wait for user to respond with their choices for all questions (e.g., "Q1: A, Q2: Custom - [details], Q3: B")
        8. Update the spec by replacing each [NEEDS CLARIFICATION] marker with the user's selected or provided answer
        9. Re-run validation after all clarifications are resolved

   d. **Update Checklist**: After each validation iteration, update the checklist file with current pass/fail status

## Mandatory Post-Execution Hooks

**You MUST complete this section before reporting completion to the user.**

Check if `.specify/extensions.yml` exists in the project root.
- If it does not exist, or no hooks are registered under `hooks.after_specify`, skip to the Completion Report.
- If it exists, read it and look for entries under the `hooks.after_specify` key.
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

Report completion to the user with:
- `SPECIFY_FEATURE_DIRECTORY` — the feature directory path
- `SPEC_FILE` — the spec file path
- Checklist results summary
- Readiness for the next phase (`/edu-spec:clarify` or `/edu-spec:plan`)

**NOTE:** Branch creation is handled by the `before_specify` hook (git extension). Spec directory and file creation are always handled by this core command.

## Quick Guidelines

- Focus on **WHAT** users need and **WHY**.
- Avoid HOW to implement (no tech stack, APIs, code structure).
- Written for educators and other authorized educational stakeholders.
- DO NOT create any checklists that are embedded in the spec. That will be a separate command.

### Section Requirements

- **Mandatory sections**: Must be completed for every feature
- **Optional sections**: Include only when relevant to the feature
- When a section doesn't apply, remove it entirely (don't leave as "N/A")

### For AI Generation

When creating this spec from a user prompt:

1. **Make informed guesses**: Use context, industry standards, and common patterns to fill gaps
2. **Document assumptions**: Record reasonable defaults in the Assumptions section
3. **Limit clarifications**: Maximum 3 [NEEDS CLARIFICATION] markers - use only for critical decisions that:
   - Significantly impact feature scope or user experience
   - Have multiple reasonable interpretations with different implications
   - Lack any reasonable default
4. **Prioritize clarifications**: scope > security/privacy > user experience > technical details
5. **Think like a tester**: Every vague requirement should fail the "testable and unambiguous" checklist item
6. **Common areas needing clarification** (only if no reasonable default exists):
   - Feature scope and boundaries (include/exclude specific use cases)
   - User types and permissions (if multiple conflicting interpretations possible)
   - Security/compliance requirements (when legally/financially significant)

**Examples of reasonable defaults** (don't ask about these):

- Data retention: Industry-standard practices for the domain
- Performance targets: Standard web/mobile app expectations unless specified
- Error handling: User-friendly messages with appropriate fallbacks
- Authentication method: Standard session-based or OAuth2 for web apps
- Integration patterns: Use project-appropriate patterns (REST/GraphQL for web services, function calls for libraries, CLI args for tools, etc.)

### Success Criteria Guidelines

Success criteria must be:

1. **Measurable**: Include specific metrics (time, percentage, count, rate)
2. **Technology-agnostic**: No mention of frameworks, languages, databases, or tools
3. **User-focused**: Describe outcomes from user/business perspective, not system internals
4. **Verifiable**: Can be tested/validated without knowing implementation details

**Good examples**:

- "Users can complete checkout in under 3 minutes"
- "System supports 10,000 concurrent users"
- "95% of searches return results in under 1 second"
- "Task completion rate improves by 40%"

**Bad examples** (implementation-focused):

- "API response time is under 200ms" (too technical, use "Users see results instantly")
- "Database can handle 1000 TPS" (implementation detail, use user-facing metric)
- "React components render efficiently" (framework-specific)
- "Redis cache hit rate above 80%" (technology-specific)

## Done When

- [ ] Specification written to `SPEC_FILE` and validated against quality checklist
- [ ] Extension hooks dispatched or skipped according to the rules in Mandatory Post-Execution Hooks above
- [ ] Completion reported to user with feature directory, spec file path, and checklist results
