# Routing of Educational Artifacts

This profile determines the executor of a task; it does not duplicate the
normative requirements of the edition, whose sources remain `specification.md`
and the single `checklists/requirements.md`.

## Normative boundary

Apply the version of law and of Hochschule Fulda's statutes that is in force for
the cohort concerned and that is named among the edition's authoritative
sources. Do not present a recommendation, a local practice or a tool's format as
a legal requirement. For a module at Hochschule Fulda the baseline is the
Hessian Higher Education Act (*Hessisches Hochschulgesetz*, HessHG), the
accreditation framework (*Studienakkreditierungsstaatsvertrag* and the Hessian
accreditation ordinance, with the *Qualifikationsrahmen für deutsche
Hochschulabschlüsse*), the *Allgemeine Bestimmungen für Studien- und
Prüfungsordnungen der Hochschule Fulda* (ABPO), the programme's *Studien- und
Prüfungsordnung* (SPO) with its module handbook, and the university's guidance on
teaching and examining with generative AI. If the procedure of the faculty
(*Fachbereich*) for amending a module description or approving material has not
been provided, mark the gap; do not invent an approval procedure.

## Classes and executors

| Artifact type | Examples | Executor |
|---|---|---|
| `course-document` | module description (*Modulbeschreibung*), course syllabus for the semester, examination announcement | `/edu-spec:develop-course-document` |
| `lecture` | lecture notes, extended outline, slide deck, speaker notes | `/edu-spec:develop-lecture` |
| `guided-activity` | exercise (*Übung*), seminar or laboratory session | `/edu-spec:develop-guided-activity` |
| `assignment` | individual or group assignment, case, set of variants | `/edu-spec:develop-assignment` |
| `assessment` | examination, rubric, test, written exam (*Klausur*), answer key | `/edu-spec:develop-assessment` |
| `learning-resource` | study guide, worked example, handout, resource catalogue | `/edu-spec:develop-study-aid` |
| `assessment-tooling` | tool for reviewing submitted work (a `check-report-*` skill in the course's marketplace plugin for Claude Code and Codex) | `/edu-spec:develop-assessment` |

Route by pedagogical function, not by file format. If a result combines classes,
split it into separate tasks and separate evidence.

## Task contract

Every task that creates or changes an artifact must contain, or unambiguously
inherit: `Artifact type`; the exact `Executor`; one specific artifact or an
atomic set; the IDs of the applicable `IR`, `CC` and `requirements.md` items
without copying their text; the system of record and the target ID/path; the
expected evidence and where it is recorded; the role that takes the final
decision. Do not hide several independently verifiable lectures, sessions or
variants under one undecomposed checkbox.

## States and evidence

In the "Requirement quality" section of `requirements.md`, the `[X]` mark means
the quality and presence of a requirement, not the conformance of the produced
artifact; conformance is recorded separately, in the "Result conformance"
section, and only with specific evidence. Technical creation, publication,
readback, the presence of text or the absence of visual defects do not prove
pedagogical readiness either.

The specialised skill collects, for each applicable criterion, actual evidence
with an address: page, section, slide, speaker notes, task, variant or system
record. `ready for use` is permitted only when every applicable criterion has
evidence, the authorised decision has been obtained, and the external state and
the registry are synchronised.
