<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Moonwell

**Small, reusable UI concepts for clear and comfortable interfaces.**

Moonwell is a compact collection of interface concepts and interaction patterns. It is intended as a practical starting point for small applications: understandable layouts, predictable controls, restrained visual language, and no unnecessary machinery.

The visual direction uses a calm foundation, natural colour relationships, clear hierarchy, and a small number of expressive accents. It is defined through Moonwell's own design principles rather than by reproducing a particular artistic source.

> **Design principle:** useful first, quiet by default, distinctive through restraint.

Russian (primary): [README.md](README.md).

## What this repository is

- A set of interface concepts for different everyday tasks.
- A small, dependency-free reference demo showing how those concepts can work.
- A written design system: principles, tokens, decision log, component guidance, accessibility notes, and scope.

## What it is not

- Not a full UI framework or component package yet.
- Not a pixel-perfect recreation of any existing product's interface.
- Not a texture or visual-effects showcase.
- Not tied to a specific JavaScript framework or application stack.

## Concepts in the demo

| Concept | Purpose |
| --- | --- |
| Overview | A compact dashboard for status, recent activity, and common actions. |
| Settings | Clear preferences with familiar controls and concise descriptions. |
| Library | A searchable, filterable collection of entries. |
| Workspace | A focused edit form with a small number of fields and one clear primary action. |
| Dialogs | Confirmation and creation patterns with visible, reversible actions. |

## Languages

- **Russian (ru)** is the primary project language.
- **English (US) (en-US)** is available as an additional locale.
- The demo language selector remembers your choice in the browser.
- Russian documentation is in `docs/`; English documentation is in `docs/en-US/`.

## Run the demo

The demo is plain HTML, CSS, and JavaScript. It has no build step and no external dependencies.

From the repository root, run:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000> in a browser. On Windows, `py -m http.server 8000` can be used instead.

## Repository layout

```text
moonwell/
├── index.html
├── styles.css
├── app.js
├── LICENSE
├── COPYRIGHT.md
├── CHANGELOG.en-US.md
├── README.md                 # Russian (primary)
├── README.en-US.md           # English (US)
└── docs/
    ├── *.md                  # Russian (primary)
    └── en-US/                # English (US) translations
```

## Design priorities

1. **Functional:** every element has a clear job.
2. **Simple:** prefer familiar patterns over clever interaction.
3. **Lightweight:** no runtime dependencies, generated textures, or heavy effects.
4. **Concise:** show the information needed for the current task, not everything at once.
5. **Consistent:** repeated patterns behave and look alike.
6. **Atmospheric:** use restrained color, proportion, shape, and iconography to create character without visual noise.

## Clean-room approach

Moonwell uses an independent-implementation workflow: research into specific references stays in the Dirty Room, while this repository receives only neutral requirements and Moonwell's own decisions. Information architecture, markup, styles, icons, and examples are created for Moonwell's tasks. This is a Clean Room-inspired workflow, not a claim of legal certification.

The transfer rules and change-recording process are described in [docs/CLEAN_ROOM.md](docs/CLEAN_ROOM.md). Significant decisions are recorded in [docs/DECISION_LOG.md](docs/DECISION_LOG.md).

## Project status

**Early concept / reference implementation.** The demo is intended to validate the direction and interaction patterns. It is not yet a published component library with a stable API, package distribution, or framework adapters.

## License

All original Moonwell materials — source code, HTML/CSS/JavaScript, original artwork, documentation, and specifications — are licensed under the **GNU General Public License v3.0 or any later version** (`GPL-3.0-or-later`). The complete licence text is provided in [LICENSE](LICENSE).

Any third-party material added in the future must be clearly identified with its own copyright and licensing information. The project licence does not override separate rights in such material.


## Copyright and modification notice

Copyright (C) 2026 Deatrid.

This version was modified by Deatrid on 2026-12-05. Git history has been preserved without rewriting. The changes are listed in CHANGELOG.en-US.md. Local checks run with python3 scripts/check_project.py and automatically through GitHub Actions.

The demo displays a copyright, no-warranty, and GPL-3.0-or-later redistribution notice. The full licence text is linked in the page footer.
