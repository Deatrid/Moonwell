<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Decision Log

**Status:** Normative project record  
**Authoritative edition:** Russian  
**Russian edition:** [Журнал проектных решений](../DECISION_LOG.md)

## 1. Purpose

The log records substantive Moonwell decisions, their basis, consequences, and validation. It supplements the Project Principles and makes it possible to trace the connection between a need, a decision, its implementation, and a verified result.

## 2. Maintenance rules

- Each substantive decision receives a permanent ID in the form `MW-DEC-NNN`.
- IDs are never reused, including after a decision is canceled or superseded.
- An entry is created before implementation or when its specification is approved.
- When information is reconstructed from existing files or Git history, the entry is labeled retrospective.
- Unknown dates, discussions, sources, and checks are identified as unknown; they must not be reconstructed by guesswork.
- After implementation is merged, update the validation field with the observed result for the final revision: record the PR, merge commit, workflow run, test count, and validator outcome. Replace temporary pending wording with the result; state explicitly when historical evidence cannot be verified.
- A changed decision is not rewritten retroactively; create a new entry that references the superseded ID.
- The log contains independent Moonwell requirements and decisions, not copies of third-party materials.

IDs `MW-DEC-001` through `MW-DEC-010` were already used in historical project records and are reserved. They must not be reused.

## 3. Required decision fields

Each entry must contain:
- an ID and concise title;
- record type and date;
- problem context;
- a neutral user need or technical requirement;
- alternatives actually considered, when any;
- the selected decision and its rationale;
- affected documents and files;
- acceptance criteria and checks actually performed;
- related commits or Pull Requests;
- known limitations and qualifications.

## 4. MW-DEC-011 — Verifiable repository technical foundation

- **Type:** Current decision.
- **Decision date:** 2026-12-07.
- **Context:** The project needs a repeatable way to validate repository structure, authorship, licensing, localization, and documentation before changes are integrated.
- **Neutral requirement:** New files and changes must be included in inventory; metadata, localization, and link errors must be detected automatically; the validator itself must have regression tests; CI must run with minimum permissions.
- **Alternatives considered:** Rely on manual review only; use separate unrelated commands; use a unified validator, unit tests, and a restricted GitHub Actions workflow.
- **Decision:** Use Python 3.11+ for Git inventory, SPDX and Markdown validation; store exact exceptions in `SPDX_POLICY.toml`; parse SPDX License Expressions with a pinned parser; cover the validator with standard-library `unittest` tests; run CI with `contents: read` and no secrets.
- **Basis:** Moonwell requirements for traceability, Clean Room, GPL-3.0-only, and synchronized localization; technical review of the current repository structure.
- **Implementation:** `scripts/check_project.py`, `tests/test_check_project.py`, `SPDX_POLICY.toml`, `requirements-doc-checks.txt`, `.github/workflows/project-validation.yml`, and the technical policy documents.
- **Acceptance criteria:** every tracked file is included in the Git inventory; the validator checks SPDX and Markdown; invalid metadata and local links are rejected; CI runs with read-only permissions and no secrets.
- **Related changes:** PR #4 — [repository validation foundation and read-only CI](https://github.com/Deatrid/Moonwell/pull/4); merge commit `3bdc5d6b9c03414090e964290ae702d6f56bd72e`.
- **Validation:** post-merge GitHub Actions run #4 completed successfully: all 27 tests passed, and the validator checked 24 Git files. [CI result](https://github.com/Deatrid/Moonwell/actions/runs/47856610983).
- **Limitation:** CI validates the revision, including its own validator and workflow; it is not an independent attestation of its own infrastructure. Changes to validation infrastructure require manual review.


### MW-DEC-012 — Machine-readable asset register and layered UI validation

- **Type:** Current decision.
- **Decision date:** 2026-12-07.
- **Context:** Moonwell is developing independent UI concepts with the prospect of component reuse. General Markdown and SPDX checks alone are insufficient to track artwork provenance and the future quality of interactive components.
- **Neutral requirement:** Every distributed asset must have a verifiable provenance record; UI quality must be checked at appropriate levels without prematurely introducing browser or build infrastructure.
- **Decision:** Add ASSET_PROVENANCE.toml as a machine-readable register, link third-party assets to exact SPDX entries, define the repository structure, a layered quality model, and component specification requirements. Introduce UI checks as executable components and a justified test stack become available.
- **Basis:** Technical audit of the current main branch and comparison of two technical-foundation variants; Clean Room, GPL-3.0-only, localization, and provenance requirements.
- **Implementation:** ASSET_PROVENANCE.toml, docs/PROJECT_STRUCTURE.md, docs/QUALITY_ASSURANCE.md, updated docs/DEVELOPMENT.md, docs/VALIDATION_POLICY.md, docs/SPDX_POLICY.md, scripts/check_project.py, and tests/test_check_project.py.
- **Acceptance criteria:** the validator rejects missing or duplicate asset records, unsafe paths, invalid sources, inconsistent SPDX data, and unregistered files under `assets/`; UI testing is described as a future layer until executable components exist.
- **Related changes:** PR #5 — [asset provenance register and UI quality model](https://github.com/Deatrid/Moonwell/pull/5), merge commit `8dca3323c0daf49ee83df784216a1a12819d7749`; PR #6 — [align .editorconfig with the structure and validator](https://github.com/Deatrid/Moonwell/pull/6), merge commit `47948ef53e1c7f29e9787a7efc6714274581907c`.
- **Validation:** post-merge run #7 after PR #5 completed successfully: all 36 tests passed, and the validator checked 30 Git files. The subsequent post-merge run #9 after PR #6 also succeeded: 36 tests and 30 Git files. [PR #5 CI](https://github.com/Deatrid/Moonwell/actions/runs/47859905413); [PR #6 CI](https://github.com/Deatrid/Moonwell/actions/runs/47860456346).
- **Limitation:** While no executable components exist, browser, integration, and visual tests describe future implementation criteria and are not claimed to be existing infrastructure.

### MW-DEC-013 — Media system and media admission rules

- **Type:** Current decision.
- **Decision date:** 2026-12-07.
- **Context:** Moonwell is defining an artistic direction that includes original graphics, textures, illustrations, animation, and optional user-interface sound effects. The project needs a coherent structure before any media files are introduced.
- **Neutral requirement:** Future media must have a defined category, purpose, storage location, verified provenance, licensing information, and applicable quality criteria. Preparation must not create empty directories, fictional assets, or premature technology infrastructure.
- **Alternatives considered:** Introduce unrelated directories; implement a specialized graphics and audio pipeline in advance; define a shared media system, machine-readable provenance contract, and validation without adding media files.
- **Decision:** Add paired Russian and English media-system specifications; define the icon, texture, illustration, motion, and ui-sound categories; establish target paths under assets/ without creating empty directories; migrate ASSET_PROVENANCE.toml to schema version 2 with media_type, category, creator, rights_holder, and created_or_obtained; extend the validator and regression tests. Sound effects remain optional and must be independently created or used under a verified legal basis. Background music is not part of the baseline set.
- **Basis:** The user's artistic research into Nintendo 64-era interfaces, including Ocarina of Time and Majora's Mask; Moonwell principles for Clean Room, technology neutrality, material provenance, licensing, accessibility, and proportional complexity.
- **Implementation:** docs/MEDIA_SYSTEM.md, docs/en-US/MEDIA_SYSTEM.md, updated README, PROJECT_STRUCTURE, ASSET_PROVENANCE, SPDX_POLICY, QUALITY_ASSURANCE, VALIDATION_POLICY, and DEVELOPMENT documents in both localizations; ASSET_PROVENANCE.toml; scripts/check_project.py; tests/test_check_project.py.
- **Related changes:** PR #7 — [prepare the media system and asset standards](https://github.com/Deatrid/Moonwell/pull/7); merge commit `cc44116a80ee93466bf1db4ee8ac580586714451`.
- **Acceptance criteria:** Both media-specification editions exist and are linked; the register remains empty and contains no fictional assets; the validator checks type, category, path, rights holder, and ISO date; tests cover valid and invalid records; CI passes on the final Pull Request revision.
- **Validation:** post-merge GitHub Actions run #12 on the final merge commit completed successfully: all 40 tests passed, and the validator checked 32 Git files. [CI result](https://github.com/Deatrid/Moonwell/actions/runs/47878313978).
- **Limitations:** Specific graphic and audio formats, synthesis and editing tools, sound parameters, palette, typography, and final visual system remain open decisions. No media files were added.

### MW-DEC-014 — Reconcile copyright notices across media registries

- **Type:** Current decision.
- **Decision date:** 2026-12-07.
- **Context:** An audit of the integrated media system found that the registry required creator and rights-holder information but did not record the exact SPDX-FileCopyrightText notices. The validator checked third-party file notices against SPDX_POLICY.toml but did not compare them with the ASSET_PROVENANCE.toml record; the same link was missing for original media. Both PROJECT_STRUCTURE.md diagrams also listed the root SPDX_POLICY.toml twice.
- **Neutral requirement:** Every media copyright notice must be unambiguously linked to a provenance record and checked against the actual header or sidecar. For third-party material, both registries must agree. The documented current structure must reflect real files without duplication.
- **Alternatives considered:** Rely on manual comparison; duplicate license expressions in the asset register; store the exact copyright notice list in ASSET_PROVENANCE.toml while keeping license expressions in SPDX notices and SPDX_POLICY.toml.
- **Decision:** Upgrade ASSET_PROVENANCE.toml to schema version 3; require a non-empty copyright list; validate it against actual SPDX-FileCopyrightText notices for original media and against SPDX_POLICY.toml for third-party media. Do not duplicate the license in the asset register. Fix both PROJECT_STRUCTURE.md diagrams by removing the duplicate SPDX_POLICY.toml entry.
- **Basis:** Audit of the media system after PR #7 and Moonwell's provenance, authorship, attribution, and licensing principles.
- **Implementation:** ASSET_PROVENANCE.toml; scripts/check_project.py; tests/test_check_project.py; both editions of ASSET_PROVENANCE.md, MEDIA_SYSTEM.md, SPDX_POLICY.md, VALIDATION_POLICY.md, and PROJECT_STRUCTURE.md.
- **Related changes:** PR #8 — [reconcile media provenance and SPDX notices](https://github.com/Deatrid/Moonwell/pull/8); merge commit `656ec0fe496502b78b670e9193a50c9de7f79408`.
- **Acceptance criteria:** Schema version 3 rejects a missing or empty copyright list; original media is rejected when the list differs from its SPDX header or sidecar; third-party media is rejected when the provenance and SPDX-policy lists differ; Russian and English structure diagrams contain no duplicate paths; regression tests cover the failure cases.
- **Validation:** post-merge GitHub Actions run #15 completed successfully: all 44 tests passed, and the validator checked 32 Git files. [CI result](https://github.com/Deatrid/Moonwell/actions/runs/47880448360).
- **Limitations:** Matching notices automatically does not establish legal ownership and does not replace manual review of the license, permission, and actual authorship.

### MW-DEC-015 — Unified localization principle and automatic document-pair discovery

- **Type:** Current decision.
- **Decision date:** 2026-12-07.
- **Context:** After language switches were introduced on the README landing pages and Russian and English navigation was synchronized, an audit found that the localization principle did not fully describe translation workflow and language routing. The validator checked only a predefined list of pairs, so a new Markdown document under docs/ could remain untranslated without causing a failure.
- **Neutral requirement:** Russian and English documentation must remain aligned; landing pages must lead to documentation in the corresponding language; missing document pairs and incorrect language links must be detected before integration.
- **Alternatives considered:** Continue maintaining a fixed list of pairs manually; rely on manual review; discover Markdown documents automatically from the docs/ layout and validate paired paths while retaining an explicit register of exact-path exceptions.
- **Decision:** Establish the Russian edition as the original and authoritative source and the English edition as its complete translation; document synchronized updates, language navigation, and README link routing; automatically discover all Markdown files under docs/ and require the corresponding file under docs/en-US/; allow exceptions only by the exact path of the Russian edition with a non-empty rationale in LOCALIZATION_EXCEPTIONS. Extend validation to check the language switch and documentation links on both landing pages.
- **Basis:** Moonwell localization requirements and implementation audit after PR #9.
- **Implementation:** Both editions of PROJECT_PRINCIPLES.md and VALIDATION_POLICY.md; scripts/check_project.py; tests/test_check_project.py.
- **Related changes:** PR #9 — [language navigation and README synchronization](https://github.com/Deatrid/Moonwell/pull/9), merge commit `2e00c23863245bc3b59ee98ac5f8d1df72c594cf`; PR #10 — [localization principle and automatic document-pair validation](https://github.com/Deatrid/Moonwell/pull/10), merge commit `360196e54441029002299ecce1932b196ff9ad29`.
- **Acceptance criteria:** New Markdown documents under docs/ are automatically checked for a matching edition; missing Russian or English editions are rejected; an exact-path exception is accepted only while its source file exists and it has a non-empty rationale; README pages have the correct language switch and link to documents in their own locale; paired documents have matching heading structure.
- **Validation:** intermediate PR #10 runs (#18 and #19) exposed localization-check failures; after correction, final PR run #20 succeeded with all 52 tests passing. Post-merge run #21 on `main` also succeeded: 52 tests passed and the validator checked 32 Git files. [Final PR CI](https://github.com/Deatrid/Moonwell/actions/runs/47884418208); [post-merge CI](https://github.com/Deatrid/Moonwell/actions/runs/47884588794).
- **Limitations:** Automated checks do not assess translation quality, preservation of semantic nuance, or readability; these require manual review.

---

## New entry template

```markdown
### MW-DEC-NNN — Short title

- **Type:** Current decision / retrospective record
- **Decision date:** YYYY-MM-DD / unknown
- **Context:** Problem and circumstances.
- **Neutral requirement:** Expected result without reference to a third-party implementation.
- **Alternatives considered:** Only alternatives actually considered.
- **Decision:** Selected option and rationale.
- **Basis:** Requirements, own observations, or permitted technical sources.
- **Implementation:** Affected files and related commits.
- **Validation:** Criteria and checks actually performed.
- **Limitations:** Known uncertainties and deferred questions.
```

### MW-DEC-016 — First applied interface concept: Overview

- **Type:** Current decision
- **Decision date:** 2026-12-07
- **Context:** Moonwell's normative and technical foundation is in place, but the repository has no user-facing demonstration yet. Without a first vertical slice, the principles of simplicity, clear hierarchy, and proportional complexity cannot be evaluated in a real interface.
- **Neutral requirement:** Create a standalone overview interface that presents key information and supports small actions without unnecessary infrastructure.
- **Alternatives considered:** Start with an overview scenario or implement all five concepts first. One vertical slice was selected to validate decisions incrementally.
- **Decision:** Start with Overview as a standalone HTML, CSS, and JavaScript demonstration without frameworks, third-party libraries, a build system, or external resources. Its main areas are navigation, welcome content, summary metrics, a task list with add and toggle actions, and an activity feed. The visual direction uses a restrained natural palette and calm composition; the 70/30 Ocarina of Time / Majora's Mask reference is an atmosphere guide, not permission to copy recognizable designs.
- **Basis:** Moonwell's previously established concept: five applied areas—Overview, Settings, Library, Workspace, and Dialogs; functional, concise interfaces; lightweight HTML/CSS/JS demonstrations.
- **Implementation:** `examples/overview/index.html`, `styles.css`, `app.js`; a no-reload RU/EN switch; localized date, counters, task list, activity feed, input errors, and announcements; updated README, PROJECT_STRUCTURE, QUALITY_ASSURANCE, and both editions of the concept and decision-log documents.
- **Acceptance criteria:** offline standalone loading; responsive layout without content loss; semantic markup and keyboard access; task creation, completion, and restoration; accurate counters and activity-feed updates; no-reload RU/EN switching, including the date, validation errors, events, and live announcements; no external dependencies, network requests, or separately distributed media files; prototype remains explicitly non-stable.
- **Validation:** PR run #46 on revision `a4f31fe4cb842b15594a35fd4ec8cb9802375407` passed: 54 tests and 37 Git files. After PR #12 was merged, post-merge run #49 on `main` also passed: 54 tests and 37 Git files. [PR run #46](https://github.com/Deatrid/Moonwell/actions/runs/47894366330); [post-merge run #49](https://github.com/Deatrid/Moonwell/actions/runs/47896487834). Browser, keyboard, and screen-reader checks remain NOT RUN.
- **Limitations:** Demo data exists only in page memory; there is no authentication, server storage, synchronization, or browser-support guarantee. The other four concept areas are not implemented yet.

### MW-DEC-017 — Full SPDX, licensing, and media-admission audit

- **Type:** Current decision
- **Decision date:** 2026-12-07
- **Context:** A full licensing audit identified the need to explicitly document the licenses of external validation tools and close a validator gap: common media formats outside assets/ could pass validation when accompanied by valid SPDX metadata.
- **Neutral requirement:** Every repository file must have an unambiguous, verifiable licensing classification; media files must be stored in the intended directories and registered for provenance; external tools must retain their own licenses.
- **Alternatives considered:** Rely only on manual review; keep the existing check limited to files inside assets/; extend validation to recognize common media extensions and explicitly document external-tool licenses. The last option was selected without prescribing specific media codecs.
- **Decision:** Retain GPL-3.0-only as the exact license for original Moonwell materials; keep the root LICENSE as the sole license-text exception without modifying the official license text. Record the licenses of external tools: boolean.py 5.0 — BSD-2-Clause, license-expression 30.4.4 — Apache-2.0, and actions/checkout 7.0.1 — MIT. Common media formats outside assets/ are rejected by the validator; new or uncommon formats must be added to the recognized set in the same change. All assets still require an exact ASSET_PROVENANCE.toml record and matching SPDX notices.
- **Basis:** PROJECT_PRINCIPLES.md, SPDX_POLICY.md, MEDIA_SYSTEM.md, ASSET_PROVENANCE.md; PyPI release metadata for boolean.py 5.0 (https://pypi.org/project/boolean.py/5.0/) and license-expression 30.4.4 (https://pypi.org/project/license-expression/30.4.4/); the license at the pinned actions/checkout commit (https://github.com/actions/checkout/tree/3d3c42e5aac5ba805825da76410c181273ba90b1).
- **Implementation:** scripts/check_project.py, tests/test_check_project.py; both editions of SPDX_POLICY.md and MEDIA_SYSTEM.md; both editions of DECISION_LOG.md; external-tool license details and the difference between GitHub metadata GPL-3.0 and the project's canonical GPL-3.0-only identifier were documented. Final newlines were added to examples/overview/index.html, styles.css, and app.js.
- **Acceptance criteria:** All 36 project files carry leading SPDX-FileCopyrightText and SPDX-License-Identifier: GPL-3.0-only notices; the root LICENSE matches the pinned unmodified GPL v3 text; no orphan sidecars or unregistered media assets remain; common media files outside assets/ are rejected; documentation language pairs are aligned; external tools and their licenses are listed without incorrectly treating them as Moonwell-licensed files.
- **Validation:** After integration into `main`, GitHub Actions run #49 succeeded: 54 tests passed, and the validator checked 37 Git files; this decision entry is present in the validated revision. [Post-merge run #49](https://github.com/Deatrid/Moonwell/actions/runs/47896487834).
- **Limitations:** Automated checks do not establish legal ownership, factual authorship, or license compatibility. External package licenses are recorded from publisher-provided PyPI metadata and must be rechecked when versions change. New or uncommon media formats require an update to the validator's recognized set. The asset register is empty at the time of this audit; no media files were added.


### MW-DEC-018 — Align Overview metrics with current data

- **Type:** Current decision
- **Decision date:** 2026-12-07
- **Context:** The first prototype audit found two inconsistencies: the Completed and In focus metrics were static sample values unrelated to the task list, and the initial activity entry called a newly created task a record.
- **Neutral requirement:** Every overview metric must help explain the current state and be derived from the demonstration's actual data; event text must describe the corresponding action.
- **Alternatives considered:** Keep illustrative numbers with a demo disclaimer; remove the metrics; replace them with three consistent counters for the current task list. The last option was selected.
- **Decision:** Active, completed, and total task counts are derived from the same DOM task list whenever it changes. Static sample values for weekly completions and focus hours were removed. The initial task-creation event label was corrected. Russian and English specifications and QA criteria were synchronized.
- **Implementation:** `examples/overview/index.html`, `examples/overview/app.js`, both editions of `INTERFACE_CONCEPTS.md`, both editions of `QUALITY_ASSURANCE.md`, and both editions of `DECISION_LOG.md`.
- **Acceptance criteria:** All three metrics match the number and state of list items; adding or toggling a task updates every metric; the initial event uses the term task; both localizations preserve the same meaning.
- **Validation:** PR #14 was merged into `main` as commit `759d9ae061095af54893a1b3fad67c201823305a`. Post-merge GitHub Actions run #53 passed: 57 tests passed and the validator checked 38 Git files. [PR #14](https://github.com/Deatrid/Moonwell/pull/14); [post-merge run #53](https://github.com/Deatrid/Moonwell/actions/runs/47952202189). Manual browser checks remain NOT RUN.
- **Limitations:** Demo data remains in page memory only; counters represent the current list, not historical statistics.


### MW-DEC-019 — Strengthen localization and Overview structure validation

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** Previous automation checked language routing on the README landing pages and the presence of paired documents, but did not detect accidental cross-language links inside documents or validate the basic HTML structure of Overview.
- **Neutral requirement:** Language-routing errors and structural defects in the demonstration must be detected before integration without claiming that browser or visual checks have been performed.
- **Alternatives considered:** Keep these checks entirely manual; limit automation to README pages; extend language checks to every document and add independent static checks for prototype structure.
- **Decision:** Validate cross-language navigation in documents; require Overview files and its tests in the Git inventory; check unique HTML IDs, fragment links, label targets, local resources, deferred scripts, document language, and viewport metadata. Add bilingual local-launch instructions. Static checks do not replace browser review.
- **Basis:** Repository audit after PR #14; the primary-Russian localization and automatic language-pair principles; requirements for verifiable structure and reproducible startup.
- **Implementation:** PR #15; `scripts/check_project.py`, `tests/test_check_project.py`, `tests/test_overview.py`, both README and VALIDATION_POLICY.md editions.
- **Acceptance criteria:** Cross-language links inside `docs/` are rejected except for an explicitly labelled switch to the paired document; required Overview files are present; HTML structural references resolve; all local resources exist; static tests are not represented as browser verification.
- **Related changes:** PR #15 — [strengthen repository readiness checks](https://github.com/Deatrid/Moonwell/pull/15); merge commit `c3175d405949d72c0a58ebfe6dda26b35e3c463d`.
- **Validation:** Post-merge GitHub Actions run #59 on revision `c3175d405949d72c0a58ebfe6dda26b35e3c463d` succeeded: 63 tests passed, and the validator checked 38 Git files. [CI result](https://github.com/Deatrid/Moonwell/actions/runs/47953819196). Browser, keyboard, screen-reader, and visual checks remain NOT RUN.
- **Limitations:** Static structural checks do not establish correct interactive behavior, visual accessibility, or usability. Those properties require manual and browser testing.


### MW-DEC-020 — Internal contrast target for Overview interactive controls

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** The audit found that some control boundaries and the focus outline had weak distinction from adjacent backgrounds. Text labels and static structure alone were insufficient to establish confident visual distinguishability.
- **Neutral requirement:** Primary interactive controls and the focus state must remain distinguishable against their target backgrounds.
- **Alternatives considered:** Keep the original subtle lines and rely only on text labels; strengthen only the focus indicator; define one additional target for primary control boundaries and focus.
- **Decision:** Apply an internal project baseline of at least 3:1 to the task input, checkbox, and language-button borders and to the focus outline against adjacent backgrounds. The selected color for Overview is `#718575`. This is an additional project requirement, not a claim that WCAG 1.4.11 requires a separate boundary for every control with a visible text label; see the [W3C Understanding document](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast).
- **Basis:** Measurements of the original CSS colors and the goal of making interactive areas easier to recognize while retaining the calm palette.
- **Implementation:** PR #18; `examples/overview/styles.css` and `tests/test_overview.py`.
- **Acceptance criteria:** The test measures the input, checkbox, language-button, and focus-indicator contrast against defined adjacent backgrounds; every value is at least 3:1.
- **Related changes:** PR #18 — [Overview control and focus contrast](https://github.com/Deatrid/Moonwell/pull/18); merge commit `32719b2ec6e901254249126530f26f6b4edae5dd`.
- **Validation:** Post-merge GitHub Actions run #66 succeeded: 68 tests passed, and the validator checked 38 Git files on Python 3.14.10. [CI result](https://github.com/Deatrid/Moonwell/actions/runs/47957894811). Browser rendering and assistive-technology checks remain NOT RUN.
- **Limitations:** The test checks CSS color values and calculated pairs; it does not assess actual line thickness, antialiasing, placement, browser focus rendering, or screen-reader interaction.

### MW-DEC-021 — CI validation on minimum and current Python versions

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** The documentation required Python 3.11 or newer, but the previous CI ran only on the Python version preinstalled on the runner. The declared minimum version had not been confirmed by an automated run.
- **Neutral requirement:** The full validation suite must run on the minimum supported Python version and the currently selected version.
- **Alternatives considered:** Keep the runner default; support only one fixed version; run sequential isolated checks on Python 3.11 and 3.14 in one job.
- **Decision:** Validate the project on Python 3.11 and 3.14 within one CI job, using a separate virtual environment and hash-pinned dependency installation for each version. Pin `actions/setup-python` to the full SHA of verified release v7.1.0. Keep the job name and the required protected-`main` status context unchanged.
- **Basis:** Align actual CI with the declared minimum runtime while preserving branch protection.
- **Implementation:** PR #19; `.github/workflows/project-validation.yml` and both editions of `docs/DEVELOPMENT.md`.
- **Acceptance criteria:** Both Python runs execute validator tests and the complete repository validator; the required status context remains `Validate repository, SPDX, and documentation`.
- **Related changes:** PR #19 — [test minimum and current Python versions](https://github.com/Deatrid/Moonwell/pull/19); merge commit `e9f55705c69c240de59c27d9fd980caed06ad885`.
- **Validation:** Post-merge GitHub Actions run #68 succeeded. Python 3.11.18: 68 tests and 38 Git files; Python 3.14.10: 68 tests and 38 Git files. [CI result](https://github.com/Deatrid/Moonwell/actions/runs/47958296345).
- **Limitations:** CI confirms only the two explicitly selected versions, not every minor or future Python 3.11+ release.

### MW-DEC-022 — First edition of original Moonwell iconography

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** The Overview concept used text glyphs as visual markers, while the media system had no original assets. The project needed useful and extensible iconography without prematurely fixing a palette, component API, or decorative media set.
- **Neutral requirement:** Primary interface areas and common actions need original, scalable, locally available, and verifiable visual symbols with documented provenance.
- **Alternatives considered:** Keep Unicode glyphs; integrate a third-party icon library; create original standalone SVG files. The last option was selected to preserve independence, editability, offline availability, and transparent asset provenance.
- **Decision:** The first edition contains 16 original SVG icons: the five concept areas Overview, Settings, Library, Workspace, and Dialogs; Activity and Tasks; and Add, Check, Search, Filter, Info, Warning, Clock, Calendar, and Chevron Right. The shared contract is a 24×24 viewBox, a default size of 24×24 CSS px, a `currentColor` stroke of 1.75, and rounded caps and joins. Color is inherited from context; the final palette is not established. External references, third-party resources, and active SVG content are not permitted. Every asset has embedded `GPL-3.0-only` SPDX notices and an individual schema version 3 entry in ASSET_PROVENANCE.toml.
- **Basis:** PROJECT_PRINCIPLES.md, INTERFACE_CONCEPTS.md, MEDIA_SYSTEM.md, and the asset-provenance requirements. The 70/30 artistic reference defines atmosphere only; it does not permit copying recognizable game symbols, compositions, or assets.
- **Implementation:** PR #21; `assets/graphics/icons/`, `ASSET_PROVENANCE.toml`, `docs/MEDIA_STYLE.md` and its English edition, the local gallery at `examples/media/index.html`, SVG integration in `examples/overview/`, `tests/test_media_assets.py`, and updates to README, MEDIA_SYSTEM, ASSET_PROVENANCE, PROJECT_STRUCTURE, QUALITY_ASSURANCE, INTERFACE_CONCEPTS, and both DECISION_LOG editions.
- **Acceptance criteria:** exactly 16 unique and registered icons; valid XML; dimensions, viewBox, and stroke match the specification; SPDX notices agree with the registry; no external or active resources; Overview and the gallery use only local registered files; Russian and English documentation are aligned; the complete tests and validator pass on the supported CI Python versions.
- **Related changes:** PR #21 — [first edition of original Moonwell iconography](https://github.com/Deatrid/Moonwell/pull/21); implementation commit `2b58e28dd6bbbabcc5a52be31d5b768bf2f45990`.
- **Validation:** GitHub Actions PR run #47972359555 on the implementation commit completed successfully: Python 3.11.18 — 74 tests; Python 3.14.10 — 74 tests. The project validator confirmed SPDX, localization structure, Markdown links, and the root LICENSE. [CI result](https://github.com/Deatrid/Moonwell/actions/runs/47972359555). Manual visual review at different sizes, on light and dark backgrounds, and in a browser context remains NOT RUN.
- **Limitations:** This is the first iconography edition, not a stable component library or public API. Textures, illustrations, standalone animation, and sound effects are deferred until concrete use cases and criteria exist. Automated XML and structural tests do not establish visual quality, usability, or actual accessibility; these require manual review.

### MW-DEC-023 — First original Moonwell illustration for Overview

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** After the first iconography edition, the Overview welcome area still used a CSS ornament made of concentric circles. The media system permits illustrations in welcome areas but requires a concrete purpose, a separate specification, and verifiable provenance.
- **Neutral requirement:** The welcome area may use an original visual anchor when it supports the project's identity and atmosphere, does not replace information, does not interfere with reading, and introduces no unnecessary dependencies.
- **Alternatives considered:** Keep the CSS ornament; add a texture without a functional use case; create an independent vector illustration with a transparent background and a defined place of use. The last option was selected.
- **Decision:** Add overview-welcome.svg in the illustration category at 400 × 240 and use it in the Overview welcome area and local gallery. The scene depicts a crescent moon, a deciduous tree, and a stone shaft well with a wooden draw frame, pulley, and rope; it is decorative, uses a restrained local palette, and conveys no essential data. The image uses an empty alt attribute and aria-hidden=true. Textures, additional illustrations, animation, and sound are not added without separate use cases.
- **Basis:** MEDIA_SYSTEM.md, MEDIA_STYLE.md, INTERFACE_CONCEPTS.md, ASSET_PROVENANCE.md, and the Clean Room criteria. The geometry was created specifically for Moonwell; no third-party images, game assets, or external dependencies are used.
- **Implementation:** assets/graphics/illustrations/overview-welcome.svg, ASSET_PROVENANCE.toml, examples/overview/index.html, examples/overview/styles.css, examples/media/index.html, tests/test_media_illustrations.py, and updates to MEDIA_SYSTEM, MEDIA_STYLE, ASSET_PROVENANCE, PROJECT_STRUCTURE, INTERFACE_CONCEPTS, QUALITY_ASSURANCE, README, and both decision-log editions.
- **Acceptance criteria:** valid XML; exact 400 × 240 viewBox; SPDX notices and an illustration-category registry record; no external resources, embedded raster images, scripts, filters, masks, animation, or text; Overview and the gallery use the registered local file with empty alt text; RU/EN documents are aligned; all CI tests and the repository validator pass on Python 3.11 and 3.14.
- **Validation:** Automated checks run in PR CI. Manual visual review of composition, scale, background, and responsive placement is not considered complete before a separate inspection and remains NOT RUN.
- **Limitations:** This first illustration does not establish Moonwell's final artistic system and is not a public component or API.

### MW-DEC-024 — Plausibility of real-world visual anchors in illustrations

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** Review of the first Overview illustration showed that loose shorthand marks and inaccurate geometry in objects recognized as real-world referents create visual dissonance. The moon's shape, the tree's structure, and the well's construction were particularly noticeable.
- **Neutral requirement:** Real-world referents must be recognizable through characteristic shapes and plausible construction; decorative styling must not distort the object itself.
- **Alternatives considered:** Keep loose pictogram-like shorthand; pursue photorealism for every object; keep restrained graphic treatment while refining morphology, construction, proportions, perspective, and part connections. The last option was selected.
- **Decision:** For every Moonwell illustration containing real-world referents, review silhouette, structure, scale relationships, perspective, material, and physically plausible connections. Palette, texture, and minor linework may be simplified, but not an object's defining construction. Remove details or objects that cannot be represented convincingly; prefer fewer accurate elements. Abstract decoration is acceptable when it is not disguised as a real object.
- **Basis:** Feedback on `overview-welcome.svg`; Clean Room, independence, clarity, and purposeful-illustration requirements.
- **Implementation:** Refine `assets/graphics/illustrations/overview-welcome.svg`; update `docs/MEDIA_SYSTEM.md`, `docs/MEDIA_STYLE.md`, `docs/QUALITY_ASSURANCE.md`, and their English editions; add structural checks for key object forms in `tests/test_media_illustrations.py`.
- **Acceptance criteria:** the moon has coherent phase geometry; the tree has a clear trunk, branching, and crown; the well reads as a stone shaft well with a structurally understandable draw frame; masonry uses coherent courses and staggered joints; no ambiguous decorative marks are mistaken for objects; manual review is performed at actual display size.
- **Limitations:** This rule does not require photorealism or blueprint-level botanical/architectural detail. It requires internal plausibility and accuracy of the selected forms.


### MW-DEC-025 — Compositional integrity and genre-appropriate illustration

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** Refining real-world object forms under MW-DEC-024 removed some object-level ambiguity, but did not by itself make an illustration read as a complete scene. The tree, well, and moon could still appear as separate symbols placed next to one another, without a sufficiently clear environment or compositional relationships.
- **Neutral requirement:** An illustration must be a considered composition in which object placement, scale, and detail follow the intent and genre, with all elements connected by a shared spatial and visual logic.
- **Alternatives considered:** Limit review to the accuracy of individual objects; prescribe one layout template for every illustration; introduce genre-appropriate composition criteria without a universal template. The last option was selected.
- **Decision:** Assess compositional integrity alongside object accuracy. Review viewpoint, spatial layers and depth where appropriate, focal hierarchy, visual-mass balance, viewing direction, ground contact, relationships between objects, and the use of negative space. Details must support an object, environment, or composition; their number is not a goal in itself. Apply principles appropriate to landscapes, still lifes, architectural, botanical, and object illustrations. Do not establish one universal layout, final palette, or shared Moonwell graphic template.
- **Basis:** Feedback on `overview-welcome.svg`; media-purpose requirements, object plausibility under MW-DEC-024, clarity, and Moonwell's restrained natural expression.
- **Implementation:** Updated `assets/graphics/illustrations/overview-welcome.svg`; synchronized `docs/MEDIA_STYLE.md`, `docs/MEDIA_SYSTEM.md`, `docs/QUALITY_ASSURANCE.md`, and their English editions; updated the provenance record; added structural checks for spatial layers and element order in `tests/test_media_illustrations.py`.
- **Acceptance criteria:** The scene reads as one small landscape rather than a set of independent pictograms; distant, middle, and foreground layers are distinguishable; the path visually connects the foreground to the well; the tree and well have clear ground contact; the moon balances the lower visual masses; every additional element has a clear purpose; transparent background, 400 × 240 viewBox, local availability, and SVG safety restrictions are preserved.
- **Validation:** A local SVG render was inspected at 800 × 480 and 300 × 180 over a background approximating the welcome panel. Automated tests and the repository validator are to run in PR CI. Browser review of the actual responsive integration, different backgrounds, and viewport widths remains NOT RUN pending a manual prototype review.
- **Limitations:** The preview confirms only the SVG rendering in the selected environment; it does not establish correct browser placement, final readability at every size, or completion of Moonwell's artistic system.


### MW-DEC-026 — Semantic decomposition of illustrations for interface placement

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** A complete illustration is convenient for artistic review, but a particular interface may need independent placement of its semantic parts as the area's width, proportions, or structure changes. Arbitrary cropping does not preserve compositional and object relationships.
- **Neutral requirement:** Illustrations with a confirmed layered-placement use case must support decomposition into meaningful fragments without breaking the source composition.
- **Alternatives considered:** Use one indivisible file; crop one image for different sizes; preserve the full composition and provide coordinated semantic SVG layers on a shared coordinate system. The last option was selected.
- **Decision:** Keep `overview-welcome.svg` as the complete master file and prepare three separate layers: environment, tree, and well. All files use one 400 × 240 canvas and coordinated geometry; groups in the master file must exactly match the standalone layers. Overview places the layers independently in one container without changing their coordinate relationship; on narrow screens the illustration moves to the lower part of the panel and reflows without arbitrary cropping. The complete composition remains available in the gallery. Each distributed file has its own provenance record and SPDX notice.
- **Basis:** The responsive interface-construction concept, compositional-integrity requirements under MW-DEC-025, media-purpose requirements, and the need to preserve the source image as an independent complete work.
- **Implementation:** `overview-welcome.svg`, `overview-welcome-environment.svg`, `overview-welcome-tree.svg`, `overview-welcome-well.svg`; layered integration in `examples/overview/`; updates to `ASSET_PROVENANCE.toml`, `MEDIA_SYSTEM.md`, `MEDIA_STYLE.md`, `QUALITY_ASSURANCE.md`, their English editions, and illustration tests.
- **Acceptance criteria:** The master image reads as one complete scene; each layer uses the shared `viewBox` and exactly matches its corresponding master group; layers have individual provenance records and contain no external or active resources; Overview uses all three layers while preserving the text; the illustration reflows on narrow screens without overlapping text; the gallery displays the complete composition.
- **Validation:** Fragment identity, XML, SPDX, registry, and local references are checked automatically. Visual review of the rendered composition and actual browser responsiveness is recorded separately; passing CI does not replace these checks.
- **Limitations:** The three layers are made for the specific Overview composition and are not declared a universal asset set, public API, graphics pipeline, or component library.

### MW-DEC-027 — Object scale, compositional framing, and complete elongated forms

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** Even with spatial layers and semantic fragments, an image can feel unfinished when object dimensions and perspective are inconsistent, background forms terminate at the canvas edges, or a road has no clear beginning or end.
- **Neutral requirement:** A composition must preserve plausible object scale, coherent perspective, intentional image framing, and complete contours for elongated forms.
- **Alternatives considered:** Allow arbitrary cropping and unfinished routes; leave these properties entirely to unstructured artistic judgment; assess relative proportions, internal compositional margins, and complete forms according to the image's genre and intent. The last option was selected.
- **Decision:** Relate object dimensions and details to the scale of the scene; review perspective and adjoining surfaces. Significant background contours must end inside the canvas with gradual tapering, natural terminals, and breathing room before the boundary. Roads and other elongated objects must have readable side boundaries, a discernible beginning, and a logical endpoint consistent with perspective and destination. Cropping at the edge is permitted only as a deliberate compositional device.
- **Basis:** Feedback on `overview-welcome.svg`; MW-DEC-024 on object plausibility, MW-DEC-025 on compositional integrity, and MW-DEC-026 on semantic decomposition for interface placement.
- **Implementation:** Refined `overview-welcome-environment.svg` and its master-image group; added regression checks for inset margins, bounded road geometry, tree/well scale, and shaft taper; clarified visual and QA criteria in Russian and English.
- **Acceptance criteria:** Background forms do not meet the canvas edge without compositional reason; main objects have coherent dimensions, ground contact, and perspective; the road has visible side boundaries, an in-canvas beginning, and a logical endpoint near its destination; the composition remains legible when reduced.
- **Validation:** Coordinate bounds of selected SVG contours, key object proportions, and road geometry are tested automatically; visual judgment of smoothness and artistic credibility remains a manual review.
- **Limitations:** This decision does not prescribe one universal percentage for internal margins, object scale, or perspective scheme across all genres.

### MW-DEC-028 — Restrained object-led stylization for the Overview illustration

- **Type:** Historical decision; the fixed subject choice is superseded by MW-DEC-029
- **Decision date:** 2026-12-08
- **Context:** The first compositional revision of `overview-welcome.svg` improved spatial layers, canvas framing, and asset decomposition, but retained an oversized and generic well, rounded crown masses, and a heavy decorative treatment. As a result, the scene felt overly cartoonish and insufficiently convincing as a landscape containing real objects.
- **Neutral requirement:** Artistic stylization must preserve characteristic object forms and scale; simplification must not result in toy-like proportions, caricatured masses, or decorative outlines without an object-level purpose.
- **Alternatives considered:** Move to photorealistic or blueprint-like rendering; keep the flat caricature style and only reduce the well; preserve the original subject while moving to a more restrained editorial vector language with natural asymmetry, fine linework, and material distinction through form and tone. The last option was selected.
- **Decision:** Preserve the crescent moon, deciduous tree, stone well, timber windlass, and path. Reduce the well's visual weight; depict a modestly tapered shaft, varied stones with staggered joints, a thin oval coping, and a horizontal windlass with a crank. Reveal the tree's natural branching and crown asymmetry, and reduce bubble-like foliage masses and heavy outlines. Retain the calm natural palette, spatial layers, transparent canvas, inset margins, and semantic layer decomposition.
- **Basis:** Feedback on the well's scale and accuracy and the previous render's overly childish appearance; MW-DEC-024, MW-DEC-025, MW-DEC-026, and MW-DEC-027.
- **Implementation:** Reworked the master image and the environment, tree, and well layers; updated object-structure and proportion tests; synchronized the artistic specification in Russian and English.
- **Acceptance criteria:** The original subject remains recognizable; the well does not overpower the tree and has a legible shaft and windlass construction; the tree has natural branching and an asymmetrical crown; heavy outlines and repeated toy-like forms do not define the style; the scene retains depth, inset margins, a complete path, and reduced-size legibility.
- **Validation:** Layer relationships, proportions, paint order, XML, and SPDX are checked automatically. The maturity of the stylization, object credibility, and render legibility require visual review and cannot be declared complete from CI alone.
- **Limitations:** This decision applies to this illustration and does not prescribe one mandatory artistic style for all future Moonwell media.

### MW-DEC-029 — Subject selection and composition-specific illustration layers

- **Type:** Current decision
- **Decision date:** 2026-12-08
- **Context:** Previous iterations of `overview-welcome.svg` fixed a tree, well, and moon as a required subject set, although Moonwell had never specified that subject. A specific artistic choice had become an implicit restriction on welcome illustrations. Research into an earlier user-owned Echoes of the Veil concept highlighted useful ideas — asymmetry, spatial layers, light hierarchy, and negative space — but did not require carrying over its composition or content.
- **Neutral requirement:** Each illustration's subject and genre must be chosen according to the interface area's purpose and the artistic intent. No landscape, object, character, or symbol is a mandatory Moonwell motif. The number and semantic roles of standalone SVG layers are determined by the specific composition.
- **Alternatives considered:** Keep the tree, well, and moon as permanent symbols; replace them with another mandatory object set; remove subject fixation and choose the genre according to the image's purpose while preserving common requirements for plausibility, compositional integrity, responsiveness, and clean implementation. The last option was selected.
- **Decision:** Replace the previous Overview landscape with an original still life related to the workspace context: an open folio, pencil, and small ceramic vase with a botanical cutting on a tabletop shown in perspective. Keep one complete 400 × 240 master image and prepare three scene-specific layers: surface, folio, and vessel. Each layer shares the `viewBox`, exactly matches its master-image group, and has its own provenance record. The complete composition remains available in the media gallery; Overview uses the layers in one container on wide screens and places them below the text on narrow screens.
- **Basis:** Overview's purpose is to understand workspace status and the next step quickly; decorative artwork should support that context without conveying essential data or competing with text. The general requirements of MW-DEC-024, MW-DEC-025, MW-DEC-026, and MW-DEC-027 remain in force; MW-DEC-028 remains a record of the earlier artistic revision, but its fixed object set no longer applies.
- **Clean Room:** The earlier user-owned Echoes of the Veil concept was considered only for generalized observations about compositional asymmetry, spatial depth, light hierarchy, and negative space. No SVG code, path data, geometry, text, source shapes, exact arrangement, palette, or ready-made assets were transferred. The new scene and all of its contours were independently designed for Moonwell.
- **Implementation:** Updated the master file and three layers, `overview-welcome-surface.svg`, `overview-welcome-folio.svg`, and `overview-welcome-vessel.svg`; obsolete environment, tree, and well layers are removed; Overview, tests, provenance registry, `INTERFACE_CONCEPTS`, `MEDIA_SYSTEM`, `MEDIA_STYLE`, and their English editions are updated.
- **Acceptance criteria:** The still life reads as one coherent object composition rather than a set of icons; the perspective of the tabletop, folio, and vessel is consistent; pages have plausible geometry and a coherent binding; objects have contact with the surface and distinct contact shadows; the three layers match the master exactly; the subject remains decorative and does not replace interface text; the reduced render remains recognizable.
- **Validation:** XML, SPDX, provenance, local references, geometric bounds, object groups, and exact layer identity are checked automatically. Artistic credibility and actual responsive behavior are reviewed separately; passing CI does not replace visual and browser review.
- **Limitations:** This still life is one choice for the current welcome area, not a mandatory Moonwell subject, symbol set, or universal layer structure for future media.

### MW-DEC-030 — Diverse Overview views and a single published demonstration source

- **Type:** Current decision
- **Decision date:** 2026-12-09
- **Context:** The previous Overview showed only a summary, a partial task list, and a short activity feed. It did not demonstrate the range of information presentations or make the differences between user tasks visible.
- **Neutral requirement:** One overview concept should demonstrate several meaningfully different views while retaining shared navigation and consistent state wherever data is related.
- **Options considered:** Keep one screen with several similar cards; create unrelated standalone demonstrations; expand one Overview into distinct summary, task, timeline, schedule, and notes views. The last option was selected.
- **Decision:** Implement five views: Overview, Tasks, Activity, Schedule, and Notes. Tasks share one data set across the task list, counters, and summary; additions and state changes are reflected in the activity log. Schedule demonstrates a day-grouped agenda with period filters. Notes support selecting, creating, and editing records. Navigation switches content within one prototype and supports URL fragments. Russian and English localizations cover all views and dynamic states.
- **Separate publication:** The root `index.html` is a bilingual GitHub Pages landing page with two standalone links: Overview and the media gallery. Links open in new tabs and lead to the original `examples/` directories; no demonstration or media copies are created. Publication uses `main` and the repository root (`/(root)`) after GitHub Pages is explicitly enabled in repository settings.
- **Basis:** The need to demonstrate several information and interaction models without turning the prototype into an application, framework, or stable library.
- **Acceptance criteria:** Each view has its own information structure and purpose; navigation, direct fragments, and browser history stay consistent; related metrics and events share demonstration data; interactions are accessible and localized; changes remain in page memory only; the landing page contains exactly two preview links that safely open in new tabs; local resources remain in the repository and require no network dependencies.
- **Validation:** Static tests check the five views, navigation links, local resources, translation parity, and two preview links. CI is not treated as browser validation; actual manual review of all five views, responsiveness, and the published site is recorded separately.
- **Limitations:** The five views demonstrate concept variants inside the Overview prototype and do not mean that Settings, Library, Workspace, or Dialogs have been implemented as separate concepts. Data is not retained after reload.

### MW-DEC-031 — Modular repository page and a scoped banner asset model

- **Type:** Current decision
- **Decision date:** 2026-12-09
- **Context:** The root README files are GitHub's primary repository entry points, so the banner must render directly from the repository, remain local, and be maintainable without manually editing one large SVG. An additional media directory must not become a bypass around the standard asset layout and registry.
- **Neutral requirement:** Repository-page presentation must be reproducible, local, bilingual, and verifiable; exceptions to the standard media layout must have a narrow, enforceable scope.
- **Options considered:** Keep one large SVG without source modules; load an external banner or create copies of existing page materials; maintain eight coordinated SVG modules in a manifest-defined order and assemble a fixed published SVG with a local tool. The last option was selected.
- **Decision:** Keep `README.md` and `README.en-US.md` at the repository root because GitHub uses them as its landing pages. Build the banner on a shared `1200 × 400` canvas from eight semantic SVG layers in the order declared by `repository-page/banner/manifest.toml`; commit the assembled SVG so GitHub rendering does not require running the builder. Shared SVG definitions belong to the first layer; the remaining files are source modules of one composition, not independent illustrations.
- **Language navigation:** The compact switch inside the HTML region surrounding the banner uses actual `<a href>` elements; Markdown links inside a raw HTML block on GitHub are not treated as a reliable way to build this switch. Both `repository-page/README.md` and `repository-page/README.en-US.md` link to the paired language edition; explanatory text in the Russian guide is localized.
- **Media exception boundary:** `repository-page/assets/` permits only the assembled `moonwell-repository-banner.svg` and the eight `banner/layers/*.svg` files listed in `REPOSITORY_PAGE_BANNER_ASSETS`. All nine belong to the `illustration` category and have individual `ASSET_PROVENANCE.toml` entries and SPDX headers. Other illustrations remain under `assets/graphics/illustrations/`.
- **Build security:** The builder validates XML and rejects active/embedded elements and resource references. `<style>` and `<link>` elements are forbidden; `url(...)` is accepted only for local SVG fragment references, and `@import` is forbidden.
- **Basis:** Requirements for local assets, Clean Room practice, asset provenance, and bilingual navigation; the need for a legible banner with a single Moonwell wordmark and the ability to edit semantic layers without allowing the assembled output to drift.
- **Implementation:** `README.md`, `README.en-US.md`, `repository-page/README.md`, `repository-page/README.en-US.md`, `repository-page/banner/manifest.toml`, `repository-page/tools/build_banner.py`, `repository-page/assets/`, `ASSET_PROVENANCE.toml`, `scripts/check_project.py`, `tests/test_repository_page.py`, `tests/test_check_project.py`, `docs/MEDIA_SYSTEM.md`, `docs/VALIDATION_POLICY.md`, and their English documentation editions.
- **Acceptance criteria:** GitHub README pages contain working HTML links to both language editions; maintenance guides have reciprocal language navigation; the Russian layer table is fully localized; assembly is deterministic and the generated SVG matches its manifest and sources; all nine files are registered; the validator permits only the banner allowlist and rejects arbitrary files under `repository-page/assets/`; SVG sources contain no external network resources or CSS imports.
- **Validation:** The source structure and provenance records were reviewed. After these corrections, automated tests, the repository validator, CI, and a manual review of the README as actually rendered on GitHub must be completed separately; they are not claimed as passed until performed.
- **Limitations:** The committed assembled SVG is a static export; GitHub does not run the builder when rendering README files. The eight layers are specific to this composition and do not constitute a universal graphics pipeline or public API.

### MW-DEC-032 — Rebuilt banner composition: moonlit landscape with a tree and well

- **Type:** Current decision
- **Decision date:** 2026-12-09
- **Context:** The previous composition with a stone archway and a waterside spring did not match the selected Moonwell subject and did not clearly express the project's central visual anchors. The existing modular build approach remains useful, but its content and layer names must accurately describe the artwork.
- **Need:** Create an original, restrained, recognizable repository banner in which a moonlit evening, a mature tree, and a stone well form one convincing scene, while the Moonwell wordmark remains clear.
- **Constraints:** Clean Room; original vector artwork only; 1200 × 400 canvas; eight coordinated semantic SVG modules; no external images, fonts, links, network dependencies, or borrowed game assets; GPL-3.0-only; individual SPDX notices and provenance records for every file.
- **Options considered:** Keep the previous composition and replace individual elements; create one new SVG without modular sources; design a complete new scene and then divide it into eight modules with shared coordinates and a fixed assembly order. The third option was selected.
- **Decision:** Replace all previous source layers and the assembled SVG. The new composition contains: night atmosphere and shared definitions; the moon and sparse stars; the single Moonwell wordmark; distant terrain; a mature tree with an organic canopy, branches, trunk, and roots; a stone well with an elliptical opening, rim thickness, masonry side wall, and supporting base; water and reflection; and a near bank. The manifest defines the paint order. Shared gradients are declared only in the first layer.
- **Composition requirements:** The well must read as a physical stone object, not an archway or decorative bowl; the opening ellipse, inner surface, outer wall, and base must agree in perspective. The tree must have a continuous canopy and branch structure leading into a trunk and roots that visibly meet the bank. Tree and well scale must be compatible; neither object should break into unrelated silhouettes. The moon reflection belongs only to the water and follows its horizontal surface. The wordmark remains in open sky, avoids object intersections, and stays legible when reduced.
- **Visual constraints:** Restrained night palette, clear hierarchy of large masses, selective material details, and no noisy textures, decorative clutter, accidental tangencies, or unjustified outlines. Landscape forms have considered beginnings and endings; the background fills the canvas deliberately rather than through accidental cropping.
- **Provenance and rights:** The assembled SVG and eight modules are original AI-assisted Moonwell materials created internally. Each file records creator = Deatrid (AI-assisted), rights_holder = Deatrid, copyright = 2026 Deatrid, origin = created-internally, and status = approved; each SVG contains SPDX-FileCopyrightText: 2026 Deatrid and SPDX-License-Identifier: GPL-3.0-only. The ASSET_PROVENANCE.toml records match the paths and layer purposes. No third-party materials are included.
- **Implementation:** Eight source files under repository-page/assets/banner/layers/, repository-page/banner/manifest.toml, repository-page/tools/build_banner.py, assembled repository-page/assets/moonwell-repository-banner.svg, ASSET_PROVENANCE.toml, the allowlist in scripts/check_project.py, tests/test_repository_page.py, both repository-page guides, examples/media/index.html, both root README files, and both editions of docs/MEDIA_STYLE.md.
- **Acceptance criteria:** The manifest lists eight existing files in the correct order; the assembled SVG deterministically matches the build; all SVG files are valid, share the same canvas, and use unique IDs; forbidden elements and external resources are absent; the well and tree are present and the archway is absent; Moonwell is the only text element; all nine files have matching SPDX notices and provenance records; the allowlist permits exactly these nine paths.
- **Validation:** The module structure and SVG content have been authored and committed to the experimental branch. The builder check, full unit test suite, project validator, CI, and manual visual review in a real browser must be performed separately. They are not claimed as passed before execution.
- **Limitations:** The banner remains a decorative documentation illustration, not part of the interface prototype or a universal layer template. Its modules are designed for joint assembly and are not independent illustrations or a public API.

### MW-DEC-033 — Restore the stone arch and varied stylized woodland

- **Type:** Corrective decision; supersedes the artistic direction of MW-DEC-032.
- **Decision date:** 2026-12-09.
- **Context:** The previous banner revision replaced the architectural arch with a solitary well and replaced a group of stylized trees with one more highly detailed tree. This changed the original artistic intent: the architectural anchor, silhouette variety, and consistent level of simplification were lost. The modular assembly and asset-provenance policy remain in force.
- **Need:** Restore a coherent moonlit landscape in which a stone arch and a group of varied but consistently simplified trees form an expressive, believable composition while the Moonwell wordmark remains clear.
- **Constraints:** Clean Room; original vector geometry; 1200 × 400 canvas; eight modules with shared coordinates and a fixed order; no external images, fonts, network links, game assets, or third-party fragments; GPL-3.0-only; an SPDX header and individual provenance record for each of the nine files.
- **Decision:** Replace the solitary mature tree and well with a stone archway and varied stylized woodland. Retain eight layers: atmosphere; celestial objects; wordmark; distant terrain; tree group; water and reflection; stone arch; foreground. Align the moon and its reflection on one compositional axis. Construct the arch as a coherent opening with a continuous ring, voussoirs, intrados, piers, and foundations. The grove includes a broad deciduous tree, a slender spruce, a low spreading tree, and a narrower columnar silhouette.
- **Artistic requirements:** All trees retain the same degree of graphic simplification; variation comes from height, width, crown shape, and branching rather than fine rendering. Do not introduce one dominant, highly detailed tree, identical round crowns, toy-like forms, noisy textures, or decorative clutter. Preserve restrained moonlit lighting, spatial depth, contact with the banks, and natural contour endings.
- **Provenance and rights:** The assembled SVG and eight modules are original AI-assisted Moonwell materials created internally. Each file retains `creator = "Deatrid (AI-assisted)"`, `rights_holder = "Deatrid"`, `copyright = ["2026 Deatrid"]`, `origin = "created-internally"`, `status = "approved"`, and SPDX `GPL-3.0-only`. No third-party assets or borrowed game forms are used.
- **Implementation:** `repository-page/assets/banner/layers/05-woodland.svg`, `06-water-reflection.svg`, `07-stone-arch.svg`, the remaining shared layers, `repository-page/banner/manifest.toml`, `repository-page/tools/build_banner.py`, the assembled SVG, `ASSET_PROVENANCE.toml`, the validator allowlist, regression tests, both README files, the gallery, and both editions of `docs/MEDIA_STYLE.md`.
- **Acceptance criteria:** The manifest contains eight existing modules in the correct order; the assembled SVG matches deterministic builder output; the composition contains the arch and four distinct simplified tree silhouettes, with no well or solitary detailed tree; Moonwell is the only text element; all nine files have matching SPDX headers, metadata, and individual provenance records; the artwork has no external references or active content.
- **Validation:** The composition was visually reviewed after an SVG render. XML, shared canvas, identifier uniqueness, local references, module count, and registry consistency are checked separately. The full Moonwell test suite, project validator, and CI are not considered passed without a separate run in the repository.
- **Limitations:** The banner remains a static documentation illustration. Its modules are specific to this scene and do not constitute a universal library of trees, architecture, or graphic components.

### MW-DEC-034 — Artistic refinement of the repository-page vector banner

- **Type:** corrective refinement; clarifies the visual criteria of MW-DEC-033 without changing its subject.
- **Decision date:** 2026-12-09.
- **Context:** Manual review of the previous draft found an unbalanced composition: the wordmark, moon, and arch competed for attention; tree silhouettes differed in rendering language as well as shape; the stone arch read as a simplified sign; and the reflection looked like a bright vertical stream that did not follow the moon's position.
- **Decision:** retain the original eight-layer modular SVG illustration and redesign it as one coherent landscape. The wordmark occupies open space on the left; the moon sits in the upper-right sky; its reflection is made of short, broken horizontal glints farther down the water. The moon and reflection retain a clear shared axis but do not have to coincide with the arch's geometric center. The stone arch reads through a continuous arch ring, radially oriented voussoirs, a distinct intrados, piers with masonry courses, and separate foundations. The grove retains four distinct silhouettes — broadleaf tree, spruce, low spreading tree, and columnar form — within one consistent level of stylization and detail.
- **Composition constraints:** do not replace the reflection with a bright stripe or waterfall; avoid toy-like pictograms, identical cloud crowns, overly geometric trees, accidental tangencies, artificial horizontal shoreline bands, and unintended object cropping. Water and bank contours must read as parts of one spatial scene.
- **Clean Room and rights:** geometry is authored directly in the project's SVG sources; no external images, fonts, network resources, game materials, or third-party fragments are used. The 1200 × 400 canvas, eight source modules, deterministic assembly, SPDX GPL-3.0-only notices, and nine provenance records with their existing paths are retained.
- **Implementation:** updated the eight SVG modules, manifest, and assembled SVG; refined the bilingual style and banner-maintenance guidance; extended regression checks for the arch and reflection semantic IDs.
- **Validation:** a local render from the SVG sources was reviewed at 1800 × 600. The local assembly check verifies XML structure, shared canvas, the single shared definitions block in the first layer, and unique IDs. The repository's full test suite, official builder, validator, and CI must be run separately and are not considered passed until actually executed.
- **Limitations:** the banner remains a static documentation illustration. Final artistic acceptance remains with the project owner; this decision records the agreed criteria and technical implementation rather than replacing visual review.
