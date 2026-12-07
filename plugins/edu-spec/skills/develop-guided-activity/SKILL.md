---
name: "develop-guided-activity"
description: "Create or update materials for an exercise, seminar or laboratory session: the structure of the exercise sheet, an operational procedure, a worked example, deliverables, resources, safety, assessment, accessibility, requirements for a published collection, and review evidence."
---

# Developing a Guided Session

Read [artifact routing](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md) and the
project constitution. Select the explicit mode: exercise (*Übung*), seminar or
laboratory (*Praktikum / Labor*); do not treat them as interchangeable. Read
applicable IDs from `specification.md` and the single `checklists/requirements.md`.

Establish audience, duration, outcomes, prerequisites, organization,
environment, inputs, expected outputs, assessment relationship, accessibility
and authorized alternatives. Do not invent missing normative facts: an unstated
deadline, weight, assessment category, LMS address or approval route is a gap to
record, not a value to guess.

**Before starting, check the session against the corresponding content item of
the module description and the semester schedule, and against its place in the
course's continuous trajectory**, not merely against the form of neighbouring
sessions. The module description sets the mandatory subject content; the
previous exercise sets the input artifact.

**Respect the boundary of the module.** Read the requirements that state which
content belongs to another module of the programme, and do not leave it in the
material. The boundary runs not along the topic but along the role. Check with a
full-text search for the excluded terms, not by random inspection.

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

State the outcome level explicitly. **MLO** are the module description's verbatim
outcomes (supporting the programme's **PLO**) and are never renumbered or
rephrased; **DLO** are the constitution's and specification's decomposition and
must each trace to at least one MLO. A session may be driven by DLOs, but its
declared alignment must reach MLOs. For a session this means: the learning
objective is stated as an acquired practical capability ("to be able to …"), not
as a list of topics, and every item of "Deliverables" must be observable evidence
of the declared DLO.

---

# Part 1. Two modes of the artifact

Distinguish them from the start — they have different mandatory parts and
different release procedures.

| Mode | What it is | What is mandatory |
|---|---|---|
| **Exercise sheet / session guide** | working material for one session, published to learners in the LMS (e.g. Moodle) | the structure in Part 2 |
| **Published collection** | a laboratory manual, exercise book or course script issued as a coherent publication of the module | additionally the structure and release procedure in Part 6 |

A set of exercise sheets may become a published collection, but only after the
full release procedure. A local draft or a file in shared storage that has not
gone through that procedure MUST NOT be presented as a released publication.

---

# Part 2. Structure of the exercise sheet

Keep the order of the sections; a section may not be silently omitted. The
course plugin may fix a module-specific form; this is the default.

| Section | Content | Defect indicator |
|---|---|---|
| Title | `Exercise N: "Topic" — Module title (module number)` | a number without a topic; an outdated module title |
| Assessment category and weight | whether the work is ungraded coursework (*Studienleistung*), an examination prerequisite (*Prüfungsvorleistung*) or part of a graded examination (e.g. a portfolio), and its points, consistent with the examination announcement | a weight or category absent from the announcement |
| Submission deadline | a concrete date and time | "during the semester" |
| LMS page | the stable address of the assignment | a link to the course instead of the assignment |
| Author | name, academic title and role, faculty, Hochschule Fulda | surname only |
| Background | specific references to the relevant lecture materials | "see the lectures" |
| Learning objective | one sentence on the practical capability acquired | a list of topics |
| Procedure | a numbered sequence of actions down to tool level | a list of topics or commands |
| Deliverables | the list of artifacts the learner submits | "write a report" |
| Worked example | a complete worked artifact | a description of intent |
| References | documentation, textbooks, printed sources | empty or mechanically inherited |

For a seminar the sections keep the same roles: "procedure" becomes the
discussion protocol, and "deliverables" the list of individually assessed
contributions.

---

# Part 3. Depth of the procedure

**A list of topics or commands is not a procedure.** The benchmark: every step
names the tool, the specific action in it and an observable result.

- **The input condition is named explicitly.** If the exercise builds on the
  result of a previous one, the first step names its number, topic and the
  artifact taken as the basis.
- **A step = an action in a tool.** "Create an ER diagram" is not enough; "using
  the ERD Tool in pgAdmin, create an ER diagram with data type
  `character varying`, length 100" is. Menu items, button names, keyboard
  shortcuts, property names and file names are given exactly.
- **Decision points are spelled out.** Where the learner chooses between options,
  name the selection criterion, not only the options.
- **Typical errors and recovery belong inside the procedure, not at the end.**
  Give the verbatim error text and the action that clears it — for example, the
  error `Unknown lifecycle phase` → the alternative form of the command; garbled
  characters in a Windows console → `chcp 65001`. Add a reset to a known state if
  a step is destructive.
- **Permitted alternatives.** If the environment is unavailable (another OS, no
  administrator rights, no hardware), name the sanctioned substitute.
- **Continuity.** Every exercise yields an artifact that becomes the input of the
  next. Check the chain in both directions: whether the output of this exercise
  suffices for the next.

---

# Part 4. Deliverables and worked example

**Deliverables** are the list of what is submitted, in a form that can be checked
without side agreements: not "a report" but "a report with an image of the ER
diagram of the conceptual model created in pgAdmin"; not "a program" but "the
repository address with a separate entity class per table, the corrected DTO, the
`MainApp` class and execution logs". Every item must correspond to a line of the
assessment criteria; an item without a criterion, or a criterion without an item,
is a defect.

The **worked example** contains a **complete worked artifact**, not a description
of intent: a whole SQL dump of the schema with data and a check query, a genuine
screenshot of the tool, a working link to a sample repository, a real fragment of
logs. The example is built on its own subject domain (for example, "timetable of a
university of applied sciences"), different from the learners' variants, so that
it cannot be submitted as one's own work.

If part of the example is an external link, give a stable address and check it in
fact, not from memory.

---

# Part 5. Characteristics of the modes

**Exercise.** The product and the way it is checked are unambiguous. Variants of
the task, if any, refer to the source of variants and to the comparability rule;
the allocation of variants to learners remains operational context and is not
copied into the repository.

**Laboratory.** In addition: prerequisites for hardware, software and data with
versions; applicable safety measures and the laboratory rules of the faculty; the
procedure for resetting and restoring the workstation; sanctioned alternatives
when equipment is unavailable. State the permitted limits of the experiment and
what to do in case of deviation.

**Seminar.** In addition: mandatory preparation with specific sources; the
structure of the discussion with timing and roles; evidence linked to learning
outcomes for each participant, not for the group as a whole; moderation rules and
the basis for assessing oral contributions.

**Separate material for the educator from material for the learner** when
disclosure would destroy validity: keys, weighted criteria inside the task,
expected typical errors, indicative time per stage.

---

# Part 6. Requirements for a published collection

Applies when the artifact is prepared as a published collection (Part 1).

## Mandatory structural parts

1. **Title page** with author(s), module, degree programme, faculty, Hochschule
   Fulda, edition and year, and the AI-use statement at the bottom.
2. **Abstract** — 500–600 characters including spaces, describing purpose,
   content and audience.
3. **List of abbreviations, symbols and special terms** — where needed, before the
   table of contents, alphabetical; standard and generally known abbreviations are
   not included.
4. **Table of contents** — headings verbatim as in the text, with page numbers.
5. **Introduction** — 1–2 pages: the problem and its link to the practical tasks;
   the role of the module in the programme; the aim of the collection; an overview
   of its parts; the intended readers.
6. **Main part** — corresponding to the purpose of the publication; numbered
   chapters, each with a consistent internal structure (for a laboratory manual:
   objectives, background, procedure, deliverables, review questions, worked
   example).
7. **References** — in two separate lists: **works cited** (every entry MUST be
   cited in the text) and **further reading**, in the citation style required by
   the faculty or the module (for example, APA 7th edition or IEEE), applied
   consistently.

## Release procedure

Writing → check for originality and correct attribution → review by a colleague
named by the module coordinator → decision of the module coordinator → where the
collection is issued through a publisher or the university's publication
service, that service's procedure (ISBN, imprint, licence) → introduction into
teaching. If the faculty has its own procedure, it takes precedence.

Do not invent decisions, dates or ISBNs. If a decision has not yet been taken,
leave placeholder fields and mark the state as "not released".

## Layout

- A4, a legible sans-serif or serif typeface at 11–12 pt, line spacing 1.15–1.5,
  margins of at least 2.5 cm, page numbers in the footer — unless the faculty's
  corporate design prescribes otherwise; follow the Hochschule Fulda corporate
  design where it applies.
- Headings use a consistent numbering scheme (1, 1.1, 1.1.1).
- Accessible document structure: real headings, alternative texts for figures,
  tagged PDF on export.

## Figures, tables, references

- Tables and figures are numbered consecutively, with captions `Table 1. Title`
  and `Figure 1. Title`. Units of measurement are mandatory.
- Under a table or figure, a provenance line: `Source: [1].`, `Source: [1, p. 55].`,
  `Source: compiled from [1; 3].`, `Source: the author's own work.`
- An illustration occupying more than 75 % of a page goes into an appendix.
- **Scanned tables, figures and formulas are not permitted.** A screenshot of a
  tool is not a scan and is permitted as a figure with a caption and a source.

---

# Part 7. Assessment, integrity and AI

- Assessment criteria are given point by point and add up to the announced
  maximum; the scale MUST match the weight in the examination announcement, and
  any conversion to the German grade scale is the one the examiner announced.
- State the assessment category (*Studienleistung*, *Prüfungsvorleistung* or part
  of a *Prüfungsleistung*) exactly as announced; never change it in the sheet.
- Policies on deadlines, late submission and retakes are not rewritten — they are
  referenced as sections of the course syllabus and the ABPO/SPO.
- Academic-integrity rules are formulated for the specific product of this
  exercise: what counts as independent work, what is permitted reuse of the
  worked example, what is plagiarism; written submissions carry the declaration of
  independent work (*Eigenständigkeitserklärung*) where the examiner requires it.
- Permitted use of AI by learners is formulated just as specifically, consistent
  with the examiner's AI rules: where it is permitted, how it is declared, what is
  not accepted as a result.
- Accessibility: a text alternative for every content image, legible code
  fragments, sanctioned alternatives for an unavailable environment; approved
  disadvantage compensation is applied as granted by the examination board.

---

# Part 8. Verification

Verify the procedure from the stated starting conditions, not from your own
familiarity with the tools: run the procedure from a clean state, record the
actual result of each step and the tool versions on which the check was made. A
topic or command list is incomplete.

Record criterion-level evidence with addresses — section, step, deliverables
item, variant or system record. Technical creation, publication, readback or the
absence of visual defects do not prove pedagogical readiness.

`ready for use` is permitted only when every applicable criterion has evidence,
the educator's authorised decision has been obtained, and the external state and
the registry are synchronised.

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

## Pre-handover checklist

- [ ] The mode (exercise / seminar / laboratory) is chosen explicitly and maintained
- [ ] The material contains no process details: repository paths, requirement IDs, draft status, meta-text on alignment or explanations of the author's method
- [ ] The content covers the corresponding content item of the module description; the check is recorded
- [ ] Material outside the module boundary has been removed; checked by full-text search
- [ ] Every DLO of the session is named together with the MLO it serves
- [ ] All sections of the structure in Part 2 are present, in the given order
- [ ] Module title, assessment category, weight, deadline and LMS address are current and consistent with the examination announcement and the course syllabus
- [ ] The author is named with academic title, role, faculty and Hochschule Fulda
- [ ] The background refers to specific lecture materials
- [ ] The objective is stated as a practical capability, not as a list of topics
- [ ] The input artifact from the previous exercise is named explicitly
- [ ] Every step names the tool, the action in it and an observable result
- [ ] Typical errors are given verbatim together with the recovery action
- [ ] Sanctioned alternatives for an unavailable environment are named
- [ ] There are no credentials in commands, URLs or examples
- [ ] Every deliverables item is verifiable and has a corresponding assessment criterion
- [ ] The worked example contains a complete artifact, not a description of intent
- [ ] The example is built on a subject domain different from the learners' variants
- [ ] For a laboratory: hardware, versions, safety, reset and recovery
- [ ] For a seminar: preparation, protocol, individual evidence, moderation
- [ ] Educator material is separated where disclosure destroys validity
- [ ] The criteria points add up to the announced maximum
- [ ] Integrity and AI-use rules are formulated for this product and match the examiner's rules
- [ ] Every source has a stable address; addresses have been checked in fact
- [ ] For a collection: title page, abstract, abbreviations, contents, introduction, main part, two reference lists
- [ ] For a collection: every entry in the works-cited list is cited in the text, in one consistent citation style
- [ ] For a collection: layout, accessibility, numbering, publication details
- [ ] For a collection: table and figure captions with a "Source:" line; no scanned objects
- [ ] For a collection: the state of the release procedure is recorded without invented decisions
- [ ] The procedure has been run from a clean state; evidence is recorded step by step
- [ ] The AI-use statement is at the bottom of the title page
