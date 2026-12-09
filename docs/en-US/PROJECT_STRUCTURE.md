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
├── index.html            # GitHub Pages preview landing page
├── .editorconfig
├── .gitattributes
├── .github/workflows/
├── .gitignore
├── assets/
│   └── graphics/
│       ├── icons/
│       │   └── *.svg
│       └── illustrations/
│           └── overview-welcome.svg
├── docs/
│   ├── *.md
│   └── en-US/
├── examples/
│   ├── media/
│   │   └── index.html
│   └── overview/
│       ├── app.js
│       ├── index.html
│       └── styles.css
├── repository-page/
│   ├── assets/
│   │   ├── moonwell-repository-banner.svg
│   │   └── banner/layers/*.svg
│   ├── banner/manifest.toml
│   ├── tools/build_banner.py
│   └── README*.md
├── scripts/
├── tests/
├── ASSET_PROVENANCE.toml
├── LICENSE
├── README.md
├── README.en-US.md
├── requirements-doc-checks.txt
└── SPDX_POLICY.toml
~~~

This layout describes the current foundation. It does not imply that a component library, application, or public API has already been implemented.

The root `README.md` and `README.en-US.md` remain the repository-page entry points because GitHub renders those files automatically. The `repository-page/` directory contains the materials specific to maintaining that page: the banner's source SVG layers, paint-order manifest, reproducible builder, assembled banner, and bilingual maintenance guide. The assembled SVG is stored in the page asset directory and referenced directly by the README; GitHub does not need to run the builder to display it.

The root `index.html` is a separate bilingual static landing page for the two published previews. It links to the original demonstration directories rather than copying their files. GitHub Pages can publish it directly from `main` and the repository root (`/(root)`).

## 3. Directory responsibilities

| Path | Purpose | Expansion condition |
| --- | --- | --- |
| .github/workflows/ | Unprivileged CI checks | Minimal permissions and manual review of changes |
| docs/ | Russian normative and technical documentation | English pair in docs/en-US/ |
| scripts/ | Local maintenance tools | Validator logic has regression tests |
| tests/ | Automated tests | Organized by checked logic and test level |
| src/ | Future component and shared-module sources | After the library architecture is approved |
| examples/ | Standalone usage demonstrations | A demo does not replace component source or claim to be a stable API |
| repository-page/ | README-specific source assets, assembly tools, and maintenance guide | Root README files remain GitHub's required entry points; the published banner is assembled from modular sources |
| assets/ | Original or admitted third-party media resources | Directories are created with the first admitted file; every file is registered in ASSET_PROVENANCE.toml and has SPDX metadata |

## 4. Target media layout

The layout shows the current icon and Overview illustration directories. Texture, additional illustration, motion, and audio directories are created only with the first justified and reviewed file.

~~~text
assets/
└── graphics/
    ├── icons/          # current: original SVG icon set
    ├── illustrations/  # current: Overview welcome illustration
    └── textures/       # future, when justified

# Future categories, not created:
# assets/motion/
# assets/audio/ui/
~~~

Locations are determined by the category in ASSET_PROVENANCE.toml: `icon`, `texture`, `illustration`, `motion`, or `ui-sound`. The validator checks that category and path agree. Illustrations have one scoped exception: the repository-page banner and its source modules are stored under `repository-page/assets/`; other illustrations remain under `assets/graphics/illustrations/`. Background music is not part of the baseline media set.

Each media file must have a provenance record with its media type, category, creator, rights holder, exact `copyright` notice list, creation or acquisition date, purpose, source, and admission status. Notices must match the file's SPDX metadata or sidecar and, for third-party materials, `SPDX_POLICY.toml`. Binary formats use a `.license` sidecar when the format does not support suitable comments.

The src/, examples/, and assets/ subdirectories do not need to exist before their corresponding content does.

## 5. Separation of source, demonstrations, and tests

- A component has one primary source; demonstrations use it rather than copying its implementation.
- A prototype is labeled as such and is not presented as a stable component.
- Tests do not depend on personal data, third-party network services, or unstable remote resources.
- Compiled files, temporary artifacts, caches, virtual environments, and local reports are not committed without a separate rationale.
- Screenshots and visual baselines are admitted only after the test environment, purpose, and provenance of each set have been defined.

## 6. Technology neutrality

The structure does not prescribe a specific UI framework, language, bundler, package manager, or browser-testing stack. Technology choices must be based on a project need and assessed for accessibility, maintenance, compatibility, performance, security, licensing, and complexity.

Do not create package.json, Vite configuration, Playwright setup, or other infrastructure before an implementation exists that it will serve.

## 7. Structural changes

A structural change is complete only when the purpose of the new path, structure map, README links, SPDX and asset registry, validator and tests, and affected Russian and English editions have been updated.

A decision that changes the public component architecture must also be recorded in the project decision log.

## 8. Initial demonstration concepts

The `examples/overview/` directory contains Moonwell's first standalone prototype: `index.html`, `styles.css`, and `app.js`. It validates visual and interaction principles; it is not a stable library, component, or API. Demonstrations use original source files only, load no external resources, and require no build system.

The Overview prototype provides five distinct views: a summary dashboard, task list, activity timeline, schedule agenda, and editable notes. Their data is local to the open page and is not persisted. The normative concept map and acceptance criteria are described in [INTERFACE_CONCEPTS.md](INTERFACE_CONCEPTS.md). Further concept areas are added one at a time after their user task, states, and acceptance criteria have been specified.
