<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Design tokens

The values below are the initial visual vocabulary used by the reference demo. They are starting points, not immutable brand rules.

## Colour

| Token | Value | Intended use |
| --- | --- | --- |
| `page` | `#F4F2EB` | Application canvas |
| `surface` | `#FFFEFA` | Primary content surfaces |
| `surface-soft` | `#F8F7F1` | Secondary surface or input fill |
| `surface-muted` | `#EEECE3` | Quiet navigation and grouped regions |
| `line` | `#DDD9CE` | Standard borders and separators |
| `line-strong` | `#CBC6B8` | Emphasised borders |
| `ink` | `#29332D` | Primary text |
| `ink-soft` | `#657067` | Supporting text |
| `ink-faint` | `#8A9188` | Metadata and quiet labels |
| `accent` | `#526B55` | Primary accent |
| `accent-strong` | `#3F5945` | Primary actions and selected states |
| `gold` | `#A7834A` | Restrained warm accent |
| `blue` | `#607889` | Informational/cool accent |
| `clay` | `#A66A55` | Optional warm accent |
| `danger` | `#965D55` | Destructive actions |

Use semantic tokens in components rather than embedding arbitrary colours. Check contrast whenever a token is used for text or control states.

## Typography

- **Display:** a system serif stack for short page and section headings. It adds a quiet editorial quality without requiring a remote font.
- **Interface:** system sans-serif stack for body text, labels, and controls.
- **Hierarchy:** rely on size, weight, spacing, and colour before adding more font families.
- **Readability:** do not use decorative lettering for instructions, field labels, or long text.

## Spacing

Use a small, repeatable scale. Suggested base steps: `4, 8, 12, 16, 20, 24, 32, 40, 48` px. Prefer consistent gaps over one-off margins.

## Shape

- Small controls: 7–9 px radius.
- Cards and panels: 10–14 px radius.
- Pills: reserved for short status or filter states, not every label.
- Borders: 1 px solid neutral line; use stronger borders only for focus, selection, or grouping.

## Elevation

- Prefer flat surfaces and clear borders.
- Use a very subtle shadow only when separation from the page genuinely improves hierarchy.
- Avoid layered shadows, glow, bevels, and heavy blur.

## Motion

- Short and restrained transitions only when they communicate a state change.
- Never make motion necessary to understand content.
- Honour `prefers-reduced-motion`.

## Icons

- Use simple original line or silhouette icons.
- Keep stroke weight consistent.
- Do not rely on colour alone to communicate meaning.
- Label controls with text or accessible names.
- Avoid copying recognizable symbols from reference games.

## No texture policy

Moonwell does not use generated or procedural textures, image-based surface fills, noise overlays, grain, faux parchment, stone, wood, or cloth. Visual character comes from flat colours, spacing, typography, simple geometry, and restrained iconography.
