<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Project Principles

- **Status:** Foundational normative document proposal; effective after adoption into `main`.
- **Primary edition:** Russian.
- **Additional edition:** [Русская версия](../PROJECT_PRINCIPLES.md).
- **Document version:** 0.1.
- **Date:** 2026-12-07.

> The Russian edition is the primary and authoritative text. This English edition is a standalone translation and must preserve the same meaning, requirements, and limitations.

## 1. Purpose and scope

This document defines the mandatory principles for designing, developing, validating, and maintaining Moonwell. It establishes the overall working process but does not replace specialised specifications, licensing policies, accessibility requirements, architecture documents, or acceptance criteria.

Moonwell is an independent project for creating compact, understandable, reusable user-interface concepts. It should help developers choose and adapt sensible ways to present information and organise interaction without imposing unnecessary infrastructure or a specific technology stack.

Moonwell is developed incrementally. Demonstration concepts must not automatically be treated as stable components or a public API. Extracting a library, choosing a framework, packaging, and publishing are separate decisions that must be based on validated needs.

This document applies to materials and changes created for the project. Where a general principle conflicts with a more specific approved policy, the more specific rule applies; the conflict must be recorded and resolved rather than silently bypassed.

## 2. Clean Room as the sole development model

Moonwell is developed exclusively under a **Clean Room-inspired workflow**: a documented process for independently defining requirements, designing, and implementing the project. The repository contains only materials created for Moonwell itself and subject to the project's provenance, licensing, and compliance checks.

The repository is not a store of third-party implementations, creative assets, or collections of materials from other products. Every file, specification, example, component, and visual asset added to the project must have an independent purpose within Moonwell and verifiable provenance.

### 2.1. Bases for requirements

Moonwell requirements are based on:
- explicitly defined user tasks and needs;
- general requirements for clarity, functionality, usability, accessibility, and responsiveness;
- public technical standards and normative documents;
- official specifications for the web platform, APIs, and technologies in use;
- documentation for supported browsers, tools, and dependencies;
- Moonwell's own project decisions and validation results.

Public technical and normative sources may be used to justify compatibility, accessibility, security, and implementation correctness. For substantive requirements, record the source, version or edition, and access date when needed for reproducibility. Summarise source material in the project's own words; do not confuse technical facts with project preferences.

### 2.2. Independent design and implementation

Every Moonwell decision must be explainable through a user task, a functional requirement, or a verifiable quality. Information architecture, behaviour, the visual system, components, markup, styles, artwork, and examples are designed and created independently.

The following are not permitted:
- including third-party, decompiled, or copied source code in the repository without a verified legal basis;
- including third-party screenshots, images, textures, models, fonts, audio, sprites, or other assets without verified rights and terms of use;
- copying third-party text or creative descriptions without a verified legal basis;
- reproducing recognisable compositions, coordinates, proportions, palettes, silhouettes, screen sequences, icons, or other distinctive creative choices of a particular product;
- defining a task as making a copy of a specific third-party screen, interface, or work.

General functional ideas, accessibility standards, and common interaction conventions may be implemented independently. Conformance with a widely used functional convention does not remove the need to create original artwork, text, and composition.

### 2.3. Provenance and material admission

Before including any third-party material, verify its source, author or rights holder, licence or permission, permitted use, attribution requirements, and compatibility with the project licence. Unknown provenance means the material is not approved for distribution.

Every original or third-party asset must be recorded in the provenance register to the extent necessary to identify its author, source, status, and terms of use. Automated metadata checks do not replace human rights review.

### 2.4. Limits of the Clean Room approach

Separating project documents, requirements, source code, and provenance registers improves development traceability, but does not itself constitute legal certification or guarantee the absence of third-party claims.

Moonwell uses the term **Clean Room-inspired workflow** to describe its actual process of independent development accurately. As the project is maintained by a single author, it must not claim independence between separate teams or a formal procedure that did not take place. When legal uncertainty arises, distribution of the affected material must be paused until it has been reviewed.

## 3. Source quality and project claims

The project distinguishes at least the following categories:

- **Verified fact** — a claim supported by an identified, checkable basis.
- **Observation** — a description of behaviour or an external property seen in a specific context.
- **Hypothesis** — an assumption that has not yet been validated.
- **Project decision** — a Moonwell choice with a recorded rationale.
- **Unknown** — information that is insufficient to support a reliable conclusion.

Research into external systems should identify primary or authoritative sources, the access date, and the relevant version, platform, or environment. Conflicts between sources must be stated explicitly. Do not invent provenance, authorship, decision dates, test results, or validation that did not occur.

Facts about how a third-party product behaves and conclusions about how Moonwell should work are different things. The former belongs to research; the latter requires independent reasoning and validation.

## 4. Development lifecycle

Substantive changes follow this sequence:

1. **Problem analysis.** Understand the user problem, intended outcome, and constraints; consult permitted public technical sources when needed.
2. **Requirements.** Define a neutral user need, constraints, and expected outcome.
3. **Specification.** Define behaviour, states, structure, acceptance criteria, and affected project areas.
4. **Approval.** Check the specification against Moonwell's purpose, Clean Room rules, and other policies before implementation begins.
5. **Implementation.** Independently implement the approved solution.
6. **Validation.** Check the implementation against acceptance criteria and record the results.
7. **Audit.** Review specification compliance, quality, documentation, localisation, asset provenance, and change safety.
8. **Integration.** Merge the change into the main branch through the established review process.

Stages must not be skipped for convenience. Editorial corrections and small technical changes may use a simplified process when they do not alter requirements, behaviour, architecture, the visual system, or project boundaries. The reason for simplification must be apparent from the change.

For a substantive change, its specification and approval must be recorded before implementation. Where practical, requirements, implementation, and validation should be represented by separate sequential commits. An implementation fix must not retroactively alter the original requirement without a separate decision.

## 5. Interface quality principles

Every concept, component, and example is evaluated against these criteria:

1. **Usefulness before decoration.** Each element helps complete a task, understand a state, make a decision, or stay oriented.
2. **Clear hierarchy.** The primary content and action are distinguishable without searching or guessing.
3. **Simplicity.** Familiar, explainable patterns are preferred. New abstractions require justification.
4. **Predictability.** Similar elements behave consistently; the consequences of actions are understandable in advance.
5. **Context without obscurity.** Contextual actions are acceptable when the available action and its result are clearly communicated.
6. **Accessibility.** Core workflows are keyboard-accessible; focus is visible; semantics, contrast, labels, and reduced motion are considered during design.
7. **Responsiveness.** The interface adapts to different screen sizes and input methods instead of merely shrinking its content.
8. **Restrained expression.** An original visual character is welcome, but it must not undermine readability, accessibility, or functionality.
9. **Consistency.** Colours, typography, spacing, states, shapes, and iconography form a coherent system.
10. **Proportionality.** Implementation complexity and dependency count must match an actual need.

Moonwell's visual solutions must be independently created. General qualities such as a calm palette, clear hierarchy, expressive accents, or restrained geometry may guide design goals, but they do not permit copying recognisable styling, artwork, or compositions from a specific work.

## 6. Technology neutrality and implementation

Moonwell does not commit to a specific JavaScript framework or build system until practical validation demonstrates a need for one.

When selecting dependencies, the project prefers free and open-source software and open standards. A proprietary dependency is not automatically prohibited when it is justified by a specific need; its purpose, limitations, provider, licence, and effects on compatibility and reproducibility must be disclosed. Closed-source binaries or assets may be redistributed only when the necessary rights and permissions exist.

Prefer understandable architecture, the minimum necessary complexity, and dependencies that can be justified. Each new dependency must be reviewed for purpose, maintenance, security, provenance, and licensing.

A demonstration, a library, and an end-user application are different product levels. Demonstration code must not be described as a stable API, nor should compatibility be promised before it has been tested.

## 7. Requirements, decisions, and documentation

Substantive requirements, decisions, and changes must be traceable. Requirements use identifiers in the form `MW-REQ-NNN`; project decisions use `MW-DEC-NNN`. Identifiers are permanent and must not be reused.

A substantive decision record must contain:
- the problem and neutral user need;
- the requirement and constraints;
- alternatives actually considered, if any;
- the selected decision and its rationale;
- affected specifications and files;
- acceptance criteria and checks actually performed;
- related commits or Pull Requests.

When information is reconstructed from existing history, the record must be labelled retrospective. Do not invent dates, discussions, or tests.

Documentation must describe the actual state of the project. Unverified behaviour, incomplete localisation, known limitations, and deferred decisions must be identified explicitly.

## 8. Languages and localisation synchronisation

Russian is the primary language of Moonwell. English (US) is the additional locale.

- The Russian edition determines the project's meaning and content.
- The English edition is a complete, standalone translation.
- For documentation in `docs/`, the Russian edition uses the main path; the English edition is placed in `docs/en-US/` with the same filename.
- Top-level project files may use explicit locale suffixes when needed for unambiguous navigation.
- Technical names, identifiers, paths, commands, and APIs are not translated.
- Changes to normative content must be accompanied by synchronisation of both locales in the same change.
- An incomplete or outdated translation must be labelled clearly and must not be presented as synchronised.

## 9. Authorship, licensing, and asset provenance

The selected licence for original Moonwell materials is the **GNU General Public License version 3 only** (SPDX: `GPL-3.0-only`). The “only” choice limits the granted permission to GNU GPL version 3; later versions are not included automatically. This rule applies to all original Moonwell materials — source code, documentation, specifications, demonstration materials, and original assets — for which the relevant authors or rights holders are entitled to grant these terms.

A third-party contribution may be accepted under GPL-3.0-only only after the contributor confirms that they hold the necessary rights and grant the project permission to distribute that contribution under these terms. Authorship and ownership do not automatically transfer to the project. Materials under a separate licence must be clearly identified and checked for compatibility; they must not be relicensed automatically.

Every distributed material must have correct authorship and licensing notices or an unambiguous entry in a supporting register. For formats that do not support comments, use a verifiable sidecar file or another explicitly documented method.

Third-party materials must not be declared Moonwell property or automatically relicensed. Before inclusion, verify the source, author or rights holder, licence, permitted use, compatibility with the project, and attribution requirements. Unknown provenance means the material is not ready for distribution.

Non-text assets, including images, SVGs, fonts, audio, and other resources, must be tracked in an asset provenance register. Automated SPDX validation does not prove lawful use or authorship.

The root `LICENSE` file contains the unmodified official text of GNU GPL version 3. Do not add project SPDX headers to that text or alter the licence text; record the `only` choice in the SPDX headers of project materials and in normative project documents. The project licence does not grant rights to third-party trademarks or assets.

## 10. Validation and quality criteria

Validation must match the risk and type of change. For interface changes, applicable checks include:

- functional checks of core workflows and states;
- checks of empty, error, loading, disabled, and success states where applicable;
- visual review of hierarchy, readability, consistency, and responsiveness;
- keyboard operation, focus, semantics, contrast, and reduced-motion checks;
- localisation and text-overflow checks;
- checks in supported browsers and environments;
- performance and dependency checks when the change may affect them;
- security and user-data handling checks when such features exist.

A validation record must identify the commit under test, environment, steps or scenarios, expected and actual results, status, and known limitations. A check must not be marked successful unless it was performed.

Automated tests and CI supplement but do not replace manual review of visual quality, usability, and requirements correctness. Passing CI is not proof of legal clearance, interface usability, or absolute security.

## 11. CI and trust boundaries

Automation must have only the permissions it needs and perform only its declared validation tasks. Secrets and privileged events must not be used to run untrusted Pull Request code without a separately justified security model.

Pin GitHub Actions and other external actions to full commit SHAs where possible. Pin dependencies by version and checksum where supported. A workflow must not silently modify repository contents or Git refs, create releases, publish packages, or deploy. Temporary validation artefacts (such as reports, logs, or screenshots for visual regression) are acceptable when their purpose, contents, visibility, and retention period are defined in advance; they must not contain secrets or user data and must not automatically become public release materials.

Validation scripts, tests, workflows, and their configuration are themselves part of the change being checked. A successful CI run confirms that the checks in the tested revision passed; it does not prove the validator is independent or error-free. Changes to validation infrastructure require particular attention and manual review.

## 12. Git, Pull Requests, and integration

- `main` is the only permanent working branch and must contain a state that has passed the established validation process.
- Changes are developed in short-lived topic branches.
- Substantive changes are integrated through Pull Requests describing the goal, acceptance criteria, affected areas, and validation results.
- Before merging, review the final diff, documentation, localisation, licensing, CI, and compliance with the specification.
- A single-author project may use a formal self-review checklist; a second independent reviewer must not be treated as a fictitious assurance or made a blocker when no second maintainer exists.
- Force pushes and deletion of `main` must be prohibited through repository settings.
- Temporary branches are deleted after merge. Historical states are preserved through commits and, when useful, tags rather than permanent obsolete branches.

Branch-protection settings are a separate GitHub configuration and must be verified independently of this document.

## 13. Audit and non-compliance handling

An audit checks not only whether files exist or CI passes, but also the connection between the requirement, specification, implementation, and verified result.

An audit may cover:
- Clean Room compliance and requirements provenance;
- implementation compliance with approved specifications;
- functional, visual, and accessibility quality;
- documentation and localisation synchronisation;
- licensing and the asset register;
- dependencies, CI, and trust settings;
- Git structure, Pull Requests, and decision history.

Findings must be classified by severity and include evidence, the affected requirement or file, consequences, and a proposed correction. Unknown or unverified items must not be labelled compliant.

## 14. Changing these principles

Changes to this document require a separately documented proposal. The proposal must explain the reason, effects on existing policies and documents, compatibility with Clean Room, and the plan for updating both Russian and English editions.

Once adopted, the new edition becomes normative. Earlier decisions are not rewritten retroactively: changes are preserved in Git history and, when they affect substantive project decisions, in `DECISION_LOG.md`.

---

## Project principle in one sentence

**Research separately. Formulate neutrally. Design independently. Implement from specifications. Validate against criteria. Audit with evidence. Integrate under control.**
