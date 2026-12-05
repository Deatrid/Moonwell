<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Decision log

This log records why Moonwell is structured as it is, which neutral requirements led to each decision, and where the decision is implemented.

## Record-keeping rules

- Every significant decision receives a permanent identifier: `MW-DEC-NNN`.
- New records are created before implementation or when the corresponding specification is approved.
- Each record states the context, neutral requirement, decision, affected files, and validation method.
- Unknown historical details must remain marked as unknown. Do not retroactively invent dates, authors, discussions, or tests.
- When a decision changes, preserve the old record and create a new one that supersedes it.
- Specific references, links, screenshots, and notes about distinctive source details stay in the Dirty Room. This log contains only independently phrased requirements and Moonwell decisions.

### Record types

- **Retrospective baseline** — a summary reconstructed from existing files and repository history. It does not prove when or how the original decision was made.
- **Current decision** — a decision recorded before implementation or when its specification is approved.

---

## Baseline decisions

The following records were added on 2026-12-05 while documenting the repository's existing state. The original decision dates were not recorded. These entries describe the observable project baseline; they do not reconstruct undocumented discussions.

### MW-DEC-001 — Project purpose and boundaries

- **Type:** retrospective baseline
- **Original decision date:** unknown
- **Context:** small applications need clear starting points for layout and interaction, but do not necessarily need a full UI framework.
- **Neutral requirement:** provide compact, adaptable interface concepts without coupling them to a specific JavaScript framework.
- **Decision:** Moonwell is a collection of reusable UI concepts and a pattern demo, not a production-ready component package.
- **Basis:** the purpose and scope described in `README.md` and `docs/PROJECT_BRIEF.md`.
- **Implementation:** `index.html`, `styles.css`, `app.js`, `docs/CONCEPTS.md`.
- **Validation:** compare new features with the project purpose and non-goals before adding them.
- **Historical note:** no separate record of the original discussion is available.

### MW-DEC-002 — Five baseline interface areas

- **Type:** retrospective baseline
- **Original decision date:** unknown
- **Context:** the demo needs a small but varied set of common tasks.
- **Neutral requirement:** demonstrate application overview, preference configuration, collection management, entry editing, and feedback.
- **Decision:** use five concepts — Overview, Settings, Library, Workspace, and Dialogs.
- **Basis:** the concept descriptions and matching sections in the current demo.
- **Implementation:** `index.html`, `app.js`, `docs/CONCEPTS.md`.
- **Validation:** each concept must demonstrate a distinct task and predictable behaviour; add new areas only when a separate user task justifies them.
- **Historical note:** the original comparison of alternatives was not preserved.

### MW-DEC-003 — Restrained, original visual system

- **Type:** retrospective baseline
- **Original decision date:** unknown
- **Context:** visual styling should support hierarchy and orientation without obstructing work.
- **Neutral requirement:** create a coherent appearance using colour, typography, spacing, geometry, and original iconography.
- **Decision:** use flat surfaces, a limited palette, repeatable spacing and radius scales, system typography, and simple original SVG forms; avoid simulated materials and decorative effects without a functional reason.
- **Basis:** `docs/TOKENS.md`, `docs/DESIGN_PRINCIPLES.md`, and the current styles.
- **Implementation:** `styles.css` and inline SVG artwork in `index.html`.
- **Validation:** assess each element by whether it clarifies hierarchy, state, or action.
- **Historical note:** the exact history of individual token choices was not recorded.

### MW-DEC-004 — Minimal technology stack

- **Type:** retrospective baseline
- **Original decision date:** unknown
- **Context:** at the concept-validation stage, a complex build pipeline and runtime dependencies provide little value.
- **Neutral requirement:** the demo should run locally, remain easy to inspect, and require no package installation.
- **Decision:** use plain HTML, CSS, and JavaScript with no build step or external runtime libraries.
- **Basis:** the README run instructions and current source files.
- **Implementation:** `index.html`, `styles.css`, `app.js`.
- **Validation:** run through a local HTTP server; document the need, source, and licence of any future dependency.
- **Historical note:** comparisons with alternative stacks are not recorded in the repository.

### MW-DEC-005 — Russian primary language and en-US secondary localisation

- **Type:** retrospective baseline
- **Original decision date:** unknown
- **Context:** the documentation and demo should be available in the project's primary language and an additional language.
- **Neutral requirement:** support Russian and English localisation without maintaining separate implementations.
- **Decision:** Russian (`ru`) is the primary language; US English (`en-US`) is the secondary locale.
- **Basis:** `README.md`, `README.en-US.md`, `docs/LOCALIZATION.md`, and the locale selector implementation.
- **Implementation:** `index.html`, `app.js`, and the `docs/` and `docs/en-US/` directories.
- **Validation:** check labels, accessible names, messages, search, and dynamically added entries in both locales.
- **Historical note:** the reasons for choosing these languages were not documented separately.

### MW-DEC-006 — Preserve the baseline history and separate future changes

- **Type:** retrospective baseline
- **Decision documented:** 2026-12-05
- **Context:** the repository's first commit, `bba06b866ae0a35dabe515eeb9df8fba3f985711`, added documentation and implementation together. That history cannot prove that the original specifications were committed separately before the code.
- **Neutral requirement:** future changes should make the path from requirement to decision, and from decision to implementation, traceable.
- **Decision:** do not rewrite the original history or describe it as more detailed than it is. From this workflow onward, record the neutral specification and decision-log entry in a separate commit, then add the implementation in a separate commit that references the decision ID.
- **Basis:** the available Git history and current repository structure.
- **Process implementation:** the rules in `docs/CLEAN_ROOM.md` and this log.
- **Validation:** each significant implementation must have a preceding or explicitly associated decision ID and a separate implementation commit.
- **Historical note:** separation of the initial development cannot be established retroactively. This limitation remains part of the repository history.


### MW-DEC-007 — Remove source-specific references from current Clean Room documentation

- **Type:** current decision
- **Decision date:** 2026-12-05
- **Context:** earlier versions of the README and design-principles document named specific works and assigned an exact percentage to their presumed influence. Those details belong to the research context and are not needed for independent implementation.
- **Neutral requirement:** public Clean Room documentation must describe only requirements and visual qualities that make sense independently of any particular reference.
- **Decision:** replace titles and specific ratios in the current branch with neutral language; keep details about specific references in the Dirty Room. Do not rewrite old commits: earlier document versions remain accessible in Git history and are not the current specification.
- **Basis:** the boundary between research and independent implementation established by the Clean Room policy.
- **Implementation:** `README.md`, `README.en-US.md`, `docs/DESIGN_PRINCIPLES.md`, `docs/en-US/DESIGN_PRINCIPLES.md`, `docs/CLEAN_ROOM.md`, and `docs/en-US/CLEAN_ROOM.md`.
- **Validation:** a search of the current default-branch contents for the previously named references returned no matches.
- **Historical note:** this removes the details from current documents, not from old commits. Purging the entire history would require a separately coordinated Git-history rewrite and remote-branch update; that was not performed as part of this change.


### MW-DEC-008 — One licence for original project materials

- **Type:** current decision
- **Decision date:** 2026-12-05
- **Context:** the project needs clear and consistent terms for using, modifying, and distributing its original code and documentation.
- **Neutral requirement:** grant users the rights to use, study, modify, and distribute original Moonwell materials while preserving copyleft terms for distributed derivative works.
- **Options considered:** the selected option is GNU GPL version 3 or any later version. Other options were not recorded as formally compared in this decision.
- **Decision:** license all original Moonwell materials under the GNU General Public License v3.0 or later; SPDX: `GPL-3.0-or-later`.
- **Basis:** the project owner's explicit choice on 2026-12-05.
- **Implementation:** root `LICENSE`; README licence sections; SPDX identifiers in source files and documentation.
- **Validation:** check that the complete licence text is present, SPDX identifiers are consistent, and README wording matches. Identify third-party material separately and do not include it under the project licence without the necessary rights.
- **Note:** this decision applies only to material owned by the Moonwell rights holder or material they are authorized to license. Adding a licence notice does not change rights in third-party material.


### MW-DEC-009 — Copyright notices and modification date

- **Type:** current decision
- **Decision date:** 2026-12-05
- **Context:** SPDX was already declared, but the project had no separate copyright notice or explicit modification notice for the current version.
- **Neutral requirement:** maintained source files must state copyright and licence information; the modified version must identify the modification and date.
- **Decision:** add Copyright (C) 2026 Deatrid, SPDX-License-Identifier: GPL-3.0-or-later, and Modified by Deatrid on 2026-12-05 to maintained source and documentation; create COPYRIGHT.md and CHANGELOG.md; add a visible LICENSE link to the demo.
- **Basis:** the repository owner and commit author appear as Deatrid. This supports the chosen identifier but is not an independent legal determination of ownership. Correct the notices before distribution if the rights holder differs.
- **Implementation:** root READMEs, COPYRIGHT.md, CHANGELOG.md, demo source, and documentation. Commits: [90e7bdfa](https://github.com/Deatrid/Moonwell/commit/90e7bdfa11c4b7525478ee3b0d71ba431119235d), [4ebf5aac](https://github.com/Deatrid/Moonwell/commit/4ebf5aac74d2b0d69e03563ee63c239eea7ed73f), [175e27e0](https://github.com/Deatrid/Moonwell/commit/175e27e08fb1c5962f60b7c4b0f4168626f0d938), [07ddc461](https://github.com/Deatrid/Moonwell/commit/07ddc4618f186ad77f6b2dbc19828cc4f12c4318), [80c01803](https://github.com/Deatrid/Moonwell/commit/80c01803c73c3840fb17d5f3b173b53e6f9dccb3).
- **Validation:** automated checks for SPDX, copyright, and date notices; manual review of the visible LICENSE link in the UI.
- **Qualification:** this decision does not change rights in third-party materials.

### MW-DEC-010 — Asset provenance register and automated checks

- **Type:** current decision
- **Decision date:** 2026-12-05
- **Context:** earlier documentation contained neither an inventory of existing SVGs nor automated checks for basic licensing metadata.
- **Neutral requirement:** record the provenance of every asset and validate metadata, licence consistency, and accidental external runtime references.
- **Decision:** create bilingual registers at docs/ASSET_PROVENANCE.md and docs/en-US/ASSET_PROVENANCE.md; assign stable IDs to the six SVGs; add scripts/check_project.py and a GitHub Actions workflow.
- **Basis:** an inventory of index.html on 2026-12-05 and the need for repeatable checks.
- **Implementation:** the registers, index.html, scripts/check_project.py, and .github/workflows/validate.yml. Commits: specification and register [63aa472e](https://github.com/Deatrid/Moonwell/commit/63aa472e43701f0e17356510fee1b7d82a1d572d), implementation [90e7bdfa](https://github.com/Deatrid/Moonwell/commit/90e7bdfa11c4b7525478ee3b0d71ba431119235d), automated checks [98f19bff](https://github.com/Deatrid/Moonwell/commit/98f19bfffcbe2e618010e306f96144fece503ee7).
- **Validation:** python3 scripts/check_project.py locally and through GitHub Actions on pushes and pull requests.
- **Provenance qualification:** the available history does not establish the author or source of the six existing SVGs. The register leaves them as “verification required”; the absence of an external source link is not proof of original authorship.

---

## Template for a new record

Copy this template and assign the next available ID.

```markdown
### MW-DEC-NNN — Short title

- **Type:** current decision
- **Decision date:** YYYY-MM-DD
- **Context:** the user or technical problem to solve.
- **Neutral requirement:** what the system must do, without reference to another implementation.
- **Options considered:** only options that were actually discussed; say so when none were.
- **Decision:** the selected option and why.
- **Basis:** original observations, user requirements, standards, or permitted sources.
- **Implementation:** files and commits that implement the decision.
- **Validation:** acceptance criteria and checks performed.
- **Provenance:** where the requirements came from; do not move links to specific references into the Clean Room.
```

