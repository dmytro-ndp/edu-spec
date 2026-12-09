# Edu.Spec — Module Lifecycle at Hochschule Fulda

A Claude Code plugin that adapts [GitHub Spec Kit](https://github.com/github/spec-kit)
to the specification-driven development and maintenance of a module (*Modul*) of
a degree programme at Hochschule Fulda – University of Applied Sciences:
principles, specification, plan, tasks, development of artifacts, consistency
checking and completion of an edition.

The `edu-spec:*` namespace separates the educational lifecycle from the
software-oriented commands of upstream Spec Kit.

## No dependency on the `specify` CLI

The plugin is self-contained. Templates and scripts are bundled, template
resolution is performed by the plugin itself, and no external process is
started. Installing `specify-cli` is not required.

## Installation

```bash
claude plugin marketplace add git@github.com:dmytro-ndp/edu-spec.git
claude plugin install edu-spec@dmytro-ndp
```

From a local copy (changes are picked up without pushing):

```bash
claude plugin marketplace add ~/projects/edu-spec
claude plugin install edu-spec@dmytro-ndp
```

## Skills

### Lifecycle core

| Invocation | Role |
|---|---|
| `/edu-spec:principles` | durable engineering-methodological principles of the module; complements but does not replace the module description |
| `/edu-spec:specify` | specification of one substantial change (an edition), organised around Educational Needs |
| `/edu-spec:clarify` | resolution of material ambiguity in the specification before planning |
| `/edu-spec:checklist` | requirement-quality checklist for a specific edition |
| `/edu-spec:plan` | edition plan: artifacts, systems of record, traceability, educator decision points |
| `/edu-spec:tasks` | tasks in dependency order |
| `/edu-spec:analyze` | non-destructive consistency analysis of `specification.md` / `plan.md` / `tasks.md` |
| `/edu-spec:develop` | development orchestrator: delegates tasks to specialisations and stops at human decisions |
| `/edu-spec:complete` | reconciliation of the produced work against the specification and appending of open tasks; the work itself is done by `develop` |

The order of the table is the order of the edition lifecycle.

### Artifact development

| Invocation | Role |
|---|---|
| `/edu-spec:develop-course-document` | module description, course syllabus for the semester, examination announcement |
| `/edu-spec:develop-guided-activity` | exercise, seminar or laboratory session: procedure, worked example, outputs, assessment |
| `/edu-spec:develop-lecture` | lecture package: narrative, slides, notes, timing, accessibility |
| `/edu-spec:develop-assignment` | individual, group, case-based and variant-based assignments |
| `/edu-spec:develop-assessment` | assessment instruments, rubrics, answer keys, and tools for reviewing submitted work |
| `/edu-spec:develop-study-aid` | study guides, handouts, worked examples, resource catalogues |

## Institutional frame

The plugin is bound to the German higher-education system as practised at
Hochschule Fulda: the module handbook defines the formal identity of the module,
the ABPO and the programme's SPO govern examinations and grading (German scale
1.0–5.0), and every artifact is written in academic English. The canonical
mapping of German instruments to the terms used in the skills is kept in
[`references/educational-component-lifecycle.md`](references/educational-component-lifecycle.md).
The plugin cites these instruments but does not copy their values: the applicable
versions are supplied by the course repository and read at run time.

## Contract with the course repository

The plugin holds no data about a particular module: the repository in which it is
invoked supplies it. The course repository provides:

| Path | Purpose | Required |
|---|---|---|
| `.specify/memory/constitution.md` | principles of the module | created by `/edu-spec:principles`; needed before `/edu-spec:plan` |
| `.specify/feature.json` | pointer to the active edition (`feature_directory`) | yes |
| `specs/<edition>/` | `specification.md`, `plan.md`, `tasks.md`, `checklists/`, `reviews/`, `provenance/`; editions created earlier may hold `spec.md` instead of `specification.md` | yes |
| `artifacts/registry.yaml` | artifact registry with stable identifiers | by course convention |
| `.specify/templates/<name>-template.md` | local override of a template, e.g. `plan-template.md` | no |
| `.specify/extensions.yml` | `before_*` / `after_*` hooks | no |

The environment variable `SPECIFY_FEATURE_DIRECTORY` overrides `.specify/feature.json`.

## Template resolution

Two-stage, without external processes:

1. `<repository>/.specify/templates/<name>-template.md` — the course override;
2. `${CLAUDE_PLUGIN_ROOT}/templates/<name>-template.md` — the bundled copy.

If neither exists, an error names both paths checked. Five templates are bundled:
`specification`, `plan`, `tasks`, `checklist`, `constitution`. For the
specification, the legacy override `.specify/templates/spec-template.md` is also
honoured when no new one exists.

Separately, `templates/artifact-registry-template.yaml` is a starter for
`artifacts/registry.yaml` in a new course repository. It is copied by hand during
initial setup; `resolve_template()` does not look it up.

## Scope of applicability

The plugin carries the institution-wide frame of Hochschule Fulda and nothing
specific to a single module. Material tied to a particular module — its module
description, the examiner's grading scheme, rubrics, and tools for reviewing
student work in that module — belongs in the plugin of the corresponding course,
not here.
