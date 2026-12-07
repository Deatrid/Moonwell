<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Project Principles

- **Project:** Moonwell.
- **Repository owner and maintainer:** [@Deatrid](https://github.com/Deatrid).
- **Primary localization:** Russian.
- **English edition:** [Русская версия](../PROJECT_PRINCIPLES.md).
- **License for original materials:** GNU GPL version 3 only (`GPL-3.0-only`).
- **Status:** Foundational normative document proposal; effective after adoption into `main`.
- **Version:** 0.3.
- **Date:** 2026-12-07.

> The Russian edition is the primary and authoritative text. The English edition is published as a separate file and must preserve the same meaning, requirements, and limitations.

---

## Purpose

This document establishes five mandatory principles for Moonwell. All project requirements, specifications, interface concepts, components, demonstration materials, source code, and other original materials must be created and maintained in accordance with them.

Moonwell is an independent project for creating compact, understandable, and reusable user-interface concepts. Its purpose is to develop clear ways of presenting information and organizing interaction without unjustified complexity, excessive infrastructure, or premature commitment to a specific technology stack.

Demonstration concepts do not automatically become stable components or a public API. Extracting a library, choosing a framework, packaging, and publishing are separate decisions that must be based on a demonstrated need.

## 1. Clean Room

Moonwell uses a **Clean Room-inspired workflow** as a method for independently defining requirements, designing, implementing, and documenting the project. The repository may contain original materials independently created for Moonwell and third-party materials only when there is a verified legal basis for their inclusion and the applicable terms are respected. The purpose, provenance, licensing, and compliance of all included materials must be checked.

### 1.1. Bases for requirements and sources

Requirements are based on:

- explicitly defined user tasks and needs;
- Moonwell's own functional requirements and quality criteria;
- public technical standards and normative documents;
- official specifications for the web platform, APIs, and technologies in use;
- documentation for supported browsers, tools, and dependencies;
- Moonwell's own project decisions and checks actually performed.

Public technical documentation, standards, licenses, specifications, and documented technology capabilities may be studied. Such information may justify compatibility, accessibility, security, and implementation correctness. Substantive claims must be supported by sources and, where necessary, by the relevant version or edition and access date.

Source material must be summarized in the project's own words. Technical facts, observations, hypotheses, and project decisions must be distinguished. Information about how a third-party system behaves does not, by itself, determine how Moonwell should look or work.

### 1.2. Independent design and implementation

Moonwell's information architecture, behavior, visual system, components, markup, styles, text, artwork, and examples are created independently and must be explainable through a user task, a functional requirement, or a verifiable quality criterion.

Without a verified legal basis and the required permissions, the following are prohibited:

- copying, transferring, decompiling, or adapting third-party source code or closed implementations;
- including third-party screenshots, images, textures, models, fonts, audio, sprites, or other creative assets;
- copying third-party text, descriptions, or other protected materials;
- reproducing recognizable compositions, proportions, palettes, silhouettes, screen sequences, icons, or other distinctive creative choices of a particular product;
- defining a task as making a copy of a specific third-party interface, screen, or work.

General functional ideas, open technical standards, and common interaction patterns may serve as a basis for independent implementation. This does not permit copying a specific visual or textual expression of those ideas.

### 1.3. Development process and traceability

Substantive changes follow these stages:

1. **Problem analysis:** identify the user problem, intended outcome, and constraints.
2. **Requirements:** define a neutral user need and verifiable conditions.
3. **Specification:** describe the structure, behavior, states, constraints, and acceptance criteria.
4. **Approval:** check the specification against Moonwell's purpose and these principles before implementation begins.
5. **Implementation:** independently implement the approved solution.
6. **Validation:** compare the result with the acceptance criteria and record the actual results.
7. **Audit:** check specification compliance, interface quality, localization synchronization, licensing, material provenance, and change safety.
8. **Integration:** integrate the change into `main` through the established review process.

Requirements use identifiers in the form `MW-REQ-NNN`; project decisions use `MW-DEC-NNN`. Identifiers are permanent and must not be reused. A substantive decision record must include the problem, user need, constraints, rationale, affected documents and files, acceptance criteria, checks actually performed, and related commits or Pull Requests.

When information is reconstructed from project history, the record must be labeled retrospective. Do not invent dates, discussions, sources, or test results. Documentation must reflect the actual state of the project; unverified capabilities, limitations, and deferred decisions must be identified explicitly.

Editorial and small technical corrections may use a simplified process when they do not change requirements, behavior, architecture, the visual system, or project boundaries. The reason for simplification must be apparent from the change.

### 1.4. Interface quality

Every concept, component, and example is evaluated against the following criteria:

1. **Usefulness before decoration.** Each element helps complete a task, understand a state, make a decision, or stay oriented.
2. **Clear hierarchy.** Primary content and the main action are distinguishable without searching or guessing.
3. **Simplicity.** Familiar and explainable patterns are preferred; new abstractions require justification.
4. **Predictability.** Similar elements behave consistently, and the consequences of actions are understandable in advance.
5. **Context without obscurity.** Contextual actions are acceptable when the action and its result are clearly communicated.
6. **Accessibility.** Keyboard operation, visible focus, semantics, labels, contrast, and reduced-motion preferences are considered.
7. **Responsiveness.** The interface adapts to different screen sizes and input methods instead of merely shrinking its content.
8. **Restrained expression.** An original visual character is acceptable when it does not undermine readability, accessibility, or functionality.
9. **Consistency.** Colors, typography, spacing, shapes, states, and iconography form a coherent system.
10. **Proportionality.** Implementation complexity and the number of dependencies match an actual need.

### 1.5. Validation and audit

Validation must match the type and risk of the change. Relevant checks for interface changes include:

- functionality of core workflows and intended states;
- empty, error, loading, disabled, and success states, where applicable;
- visual hierarchy, readability, consistency, and responsiveness;
- keyboard operation, focus visibility, semantics, contrast, and reduced motion;
- both locales, text wrapping, and text overflow;
- supported browsers and environments;
- performance, dependencies, and security when the change may affect them.

A validation record must identify the commit under test, environment, scenarios, expected and actual results, status, and known limitations. A check must not be marked successful unless it was actually performed.

Automated tests and CI supplement but do not replace manual assessment of visual quality, usability, and compliance with requirements. Passing CI does not prove legal clearance, usability, or absolute security.

Automation must have only the permissions it needs. Secrets and privileged events must not be used to run untrusted Pull Request code without a separately justified security model. External GitHub Actions should be pinned to full commit SHAs where possible; dependencies should be pinned by version and checksum where supported. Validation scripts and workflows are themselves part of the change being validated.

### 1.6. Git, integration, and changes to these principles

`main` is the only permanent working branch. Changes are developed in short-lived topic branches and, where appropriate, integrated through Pull Requests describing the goal, acceptance criteria, and validation results.

Before merging, review the final diff, documentation, localization, licensing, CI, and compliance with the specification. A project with one maintainer may use a formal self-review checklist; a second independent reviewer must not be implied when none actually exists. Protection of `main` against force-pushes and deletion must be configured separately in GitHub and verified independently of this document.

Substantive changes to these principles require a separate proposal explaining the rationale, effects on other documents, and the plan for synchronizing both locales. Git history preserves earlier editions; decisions must not be rewritten retroactively.

### 1.7. Limits of the Clean Room approach

The term **Clean Room-inspired workflow** describes Moonwell's independent development method. Documenting requirements, sources, and material provenance improves traceability, but does not itself constitute legal certification or guarantee the absence of third-party claims.

Moonwell is maintained by a single author and must not claim independence between separate teams or a formal procedure that did not actually take place. If the provenance of a material or the lawfulness of its use is uncertain, that material must not be included in a distributed version until it has been reviewed.

## 2. Reasonable preference for free and open-source software

Moonwell prefers free and open-source software, open standards, and open protocols without imposing artificial restrictions that prevent the project from meeting real needs.

- Free and open solutions are considered by default when selecting tools, dependencies, data formats, and protocols; open formats and data-exchange protocols are preferred.
- A specific JavaScript framework, build system, or infrastructure is not selected in advance; its necessity must be demonstrated through practical validation.
- Proprietary tools or dependencies are acceptable when justified by a specific need. Their purpose, provider, license, limitations, and effects on compatibility, security, and reproducibility must be stated clearly.
- Every new dependency is reviewed for purpose, maintenance, security, provenance, and licensing.
- Closed-source binaries, fonts, images, and other assets must not be included or distributed without the necessary rights and permissions.
- Demonstration code, a library, and an end-user application are different product levels. A demonstration must not be described as a stable API until that status has been separately designed and validated.

The goal is to preserve technological independence, choose the minimum necessary complexity, and document the limitations of selected tools and components honestly. Preferring free software does not automatically prohibit justified third-party technologies or change their licenses.

## 3. Separate Russian and English editions of documents

The Russian edition is the primary, original, and authoritative version. The English (US) edition is published as a complete standalone translation.

- For documents in `docs/`, the Russian edition uses the main path, and the English edition is placed in `docs/en-US/` with the same filename. For example: `docs/PROJECT_PRINCIPLES.md` and `docs/en-US/PROJECT_PRINCIPLES.md`.
- Each language edition must be a standalone document and contain its own authorship and licensing notices.
- The English edition must preserve the meaning, requirements, warnings, limitations, and technical accuracy of the Russian edition.
- Identifiers, filenames, paths, commands, package names, APIs, and other technical labels are not translated.
- Translation exceptions are limited to materials that are not user-facing documentation: the `LICENSE` text, source code, tests, scripts, configuration, machine-readable registries, and metadata. No artificial language copies are created for these materials; technical identifiers and syntax remain unchanged.
- All Markdown documents in `docs/` are localizable documentation and must have Russian and English editions. An exception for an individual document is permitted only when explicitly justified and registered in the localization rules and validator. There are currently no exceptions among Markdown documentation files.
- Changes to normative content must be reflected in both editions as part of the same project change, preferably in one Pull Request.
- A document is not considered fully localized if one of its required editions is missing, outdated, or contains unverified differences in meaning.
- A temporary absence or incomplete state of a translation must be labeled clearly; incomplete localization must not be presented as current.

## 4. Authorship, ownership, and attribution

Authorship, rights ownership, provenance, and terms of use must be clear for original and third-party Moonwell materials.

- The repository's owner and maintainer is **@Deatrid**. This does not automatically transfer the copyright in contributions by other authors to that person.
- Original materials must carry copyright information and an SPDX identifier where the file format supports them.
- For files that support comments, use a format-appropriate notice, for example:

  ```text
  SPDX-FileCopyrightText: 2026 Deatrid
  SPDX-License-Identifier: GPL-3.0-only
  ```

- When a format does not support comments, authorship and licensing details must be provided in accompanying metadata or a provenance register.
- For third-party materials, preserve the author or rights holder, source, license, permitted use, and required attribution. Third-party materials must not be claimed as Moonwell property.
- Before including third-party code or assets, verify the rights, license terms, compatibility, and required notices. Unknown provenance means the material is not approved for distribution.
- A third-party contribution may be accepted under GPL-3.0-only only when the contributor confirms the necessary rights and agrees to provide the contribution for distribution under these terms. Authorship and ownership do not automatically transfer to the repository owner; transfer of exclusive rights requires a separate explicit agreement.
- Names, logos, and trademarks of third-party organizations remain the property of their respective rights holders.

Git history, copyright notices, licenses, attribution, and the asset provenance register must make it possible to establish where materials came from and how they changed. Automated metadata checks do not replace human rights review.

## 5. Project license — GNU GPL version 3 only

Original Moonwell materials may be published under the **GNU General Public License version 3 only** when their authors or rights holders are entitled to grant distribution rights under these terms.

- **SPDX identifier:** `GPL-3.0-only`.
- Choosing `GPL-3.0-only` means GNU GPL version 3 specifically and does not automatically permit the use of later versions.
- The license applies to original source code, documentation, specifications, demonstration materials, original artwork, and other copyright-protected project materials.
- The repository root must contain the complete, unmodified text of GNU GPL version 3 in the `LICENSE` file.
- Each original file must contain an appropriate authorship and SPDX license notice or have an unambiguous entry in a supporting register.
- Third-party materials under separate licenses retain their own terms. Compatibility and compliance with rights-holder requirements must be checked before inclusion; the Moonwell license does not automatically relicense them.
- GPL-3.0-only does not grant the project rights to third-party code, images, fonts, trademarks, documentation, or other materials, and does not change their original licenses.

The project license applies only to materials that the relevant authors or rights holders are entitled to distribute under these terms.

---

## Project principles in brief

**Define the task neutrally. Design independently. Prefer openness reasonably. Document provenance. Respect the selected license. Validate results with evidence.**
