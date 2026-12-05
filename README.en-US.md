# Moonwell

**Small, reusable UI concepts for clear and comfortable interfaces.**

Moonwell is a compact collection of interface concepts and interaction patterns. It is intended as a practical starting point for small applications: understandable layouts, predictable controls, restrained visual language, and no unnecessary machinery.

The visual direction takes broad inspiration from the atmosphere of classic fantasy adventure games—especially *The Legend of Zelda: Ocarina of Time* and *Majora's Mask*—without reproducing their screens, artwork, assets, code, or distinctive protected designs.

> **Design principle:** useful first, quiet by default, distinctive through restraint.

Russian (primary): [README.md](README.md).

## What this repository is

- A set of interface concepts for different everyday tasks.
- A small, dependency-free reference demo showing how those concepts can work.
- A written design system: principles, tokens, component guidance, accessibility notes, and scope.

## What it is not

- Not a full UI framework or component package yet.
- Not a pixel-perfect recreation of a Nintendo 64 game interface.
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

Moonwell is an independent implementation. The reference games are used only to discuss high-level qualities such as mood, color relationships, hierarchy, and the contrast between calm and unusual spaces. No game source code, extracted assets, screenshots, textures, logos, character designs, or copied screen layouts are included.

See [docs/CLEAN_ROOM.md](docs/CLEAN_ROOM.md) and [docs/DESIGN_PRINCIPLES.md](docs/DESIGN_PRINCIPLES.md).

## Project status

**Early concept / reference implementation.** The demo is intended to validate the direction and interaction patterns. It is not yet a published component library with a stable API, package distribution, or framework adapters.

## License

No open-source license has been selected yet. Until a license is added, the repository should be treated as all-rights-reserved by default. Choose a license before accepting external contributions or encouraging reuse.
