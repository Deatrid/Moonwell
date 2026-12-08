<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Media Style Guide

**Status:** Normative specification for the first original iconography edition  
**Authoritative edition:** Russian  
**Russian edition:** [Визуальная спецификация медиа Moonwell](../MEDIA_STYLE.md)

## 1. Purpose and scope

This document defines the visual contract for Moonwell's first original icon set. It refines the [Media System](MEDIA_SYSTEM.md) requirements but does not declare a component library, stable API, final palette, or completed visual system.

The first edition contains 16 standalone SVG files under `assets/graphics/icons/`. They support navigation across Moonwell's five concept areas and represent common interface actions and states.

## 2. Artistic direction

The icons follow Moonwell's shared direction: calm natural expression, simple geometry, clear function, and minimal decoration. The 70/30 Ocarina of Time / Majora's Mask reference defines atmosphere only; it is not a borrowing formula.

Do not transfer recognizable symbols, silhouettes, compositions, interface elements, textures, or game assets. Every icon uses independently designed geometry for its intended purpose.

Color is not assigned to individual icons. SVG files use `currentColor`, so contrast and hierarchy are determined by the surrounding interface. This guide does not establish Moonwell's final palette.

## 3. Geometry contract

| Property | First-edition value |
| --- | --- |
| Format | Standalone SVG |
| Coordinate system | `viewBox="0 0 24 24"` |
| Default size | 24 × 24 CSS px |
| Fill | None; base mode is `fill="none"` |
| Stroke | `currentColor`, width 1.75 |
| Lines and joins | Rounded caps and joins |
| External resources | Not permitted |
| Text inside artwork | Not permitted |

Geometry must remain within the viewBox and stay distinguishable when scaled down. Icons do not use shadows, gradients, filters, textures, embedded raster images, or network-dependent resources.

## 4. Icon set

| File | Purpose |
| --- | --- |
| `overview.svg` | Overview presentation |
| `settings.svg` | Groups of preferences |
| `library.svg` | Catalog of records and resources |
| `workspace.svg` | Work with a selected object |
| `dialogs.svg` | Contextual dialog actions |
| `activity.svg` | Recent activity feed |
| `tasks.svg` | Task list |
| `add.svg` | Create a new item |
| `check.svg` | Completion or positive state |
| `search.svg` | Search |
| `filter.svg` | Filter a result set |
| `info.svg` | Additional information |
| `warning.svg` | Warning |
| `clock.svg` | Time or duration |
| `calendar.svg` | Date or calendar context |
| `chevron-right.svg` | Move or expand to the right |

File names are asset identifiers, but do not guarantee an unchanged future public API.

## 5. Use and accessibility

When text is already present, the icon image is decorative and receives an empty `alt`; an icon-only action must receive its accessible name on the interactive element. Do not rely on shape or color alone to communicate a state.

Example of a local reference:

```html
<img src="../../assets/graphics/icons/overview.svg" width="19" height="19" alt="">
```

An icon inherits color from its surrounding element. Usage size may differ from 24 px while preserving proportions and distinguishability. Minimum size and contrast must be assessed in the actual component context, not only on the preview page.

## 6. Provenance and validation

All 16 files are original Moonwell materials and carry embedded SPDX notices `2026 Deatrid` and `GPL-3.0-only`. Each file has an individual schema version 3 record in `ASSET_PROVENANCE.toml`. No third-party icons, fonts, or graphic dependencies are used.

Automated tests check the set, XML structure, dimensions, viewBox, color model, SPDX headers, absence of external references, and registry consistency. These checks do not replace manual visual review at different scales and on different backgrounds.

## 7. Deferred categories

This edition does not add textures, illustrations, standalone animation files, or sound effects. Their inclusion requires a concrete use case, a separate specification, quality criteria, and provenance records. Empty directories are not created.
