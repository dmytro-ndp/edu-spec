---
name: "develop-course-document"
description: "Create or update a normative module document at Hochschule Fulda — a module description for the module handbook, a course syllabus for the semester or an examination announcement — with source traceability and within the approval boundaries set by the faculty and the examination regulations."
---

# Developing a Normative Module Document

Read [artifact routing](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md) and the
project constitution. Use this skill for a module description, a course syllabus
for the semester, or an examination announcement; use another specialized skill
for teaching materials.

Read applicable IDs from `specification.md` and the single `checklists/requirements.md`.
Treat the statutory framework, the ABPO, the programme's SPO, the module handbook,
the study plan and the announcements of the examination board as authoritative
according to the source register. Do not infer missing outcomes, workload,
examination rules, approval bodies, signatures or effective dates from inherited
examples.

The outcome list of a normative document consists of **MLOs** only, reproduced
verbatim from the module description, with any codes and wording unchanged; the
**PLOs** the module supports may be cited verbatim from the programme. **DLOs** —
the methodological decomposition defined by the constitution and the
specification — MUST NOT appear as the module's outcomes here, even when an
edition task asks for them; treat such a task as defective and escalate instead
of substituting. If the module handbook is unavailable or in draft, record the
gap; never fill it with DLOs.

Preserve the institution-required structure. Separate authoritative facts,
educator-authored detail and unresolved gaps. Confirm alignment among purpose,
outcomes, content, teaching formats, workload, examination, criteria and
evidence. Use the document-specific skill and authorized system of record.

A technically valid file is not an approved normative document. Record an
addressable fact for every applicable criterion and leave status incomplete
when an authoritative source or authorized approval is absent.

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

---

# Part 1. Document types and who decides

| Document | What it is | Who decides | What this skill may do |
|---|---|---|---|
| **Module description** (*Modulbeschreibung*) | the module's entry in the module handbook, an annex to the SPO; defines its formal identity | the faculty (*Fachbereich*) through its procedure for amending the SPO and module handbook; substantial changes may affect accreditation | draft a **proposed amendment** with a side-by-side comparison; never present it as in force |
| **Course syllabus for the semester** | the learner-facing plan of the course in the current semester, published in the LMS | the module coordinator / examiner, within the module description | draft and update it |
| **Examination announcement** | the binding details of the examination for the semester: form (where the SPO offers a choice), scope or duration, permitted aids, AI rules, grading and its conversion, dates | the examiner, within the ABPO/SPO and the deadlines they set; dates and registration are administered by the examinations office | draft it for the examiner's decision |

Never mix the three. A course syllabus quotes the module description and the
examination announcement; it does not change them.

---

# Part 2. Sources of truth

| Source | Role |
|---|---|
| ABPO in the version that applies to the cohort | institution-wide rules: modules and ECTS, examination types, grading scale, retakes, deadlines, deception, disadvantage compensation, examiners |
| Programme SPO (*Besondere Bestimmungen*) with the module handbook and study plan | programme-specific rules, qualification objectives (PLOs), module descriptions (MLOs, credits, workload, examination) |
| Announcements of the examination board and the faculty | semester-specific rules and deadlines |
| Hochschule Fulda guidance on teaching and examining with generative AI (*Prüfen in Zeiten von generativer KI*) and the university's rules of good scientific practice | basis for the AI and integrity sections |
| The previous version of the document | an **illustration of form**, never a reference for content |

Cite every source with version and effective date. Several ABPO and SPO versions
can be in force for different cohorts: determine which one applies before
reading a value. If a required source is missing, **ask for the file**, record the
gap in the review notes and do not invent content. If there is no answer, say
"I do not know".

---

# Part 3. Module description: fields and rules

Follow the field order of the programme's module handbook exactly. Typical fields,
in line with the KMK structural guidelines and the accreditation framework, are:

1. module number and title (in the languages the handbook uses);
2. module coordinator and teaching staff;
3. module type (compulsory, compulsory elective, elective) and usability in other
   programmes (*Verwendbarkeit*);
4. semester of study, frequency of offer (winter/summer semester), duration;
5. ECTS credits and workload: total hours, contact hours (SWS) and self-study;
6. teaching formats and their SWS (lecture, exercise, seminar, laboratory/practical,
   project, tutorial);
7. language of instruction and of examination;
8. prerequisites: formal (as set in the SPO) and recommended;
9. learning outcomes (MLOs) and their contribution to the programme's
   qualification objectives (PLOs);
10. content;
11. examination: type of *Prüfungsleistung*, duration or scope, graded or
    pass/fail; *Studienleistung* and *Prüfungsvorleistung* where provided;
12. requirements for awarding credits and the weight of the module grade in the
    final grade;
13. literature.

Rules:

- **Learning outcomes** are formulated as observable achievements ("Students are
  able to …") at the level of the degree in the HQR (bachelor or master), cover
  knowledge, skills and competences, and are assessable by the stated examination
  form (constructive alignment). Existing MLOs are quoted verbatim; new wording is
  only ever a proposed amendment.
- **Workload arithmetic** must close: credits × hours per credit (the value fixed
  in the ABPO/SPO) = contact hours + self-study; contact hours = SWS × the number
  of teaching weeks used by the faculty. Show the calculation in the review notes,
  not in the document.
- **Examination form** must be one the ABPO/SPO permits for this module. If the
  SPO allows a choice, the module description names the permitted alternatives,
  and the choice belongs in the examination announcement.
- **Do not mix levels.** Content items are not outcomes, and outcomes are not
  examination criteria. DLOs never appear in the module description.

---

# Part 4. Examination and grading

- **Grading scale.** Graded examinations use the German scale of the applicable
  ABPO: 1.0–5.0 with intermediate grades formed by ±0.3 (0.7, 4.3, 4.7 and 5.3
  excluded); 4.0 is the lowest pass grade; quote the ABPO's verbal descriptors
  (*sehr gut*, *gut*, *befriedigend*, *ausreichend*, *nicht ausreichend*) with
  their English equivalents. Confirm every value against the applicable version.
- **Points-to-grade conversion.** Where an examination is marked in points, the
  examiner announces the conversion table. The table covers the full range of
  points, is monotone, has no gaps or overlaps, states the pass threshold
  explicitly and uses only permitted grade values. Never invent thresholds:
  propose them to the examiner and mark them as a decision pending.
- **Module grade.** If the SPO forms the module grade from several components,
  state the weights exactly as the SPO does and check that they sum to 100 %.
- **Coursework and prerequisites.** A *Studienleistung* is pass/fail and does not
  enter the grade; a *Prüfungsvorleistung* must be passed before admission to the
  examination. State the criteria for passing each.
- **Retakes, deadlines and withdrawal** are quoted from the ABPO/SPO, not
  paraphrased from memory.
- **Disadvantage compensation** (*Nachteilsausgleich*) is applied on application
  to the examination board; the document refers to the procedure and never grants
  or refuses it.
- **Integrity.** Written work carries the declaration of independent work
  (*Eigenständigkeitserklärung*), extended by the AI declaration the examiner
  requires. Suspected deception is handled under the ABPO by the examiner and the
  examination board.

---

# Part 5. Course syllabus for the semester

Structure:

1. **Header**: module title and number, degree programme, semester, examiner(s)
   and teaching staff with contact details, LMS course link.
2. **Course description**: a short summary of the module's purpose and place in
   the programme.
3. **Learning outcomes**: the MLOs verbatim; where helpful, the PLOs they support.
4. **Schedule**: week or date, topic, teaching format, preparation and follow-up
   work; consistent with the module content and the academic calendar.
5. **Workload guidance**: how the module's ECTS workload is distributed across
   contact time, self-study, coursework and examination preparation.
6. **Assessment**: the examination as announced (form, scope/duration, date or
   period, permitted aids), coursework and prerequisites, the grading scale and
   the conversion table, the retake regime.
7. **Policies**: attendance (only where the SPO prescribes compulsory attendance
   for a format), deadlines and late submission, academic integrity and the
   declaration of independent work, **use of AI** (what is permitted, what must
   be declared, what is prohibited — consistent with the examiner's announcement
   and the Hochschule Fulda guidance), accessibility and disadvantage
   compensation, communication.
8. **Literature and resources**: required and recommended, with full
   bibliographic data and stable links; prefer editions available through the
   Hochschule Fulda library.

Check consistency throughout: description ↔ MLOs ↔ schedule ↔ assessment ↔
conversion table ↔ examination form in the module description ↔ workload.

---

# Part 6. Language and sources

- Write in academic English. Give the German name of a legal or institutional
  instrument in italics at first use (for example, *Prüfungsordnung*), and quote
  binding German wording verbatim with an English rendering beside it.
- Expand every abbreviation at first use (ABPO, SPO, ECTS, SWS, HQR).
- Literature: complete bibliographic data (author, title, edition, publisher,
  year), stable URL or DOI for online sources; prefer current editions and
  primary sources; split into required and recommended.
- Course data (language, teaching staff, LMS page, communication channels) are
  actual values, never inherited from an example.

---

# Part 7. How to report on a review

- Begin with **a short statement of what is at issue**.
- Proceed **step by step**, in the order of the document's fields.
- For every discrepancy found, explain its essence **briefly and politely**, **cite
  the source** (file, section or paragraph of the ABPO/SPO, page of the module
  handbook) and propose a correction as a **two-column table** — "Current" /
  "Proposed", with the **differences in bold**.
- If several readings are plausible, give the **two most likely**.
- If data are missing, **ask for them** rather than inventing; if there is no
  answer, say "I do not know".
- **Cite a source for every statement.**
- Before handing over, check the answer for correctness, logical errors, gaps and
  bias.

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

- [ ] The document type is clear (module description proposal / course syllabus / examination announcement), and the decision-maker is named
- [ ] The applicable ABPO and SPO versions are identified for the cohort and cited with effective dates
- [ ] The fields and their order follow the programme's module handbook
- [ ] Module number, title, type, semester, frequency, duration and language match the module handbook
- [ ] MLOs are quoted verbatim; PLOs, if cited, are quoted verbatim; no DLOs appear
- [ ] Workload closes: credits × hours per credit = contact hours + self-study; SWS match the teaching formats
- [ ] The examination form is permitted by the ABPO/SPO; a choice between alternatives is left to the examination announcement
- [ ] The grading scale and descriptors match the applicable ABPO; only permitted grade values are used
- [ ] The points-to-grade conversion is complete, monotone, without gaps or overlaps, with an explicit pass threshold, and is marked as the examiner's decision
- [ ] Module-grade weights match the SPO and sum to 100 %
- [ ] Coursework and examination prerequisites are distinguished from the graded examination, each with pass criteria
- [ ] The AI policy matches the examiner's announcement and the Hochschule Fulda guidance; the declaration of independent work is referenced
- [ ] Disadvantage compensation refers to the examination-board procedure
- [ ] The schedule is consistent with the content and the academic calendar
- [ ] Literature has complete bibliographic data and stable links
- [ ] Every fact has an addressable source; gaps are recorded, not filled by guesswork
- [ ] The material contains no process details: repository paths, requirement IDs, draft status, meta-text on alignment or explanations of the author's method
- [ ] The AI-use statement is at the bottom of the first page
