---
name: "develop-study-aid"
description: "Create or update study guides, handouts, worked examples, case collections, illustrations and curated catalogues of learning resources."
---

# Developing a Learning Resource

Read [artifact routing](${CLAUDE_PLUGIN_ROOT}/references/educational-artifact-routing.md), the
project constitution, applicable IDs in `specification.md`, and the single
`checklists/requirements.md`. Use this for a reusable explanatory/reference
resource that is not a lecture, guided activity, assignment, assessment or
normative module document.

State the outcome level explicitly. **MLO** are the verbatim learning outcomes of
the module description (supporting the programme's **PLO**); **DLO** are the
constitution's and specification's decomposition and must each trace to at least
one MLO. A resource may be organized around DLOs, but its declared alignment must
reach MLOs.

Define users, learning purpose, scope, prerequisites, intended use, alignment
and accessibility. Provide accurate explanation, appropriate worked examples or
cases, navigation, terminology and boundaries.

Map claims and non-original media to specific sources; distinguish authoritative,
recommended, illustrative, inherited and synthetic content. Verify licenses
(including German copyright rules for teaching, UrhG § 60a, where material is shared
through the LMS), attribution and practical access. Inspect the exact distributed format using the
relevant artifact skill.

Record criterion-level evidence by page, section, item or asset. Publication or
technical readability does not establish `ready for use`; missing accuracy,
source, access, accessibility or authorized-review evidence keeps it incomplete.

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

