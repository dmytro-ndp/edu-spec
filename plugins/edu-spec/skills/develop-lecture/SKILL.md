---
name: "develop-lecture"
description: "Create or update a lecture package fit for the educator: narrative, visual slide forms, script, speaker notes, claim-level sources, timing, accessibility and visual inspection."
---

# Developing a Lecture

Read [artifact routing](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md) and the
project constitution. Use the appropriate presentation/document skill; preserve
the required native format and authorized external-write path.

Read applicable IDs from `specification.md` and the single `checklists/requirements.md`.
Resolve audience, scheduled time, outcomes, topic sequence, prerequisites,
follow-on activity/assessment, language, accessibility and source policy. Do not
invent missing normative facts. The lecture is written in academic English.

**Before starting, check the lecture against the corresponding content item of the
module description** (and the semester course plan, where one is published), not
merely against the form of other lectures. The module description sets the
mandatory content; if the topic calls for "origins", "comparison" or "selection
criteria" and the slides lack them, the lecture is incomplete, however well the
notes are written. Record the check "topic → slides".

**Respect the boundary of the module.** Read the requirements that state which
content belongs to another module of the programme, and do not leave it in the
material. The boundary usually runs not along the topic but along the role: for
example, a data language, the consoles and the graphical interfaces of a DBMS stay;
the development of application clients does not. Check with a full-text search for
the excluded terms, not by random inspection.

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

Distinguish the outcome levels. **MLO** come verbatim from the module description
in the module handbook (supporting the programme's **PLO**) and are never
renumbered or rephrased. **DLO** are the constitution's and specification's
methodological decomposition and must each trace to at least one MLO. A lecture
may be steered by DLOs, but every DLO it declares must name the MLO it serves;
never present DLOs as the module's normative outcomes.

---

# Part 1. Narrative

Build a teachable narrative, not a slide inventory. Supply enough substance for
the scheduled session.

## Three rules (Dan Roam, *Show and Tell*)

1. **Tell the truth.** Do not embellish, do not promise what the lecture does not
   deliver, and mark limits and unknowns. Honesty gives confidence and earns the
   audience's trust.
2. **Tell it with a story.** A story makes the complex understandable and ideas
   memorable.
3. **Show it with a picture.** An image lets the audience see what you mean.

Roam distinguishes four forms: a **report** presents facts, an **explanation**
teaches a new understanding or skill, a **pitch** recommends a solution to a
problem, and a **drama** changes how the audience sees the world. An academic
lecture is above all an **explanation**; a report without explanation turns a
lecture into a list of definitions.

## Dramaturgy of the lecture

- Start with **tension**, not a definition: a problem that existing means do not
  solve, a real incident, a question the audience cannot answer.
- Move from "as it is" to "as it could be" and back — the alternation creates
  momentum.
- Give the **resolution** and show its price: in engineering there is no choice
  without a trade-off.
- End by returning to the initial tension: the audience must feel the question is
  closed.
- Change mode every 10–15 minutes: a question, a micro-activity, a worked example.

## Concreteness

An abstraction without an example is not remembered. Every content block needs:

- **The history of the question**: who created it, when, and because of which
  limitation. A date, a name, an organisation and a number make the material
  tangible.
- **A link to reality**: a documented case, a real system, real figures. A
  documented incident teaches better than ten abstract warnings.
- **A shown example**: a genuine fragment of a schema, document, query or
  configuration — not an example retold in words.
- **An interesting fact**: something the audience will retell to someone after
  class.

## Light humour

A well-placed joke relieves fatigue in the middle of a session and holds
attention. Put it in the notes as a separate element, so that the educator decides
according to the state of the audience. The joke must relate to the topic and must
not be at anyone's expense.

---

# Part 2. Slide form

**A slide supports the explanation; it is not its text.** If a slide can be read
aloud without the lecture suffering, it is a handout, not a slide.

## Principles of instructional design (Richard Mayer)

These are evidence-based principles of multimedia learning, and they directly
determine the form of a slide:

- **Coherence** — extraneous words, images and sounds harm learning: everything
  that does not serve understanding is removed.
- **Signaling** — highlight what structures the material: headings, labels,
  emphasis.
- **Redundancy** — people learn worse when they hear and read the same text at
  the same time. This is the main argument against a slide full of sentences: the
  educator speaks, the slide shows.
- **Segmenting** — complex material is presented in learner-paced segments.

Practical consequence: **the slide carries structure, comparison, diagram,
example and number; the educator speaks the sentences**.

## Slide typology

| Type | When to use | Form |
|---|---|---|
| Definition | A new term is introduced | Term, expansion, one sentence of essence, example |
| Comparison | Two to four options with different trade-offs | **Table**: object / criterion / consequence |
| Process diagram | A sequence of steps or a data flow | Boxes with arrows, 3–5 nodes |
| Classification | Parallel categories | Columns or a table |
| Worked example | An abstraction needs embodiment | A genuine fragment of a schema, JSON, query |
| Timeline | Development of the question, origins | Time axis or a "year / event / what changed" table |
| Before / after contrast | Demonstrating the limit of capabilities | Two blocks side by side with concrete values |
| Key message | Consolidating the conclusion of a block | One sentence, layout `MAIN_POINT` |
| Section divider | Transition between topics | Topic title only, layout `SECTION_HEADER` |

**Defect indicator**: a block consisting only of a heading and a bulleted list in
a row. If a block contains no table, diagram or worked example, the block is
designed wrongly. A benchmark from working academic presentations is roughly one
visual object per slide.

## Headings

Nominal. No slogans and no explanation after a colon — the heading names the
slide's topic rather than proclaiming a thesis.

- Correct: `Aggregation framework`, `Aggregate boundary`, `Similarity metrics`
- Incorrect: `Aggregation framework: computing next to the data`, `A reliable DB starts with guarantees`

The exception is a "key message" slide, where the thesis is the content.

## Density

- Up to 6 lines of body text; 4–5 is better.
- A line is a point, not a complex sentence. Benchmark: up to 10–12 words.
- One slide — one idea. Two ideas mean two slides.
- Long explanations, examples and figures go into the speaker notes.

## Content must match the heading

Do not overload a slide with unrelated material. If a slide is devoted to a
comparison and half of its lines define unrelated abbreviations, the slide has
lost its topic. Definitions belong where the term is first introduced and are
referred to afterwards.

---

# Part 3. Language and terminology

**This is a teaching lecture, not a product presentation.** Write in academic
English (British or American spelling, applied consistently across the module).

- **Every abbreviation is expanded at its first appearance on a slide**, not only
  in the notes: `HNSW (Hierarchical Navigable Small World)`, `ANN (approximate
  nearest neighbour)`. Where a German term is established in the module handbook
  or in professional practice in Germany, give it in italics at first use.
- **Definitions are woven into the explanation**, not collected into a glossary.
- **Use the established academic vocabulary of the field.** Do not invent or
  borrow exotic or rare words where an established term exists.
- **Keep wording logically precise.** Check that conjunctions do not create a
  false classification: "vector databases **and** Qdrant" places a product in one
  row with a class of systems; correct is "using Qdrant as an example". Such an
  error may be inherited from a normative document — then correct the document
  (through the proper procedure) and the derived materials.

---

# Part 4. Sources

Map every externally verifiable claim and non-original visual to its specific
source in the slide or notes. A repeated bibliography without claim-level or
visual-level mapping is not evidence.

- Minimum metadata: author or organisation, title, **stable web address**, version
  or date, and access date for changeable online material. A reference without an
  address is not verifiable.
- Check against the primary source: official documentation, a paper, the
  company's own post-mortem. A blog retelling does not replace the primary source.
- Check **in fact**: open the page. If the documentation has changed its
  structure, record the address after the redirect.
- **Mark original pedagogical constructions and synthetic examples separately** —
  they have, and need, no reference.
- Do not carry over an inherited bibliography mechanically: keep only what
  supports the new material, and add sources for the new content.
- Third-party images and excerpts shared through the LMS must be licensed or
  covered by the German teaching exception (UrhG § 60a) and attributed.

---

# Part 5. Speaker notes

For the educator's package, every content slide needs notes fit for conducting the
session:

- the purpose of the slide and its place in the narrative;
- the explanation the educator speaks (what is not on the slide);
- an example, demonstration or micro-activity with its stated pedagogical purpose;
- the transition to the next slide;
- realistic timing;
- claim-level mapping of sources to specific statements;
- where needed, a text alternative to a diagram for accessibility;
- optionally, a joke for relief as a separate element.

The sum of the timings must match the scheduled duration of the session (at
Hochschule Fulda a teaching unit is normally 90 minutes, i.e. two 45-minute
periods; use the unit fixed in the edition).

---

# Part 6. Technical pitfalls and inspection

## Google Slides pitfalls on a dark theme

- **A new table has dark text by default** — illegible on a dark background.
  After `createTable`, set a light text colour in **every** cell and the header
  fill. Inherited tables usually take their colour from the theme and are already
  legible — check rather than restyle blindly.
- **Dark text is never used in a dark theme.** After any series of edits, scan all
  text runs for explicitly dark colours and for cells without a set colour: a cell
  without a colour inherits the default dark, not the theme colour.
- **An interrupted batch leaves a half-applied object.** If a batch failed midway,
  a table may have been created without style and a shape without fill or text.
  After every error, check the actual state of the slide rather than assuming that
  nothing was applied.
- **`updatePageElementTransform` with `applyMode: ABSOLUTE` and `scaleX: 1` breaks
  box widths**: the actual width is set by the scale from the base size. Compute
  `scaleX = required width / base size`.
- **Nested markdown styles are not carried over**: backticks inside a bold run
  reach the slide as literal characters.
- **An `objectId` must be at least 5 characters long.**
- These defects are **not visible in the API readback** — only on the render.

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

## Mandatory inspection

Render the exact candidate and inspect every slide for legibility, clipping,
overlap, contrast, hierarchy and instructional value. Perform an
instructor-usability pass against scheduled duration: the instructor must be
able to conduct the lecture without inventing missing explanations or
researching its core content.

Record criterion-level evidence with slide/note addresses. Never infer
`ready for use` from slide count, text, URLs, visual cleanliness, publication or
API readback. Missing substantive, source, accessibility, visual or approval
evidence keeps the lecture incomplete.

## Pre-handover checklist

- [ ] The content covers the corresponding content item of the module description; the "topic → slides" check is recorded
- [ ] The material contains no process details: repository paths, requirement IDs, draft status, meta-text on alignment or explanations of the author's method
- [ ] Material outside the module boundary has been removed; checked by full-text search
- [ ] The narrative has tension, resolution and a return to the initial question
- [ ] There is a history of the question, a link to reality and an interesting fact
- [ ] Every block has at least one table, diagram or worked example
- [ ] No slide has more than 6 lines of continuous text
- [ ] Headings are nominal, without slogans
- [ ] Every abbreviation is expanded at its first appearance on a slide
- [ ] Definitions are woven into the explanation, not collected into a glossary
- [ ] The vocabulary is the established academic terminology of the field, in consistent academic English
- [ ] Wording is logically precise, without false classifications
- [ ] Every source has a stable web address and an access date
- [ ] The author's own constructions and synthetic examples are marked
- [ ] The notes contain purpose, explanation, example, transition and timing; the timings add up
- [ ] The presentation has been exported and **inspected page by page**, not read through the API
- [ ] The contrast of table and diagram text has been checked on the render
- [ ] The AI-use statement is at the bottom of the title slide
