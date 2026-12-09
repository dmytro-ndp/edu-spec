---
name: "develop-assessment"
description: "Create or update assessment instruments, rubrics, tests, written examinations and answer keys — and tools for reviewing submitted work — with outcome alignment, fairness, validity, integrity, controlled disclosure and grading on the German scale of the applicable examination regulations."
---

# Developing an Assessment Instrument

Read [artifact routing](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md), the
project constitution, applicable IDs in `specification.md`, and the single
`checklists/requirements.md`. Use this skill for evidence-producing assessment,
not ordinary practice. Do not invent grading rules or treat inherited material
as authorization.

Name the outcome level for every assessed item. **MLO** are the module
description's verbatim outcomes (supporting the programme's **PLO**); **DLO** are
the constitution's and specification's decomposition and must each trace to at
least one MLO. Coverage claims MUST be expressed at MLO level: demonstrating that
items cover DLOs proves nothing about module coverage unless the mapping is shown.

Read the authorized frame from the ABPO, the SPO, the module description and the
examiner's semester announcement: assessment category (*Prüfungsleistung*,
*Studienleistung*, *Prüfungsvorleistung*), examination form, duration or scope,
weighting, the grading scale (German scale 1.0–5.0 with the steps permitted by
the applicable ABPO; 4.0 is the lowest pass grade) and the announced conversion
of points to grades, permitted aids, AI rules, retake regime and approved
disadvantage compensation. Create a blueprint mapping each item to outcomes,
cognitive level, evidence, criteria, score and expected effort. Provide
observable criteria and a rubric/key for reproducible judgment, acceptable
alternatives and escalation of ambiguity. Check coverage, difficulty, time
feasibility, consistency, bias, accessibility, integrity, AI policy (taking
account of the Hochschule Fulda guidance *Prüfen in Zeiten von generativer KI*
on AI-resilient formats) and variant comparability.

Separate learner instruments from restricted keys, solutions and moderation
notes. Use synthetic or authorized data and respect privacy (GDPR). Reason
through or pilot each item as required and record defects, corrections and
criterion-level evidence. Publication or an answer key alone never establishes
validity or `ready for use`. Grades are awarded by the examiner; no instrument or
tool awards them.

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

## Skills for reviewing student work

A separate class of output of this skill is a **tool for reviewing submitted
work** (`check-report-*`) with which the educator assesses reports. It is not a
teaching artifact and needs no `/edu-spec:develop-*` executor of its own: the
rules on rubric, evidence and disclosure are the same, so such tools are created
and maintained under this skill.

### Where to store it: propose a marketplace plugin for Claude Code and Codex

Before writing a review tool, **propose to the educator to store it as a skill of
a plugin in a private marketplace in the course repository that works in both
Claude Code and Codex**. The educator can then invoke the tool from any session of
either tool, not only in this working directory.

First inspect the course repository and ask for a decision together with the
state you found (`AskUserQuestion` in Claude Code, an ordinary question in Codex):

| State of the repository | What to propose |
|---|---|
| no marketplace | create a marketplace and a plugin for Claude Code **and** Codex (recommended); alternatives — Claude Code only, or a local `.claude/skills/` |
| a Claude Code marketplace only (`.claude-plugin/marketplace.json`) | add the skill to the existing plugin and add the Codex manifests (recommended), or keep Claude Code only |
| both marketplaces exist | add the skill to the existing plugin — no need to ask, just inform |

If the educator has already decided the format in this session or in the project
memory, do not ask again. Choose a local `.claude/skills/` only on explicit
request: such a skill is available only in that directory and only in Claude Code.

#### Plugin layout (follow it literally)

```
.claude-plugin/marketplace.json            Claude Code marketplace
.agents/plugins/marketplace.json           Codex marketplace with the same name
plugins/README.md                          plugin table, installation in both tools
plugins/<institution>-<module>/            the plugin, Latin letters, lower case, hyphenated
  .claude-plugin/plugin.json               name, displayName, version, description, author, keywords
  .codex-plugin/plugin.json                name, version, description, author, keywords, "skills": "./skills/", interface
  README.md                                purpose, list of skills, scope of use
  references/reading-evidence.md           shared guide to reading evidence (see below)
  scripts/                                 helper scripts of the skills, if needed
  skills/check-report-<work>/SKILL.md      one skill per piece of work
```

Codex manifests:

```json
// .agents/plugins/marketplace.json
{
  "name": "<marketplace>",
  "interface": { "displayName": "<Institution>: <Module>" },
  "plugins": [
    {
      "name": "<plugin>",
      "source": { "source": "local", "path": "./plugins/<plugin>" },
      "policy": { "installation": "AVAILABLE", "authentication": "ON_INSTALL" },
      "category": "Education"
    }
  ]
}

// plugins/<plugin>/.codex-plugin/plugin.json — the fields of .claude-plugin/plugin.json, plus:
"skills": "./skills/",
"interface": {
  "displayName": "<Institution>: <Module>",
  "shortDescription": "Review of exercise and laboratory reports",
  "longDescription": "<what the plugin's skills review>",
  "developerName": "<author>",
  "category": "Education"
}
```

Naming rules:

- The plugin lives in the repository of **the course** whose work it reviews, not
  in the repository of another module.
- The marketplace `name` is `<organisation>-<repository>`
  (`ndp-hs-fulda-databases`), identical in both marketplaces and unique among the
  educator's marketplaces: Claude Code cannot add two marketplaces with the same
  name at once. If the existing name is already taken by another repository,
  inform the educator.
- The plugin `name` is `<institution abbreviation>-<module>` in Latin letters
  (`hs-fulda-databases`); the `displayName` is in plain language
  ("Hochschule Fulda: Databases").
- The skill `name` is `check-report-<work identifier>`, where the identifier
  follows the numbering of the course syllabus: `exercise-01` … `exercise-04`,
  `lab-01`, `project`, `portfolio`.
- Invocation in Claude Code is `/<plugin>:<skill>`, for example
  `/hs-fulda-databases:check-report-exercise-01`; in Codex, `$<skill>`. In the
  plugin README the commands are written exactly like this, with the plugin
  prefix.

#### `SKILL.md` format

- Frontmatter without quotes; the `description` names the piece of work and the
  module and ends with the trigger "Use when submitted work must be assessed
  against the N-point rubric, with a list of issues, a list of fixes that would
  raise the grade, and questions for the oral defence." Without quotes the value
  cannot contain a colon followed by a space (`: `): YAML does not parse such
  frontmatter, and the skill loads without a name and description. Use a dash
  (` — `) instead; check with `claude plugin validate`.
- Sections in this order: "Inputs" → "Step 1. Inventory of evidence — before the
  rubric" → "Step 2. Content matters more than form" → "Step 3. What each carrier
  proves and what it does not" (a table "Carrier — Proves — Does not prove") →
  "Step 4. Rubric — N points" → "Step 5. Format of the review" (assessment table,
  proposed grade, strengths, mandatory revisions, list of fixes that raise the
  grade, questions for the defence, block for the educator) → "What does not
  lower the score" → "Typical review errors (do not do this)" → "Integrity and AI
  use" → "Privacy".
- Plugin files are addressed so that the path works in both tools:
  `${CLAUDE_PLUGIN_ROOT}/references/reading-evidence.md` (in Codex,
  `../../references/reading-evidence.md` relative to the skill's folder). Codex
  does not expand `${CLAUDE_PLUGIN_ROOT}`, so the relative variant is mandatory.
  Do not refer to course-repository paths outside the plugin.

#### Registration and verification

Having created the plugin, add it to the `plugins` array of **both** root
marketplaces and a row to the table in `plugins/README.md` with the installation
commands for both tools:

```
claude plugin marketplace add <owner>/<repo>
claude plugin install <plugin>@<marketplace>
codex plugin marketplace add <owner>/<repo>
codex plugin add <plugin>@<marketplace>
```

A new skill in an existing plugin only needs to be added as a folder — it does not
have to be listed in `plugin.json`. Verify: `claude plugin validate` for the
marketplace and the plugin; `codex plugin marketplace add <local root>` and
`codex plugin add <plugin>@<marketplace>`; the skill is visible in a Codex
session. If the Codex check could not be performed, say so plainly.

### Mandatory contract of every review tool

- **the rubric matches verbatim** the assessment criteria of the corresponding
  document (examination announcement, course syllabus, exercise sheet): the same
  dimensions, the same maxima, and the sum of the criteria equals the total score;
- **grading follows the German frame**: the tool reports points per criterion and
  a total, and converts the total to a **proposed grade** on the scale of the
  applicable ABPO only through the conversion table the examiner announced; if no
  table has been supplied, the tool reports points only and says that the grade is
  pending the examiner's conversion. A *Studienleistung* or *Prüfungsvorleistung*
  is reported as "passed" / "not passed" against its announced criteria, never as
  a grade;
- **the review is advisory**: the final grade is awarded by the examiner (and,
  where required, the second examiner), and the tool says so in its text;
- **privacy**: submitted work, personal data, service credentials and awarded
  grades do not enter the repository; the tool never asks the learner for
  passwords, keys or connection strings;
- **integrity without a verdict — in both directions**: signs of plagiarism, of a
  mismatch with the AI declaration or the declaration of independent work, or of
  discrepancies between the report and the submitted material are recorded as
  observations with a reference to the place and passed on to the educator. First
  the facts are stated: what was found, where, and what it contradicts, together
  with facts that may bear on an explanation (commit dates, the version of the
  code from which a log was taken). After them a separate line "Proposed
  conclusion: …" is permitted, using one of the standard wordings — "indications
  of misconduct found", "no indications of misconduct found" or "requires
  clarification" — justified by the facts stated and naming what could change it.
  The proposal is not woven into the description of the facts and is not
  presented as established ("this is not misconduct", "misconduct established",
  "not a verdict"). Under the ABPO the decision on deception (*Täuschung*) belongs
  to the examiner and the examination board; the tool formulates this rule in its
  section "Integrity and AI use" and adds this pitfall to the table "Typical review
  errors";
- **a uniform review format** for all work of the module: a table "criterion —
  points — evidence — what to fix", the total and the proposed grade (or pass /
  not passed), strengths, mandatory revisions, the list of fixes that raise the
  grade, questions for the oral defence, a separate block for the educator;
- **list of fixes that raise the grade** — a separate block of the review
  addressed to the learner. Each item is one specific action with a reference to
  a rubric criterion: what exactly to do or add, where (section, file, figure),
  the sign by which the examiner will see it has been fixed, and how many points
  the item can recover (no more than the points missed on the corresponding
  criterion). Items are ordered by potential gain in points, from largest to
  smallest; fixes without which the work does not pass are marked mandatory and
  placed first. The sum of potential points does not exceed the difference
  between the maximum and the proposed score, and the block ends with the score
  achievable after all fixes and, where a conversion table has been announced, the
  corresponding grade. Items that the list "what does not lower the score" does
  not treat as defects, wishes with no effect on the grade, and integrity
  observations are not included here — the latter stay in the block for the
  educator. If the work has the maximum score, the block contains the line "There
  are no fixes that would raise the grade". The tool states that the list is a
  proposal: whether a revised submission is admitted, and the grade for it, are
  decided by the examiner under the ABPO and the examination announcement;
- **a list of what does not lower the score**: approved adaptations of format and
  environment (including disadvantage compensation granted by the examination
  board), different names and volumes above the minimum, justified alternative
  solutions;
- **inputs are named explicitly** (the piece of work, the variant number, the
  deadline, an approved adaptation, the conversion table), and missing data are a
  request to the educator, not a guess.

One tool — one piece of work: mixing several pieces of work in one set of
criteria hides different maxima and dimensions.

### Contract for reading evidence (mandatory in every tool)

Two errors spoil a grade more than any flaw in a rubric: **declaring an element
missing without having read the embedded images**, and **deducting points for
content because the content is presented in a format other than the one the
rubric expected**. Every `check-report-*` MUST contain sections that close them.

**1. Inventory of evidence — before the rubric.** Extract the text **and every**
embedded image (`word/media/` in a `.docx`, rendered pages of a `.pdf`, local
`![]()` in Markdown), **enlarge and, where needed, crop** each image before
reading it, and compile a list "carrier → what it actually contains". The rule is
stated verbatim: *do not write "X is missing" until you have named where you
looked — in which section of the text **and** on which figures*. An illegible
image is marked as such, and content that may be on it is not penalised.

**2. Content matters more than form.** An element counts as present if its content
can be read from **any** carrier: a paragraph, table, diagram, screenshot, code
listing or figure caption. Section names in the list of required elements are a
hint on where to look, not a formatting requirement. Hence: do not deduct points
on a content criterion because of the form of presentation; do not penalise the
same shortcoming under two criteria; do not require a specific section or order
of presentation; formatting counts **only** under the "Report and defence"
criterion and never more than its maximum. When in doubt between "the element is
missing" and "the element is presented unusually", choose the latter.

**3. What a carrier proves and what it does not.** For each piece of work,
explicitly separate which criteria the evidence typical of it closes and which it
does not. Example for relational modelling: a database schema proves entities,
attributes, types, PKs, FKs, cardinalities and the resolution of M:N — and that is
enough for the model criterion, even without a dictionary in prose; but it does
**not** prove functional and multivalued dependencies, normalisation steps, named
anomalies or check scenarios, because it is a result, not a justification. For
work with a DBMS: a console screenshot (`psql`, `mongosh`, Qdrant) proves
execution, schema, constraints, query, result and the verbatim error text no worse
than a text listing; the requirement "give it as text" concerns reproducibility
and counts only under "Report and defence".

**4. Table "Typical review errors (do not do this)".** Lists the pitfalls just
named next to the correct action — so that they take effect during assessment,
not only in the guidelines. Among them is always the integrity pitfall: presenting
one's own qualification of an observation as an established fact, or weaving it
into the description of the facts instead of a separately marked proposed
conclusion. Another is always the grading pitfall: converting points to a grade
with a table the examiner did not announce.

**5. Shared guide.** The technical procedure (commands for extracting content,
enlarging and cropping images, handling non-Latin file names) is written once in
`plugins/<plugin>/references/reading-evidence.md`, and every skill refers to it in
both forms — `${CLAUDE_PLUGIN_ROOT}/references/…` and `../../references/…` (see
"`SKILL.md` format"). The commands need not be duplicated in every `SKILL.md`, but
the **policy** (points 1–2) is stated in each, so that it applies even without
loading the guide.

The same five points apply to the list "what does not lower the score":
presenting evidence as screenshots, one combined diagram instead of two,
surrogate keys instead of natural ones, and a discrepancy between title-page
details and enrolment data are not defects.
