<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Development Workflow

- **Status:** Normative technical procedure.
- **Primary edition:** Russian.
- **English edition:** This document.

## 1. Change lifecycle

A substantive change follows these stages:

1. **Problem:** describe the user task without framing it as a copy of a third-party interface.
2. **Requirement:** assign an `MW-REQ-NNN` identifier and describe the outcome and constraints.
3. **Specification:** define scenarios, states, structure, behavior, accessibility, localization, and acceptance criteria.
4. **Decision:** create an `MW-DEC-NNN` record for an architectural or product-level choice.
5. **Approval:** check the specification against Moonwell principles before implementation.
6. **Implementation:** make a scope-limited change in a separate branch.
7. **Validation:** perform relevant automated and manual checks and record actual results.
8. **Audit:** compare the requirement, specification, source, tests, localizations, and asset provenance.
9. **Integration:** merge through a Pull Request after reviewing the final diff.

Small editorial corrections may use a simplified procedure when they do not change behavior, architecture, licensing, or project policy.

## 2. UI component specification

As applicable, a component or pattern specification should define:

- purpose, primary user, and problem being solved;
- anatomy and content hierarchy;
- inputs, slots, events, and API constraints, when an API exists;
- variants, sizes, and states: default, hover, focus, pressed, disabled, loading, error, success, and other relevant states;
- expected keyboard and pointer behavior;
- semantics and accessible names, focus management, and assistive-technology messages;
- adaptation to narrow and wide viewports and different input methods;
- localization, long strings, formatting, and text direction where relevant;
- empty-data, error, and boundary behavior;
- acceptance criteria and validation plan;
- dependencies, limitations, risks, and asset provenance.

A property or behavior must not be described as part of a stable API until it has been designed, tested, and documented as a public contract.

## 3. Branches and commits

- `main` contains the integrated state that has passed the agreed checks.
- Each task is developed in a separate short-lived branch.
- Recommended prefixes: `docs/`, `feat/`, `fix/`, `test/`, `build/`, `ci/`, and `refactor/`.
- Each commit should represent one logical change. Recommended format: `type: concise description`.
- Do not combine requirement changes, implementation, validator fixes, and unrelated asset updates in one oversized commit.
- Git history must preserve the sequence of requirements, implementation, and validation. Do not rewrite it to hide mistakes or fabricate evidence after the fact.

## 4. Pull Requests and review checklist

A Pull Request description should include:

- the problem and related `MW-REQ-NNN` / `MW-DEC-NNN` identifiers;
- affected areas and expected behavior;
- acceptance criteria;
- commands run and actual results;
- manual checks and the environment in which they were performed;
- changes to assets, SPDX notices, localization, dependencies, and CI;
- known limitations and items not yet validated.

Before merging, verify:
- [ ] final diff and absence of accidental files;
- [ ] compliance with the approved specification;
- [ ] automated tests and project validator;
- [ ] both language editions;
- [ ] SPDX and the asset provenance register;
- [ ] states, keyboard operation, and accessibility;
- [ ] responsiveness and visual quality when the interface is affected;
- [ ] workflow permissions and dependencies when CI changes;
- [ ] known limitations and accuracy of the final description.

A single-maintainer project may use formal self-review. Do not imply independent review when none took place.

## 5. Architecture and release decisions

Framework, build tool, browser-testing tool, versioning scheme, and release format choices must be recorded in `DECISION_LOG.md`, with rationale and alternatives considered. Do not promise compatibility, SemVer, or a regular release cycle before a stable public API and release model exist.

Once a release model is approved, each release must be tied to a specific commit, a change summary, validation results, and current licensing notices.
