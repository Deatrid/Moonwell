<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Project Structure

**Status:** Normative repository layout  
**Authoritative edition:** Russian  
**Russian edition:** [Структура проекта Moonwell](../PROJECT_STRUCTURE.md)

## 1. Organization principles

Moonwell's structure reflects real project areas: normative documentation, source code, demonstrations, tests, maintenance tools, and approved resources.

A directory must not be created "for the future" without a defined purpose, content rules, licensing requirements, and validation. Empty directories and placeholder build configurations are not added merely to anticipate a possible architecture.

## 2. Current structure

~~~text
Moonwell/
├── .editorconfig
├── .github/workflows/
├── docs/
│   ├── *.md
│   └── en-US/
├── scripts/
├── tests/
├── ASSET_PROVENANCE.toml
├── SPDX_POLICY.toml
├── LICENSE
├── README.md
└── README.en-US.md
~~~

This layout describes the current foundation. It does not imply that a component library, application, or public API has already been implemented.

## 3. Directory responsibilities

| Path | Purpose | Expansion condition |
| --- | --- | --- |
| .github/workflows/ | Unprivileged CI checks | Minimal permissions and manual review of changes |
| docs/ | Russian normative and technical documentation | English pair in docs/en-US/ |
| scripts/ | Local maintenance tools | Validator logic has regression tests |
| tests/ | Automated tests | Organized by checked logic and test level |
| src/ | Future component and shared-module sources | After the library architecture is approved |
| examples/ | Standalone usage demonstrations | A demo does not replace component source or claim to be a stable API |
| assets/ | Original or admitted third-party resources | Every file is registered in ASSET_PROVENANCE.toml and has SPDX metadata |

The src/, examples/, and assets/ directories do not need to exist before their corresponding content does.

## 4. Separation of source, demonstrations, and tests

- A component has one primary source; demonstrations use it rather than copying its implementation.
- A prototype is labeled as such and is not presented as a stable component.
- Tests do not depend on personal data, third-party network services, or unstable remote resources.
- Compiled files, temporary artifacts, caches, virtual environments, and local reports are not committed without a separate rationale.
- Screenshots and visual baselines are admitted only after the test environment, purpose, and provenance of each set have been defined.

## 5. Technology neutrality

The structure does not prescribe a specific UI framework, language, bundler, package manager, or browser-testing stack. Technology choices must be based on a project need and assessed for accessibility, maintenance, compatibility, performance, security, licensing, and complexity.

Do not create package.json, Vite configuration, Playwright setup, or other infrastructure before an implementation exists that it will serve.

## 6. Structural changes

A structural change is complete only when the purpose of the new path, structure map, README links, SPDX and asset registry, validator and tests, and affected Russian and English editions have been updated.

A decision that changes the public component architecture must also be recorded in the project decision log.
