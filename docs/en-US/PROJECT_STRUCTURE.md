<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Project Structure

- **Status:** Normative technical layout.
- **Primary edition:** Russian.
- **English edition:** This document.

## 1. Organization principle

Moonwell's structure must separate product materials, documentation, validation, maintenance tooling, and external assets. Directories must not be created speculatively without a defined purpose. A new top-level directory or file type is introduced together with a decision describing its purpose, validation rules, and licensing requirements.

The tree below describes the current infrastructure and target directories that will be added after the corresponding implementation area is approved.

```text
Moonwell/
├── .github/
│   └── workflows/
│       └── quality-checks.yml
├── docs/
│   ├── PROJECT_PRINCIPLES.md
│   ├── PROJECT_STRUCTURE.md
│   ├── DEVELOPMENT_WORKFLOW.md
│   ├── QUALITY_ASSURANCE.md
│   ├── CI_TRUST_MODEL.md
│   ├── SPDX_POLICY.md
│   ├── ASSET_PROVENANCE.md
│   └── en-US/
│       └── <matching English documents>
├── scripts/
│   └── check_project.py
├── tests/
│   └── test_check_project.py
├── src/                 # add after implementation architecture is approved
├── examples/             # standalone demonstrations, when approved
├── assets/               # approved project assets with provenance records
├── ASSET_PROVENANCE.toml
├── SPDX_POLICY.toml
├── requirements-checks.txt
├── LICENSE
├── README.md
└── README.en-US.md
```

## 2. Directory responsibilities

| Path | Purpose | Rule |
| --- | --- | --- |
| `.github/workflows/` | Repository CI and automation | Minimal, reviewable workflows only; no hidden publishing or Git mutations |
| `docs/` | Normative and technical documentation | Russian edition stays at the primary path |
| `docs/en-US/` | English document editions | Same filenames and heading structure |
| `scripts/` | Validation and maintenance tools | Scripts need separate tests and must not perform unexpected network or mutating operations |
| `tests/` | Automated checks | Group tests by type and the module under test |
| `src/` | Future component source | Add after the architecture and build approach are decided |
| `examples/` | Standalone usage examples | Do not confuse a demonstration with a public API |
| `assets/` | Images, SVG, fonts, audio, and other assets | Every file is registered in `ASSET_PROVENANCE.toml` |

## 3. Separation of source, examples, and tests

- A component's source must not be duplicated in an example. An example should use the project component or, when it is an isolated prototype, be clearly labeled as a prototype.
- Examples must not contain undocumented dependencies or hidden network resources.
- Tests must not depend on real user data, external services, or unstable network resources.
- Build output, temporary files, caches, browser reports, and local virtual environments are not committed without a specific reason.
- Visual-regression screenshots are kept as controlled test baselines only after the process is approved; each baseline must also pass provenance review.

## 4. Technology decisions

This structure does not prescribe React, Vue, Svelte, Web Components, TypeScript, Node.js, Vite, Playwright, or another stack in advance. Each tool choice must be based on a requirement, alternatives, effects on accessibility, maintenance, performance, licensing, and complexity.

Before such a decision, repository documentation, standardized checks, and the minimum Python tooling required to maintain the repository are appropriate. Do not create a fictitious `src/`, `package.json`, or browser-test configuration without an implementation for it to serve.

## 5. Rules for extending the structure

A new directory or format may be added only when it has:

1. a defined purpose and maintenance responsibility;
2. authorship, SPDX, and provenance rules;
3. validation criteria and tests;
4. a localization pair when it contains normative documentation;
5. an updated structure map and README.

A structure change is not complete until the map, validator, and relevant tests agree.
