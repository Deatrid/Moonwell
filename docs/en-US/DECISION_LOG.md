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
- **Validation:** All unit tests must pass; the validator must exit with status 0 on a valid tree and a nonzero status on violations; the same checks run in GitHub Actions.
- **Limitation:** CI validates the revision, including its own validator and workflow; it is not an independent attestation of its own infrastructure. Changes to validation infrastructure require manual review.


### MW-DEC-012 — Machine-readable asset register and layered UI validation

- **Type:** Current decision.
- **Decision date:** 2026-12-07.
- **Context:** Moonwell is developing independent UI concepts with the prospect of component reuse. General Markdown and SPDX checks alone are insufficient to track artwork provenance and the future quality of interactive components.
- **Neutral requirement:** Every distributed asset must have a verifiable provenance record; UI quality must be checked at appropriate levels without prematurely introducing browser or build infrastructure.
- **Decision:** Add ASSET_PROVENANCE.toml as a machine-readable register, link third-party assets to exact SPDX entries, define the repository structure, a layered quality model, and component specification requirements. Introduce UI checks as executable components and a justified test stack become available.
- **Basis:** Technical audit of the current main branch and comparison of two technical-foundation variants; Clean Room, GPL-3.0-only, localization, and provenance requirements.
- **Implementation:** ASSET_PROVENANCE.toml, docs/PROJECT_STRUCTURE.md, docs/QUALITY_ASSURANCE.md, updated docs/DEVELOPMENT.md, docs/VALIDATION_POLICY.md, docs/SPDX_POLICY.md, scripts/check_project.py, and tests/test_check_project.py.
- **Validation:** The validator must reject unregistered assets, duplicate IDs or paths, invalid sources, missing files, and inconsistent SPDX entries; tests cover valid and invalid cases.
- **Limitation:** While no executable components exist, browser, integration, and visual tests describe future implementation criteria and are not claimed to be existing infrastructure.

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
