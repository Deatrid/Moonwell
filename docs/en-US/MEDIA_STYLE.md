<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Media Style Guide

**Status:** Normative specification for the first original iconography edition and the first Overview illustration  
**Authoritative edition:** Russian  
**Russian edition:** [Визуальная спецификация медиа Moonwell](../MEDIA_STYLE.md)

## 1. Purpose and scope

This document defines the visual contract for Moonwell's first original icon set and first Overview vector illustration. It refines the [Media System](MEDIA_SYSTEM.md) requirements but does not declare a component library, stable API, final palette, or completed visual system.

The first iconography edition contains 16 standalone SVG files under `assets/graphics/icons/`. They support navigation across Moonwell's five concept areas and represent common interface actions and states. The first original illustration, `assets/graphics/illustrations/overview-welcome.svg`, is also included for the Overview welcome area.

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

All 16 icons and the Overview illustration are original Moonwell materials and carry embedded SPDX notices `2026 Deatrid` and `GPL-3.0-only`. Each file has an individual schema version 3 record in `ASSET_PROVENANCE.toml`. No third-party icons, fonts, or graphic dependencies are used.

Automated icon tests check set membership, XML structure, dimensions, viewBox, color model, SPDX headers, absence of external references, and registry consistency. The illustration tests check XML, dimensions, viewBox, SPDX notices, absence of external or active content, and provenance consistency. These checks do not replace manual visual review at different scales, on different backgrounds, and across welcome-area widths.

## 7. First Overview illustration

| Property | Contract |
| --- | --- |
| File | `overview-welcome.svg` |
| Category | `illustration` |
| Format and canvas | SVG, 400 × 240; `viewBox="0 0 400 240"` |
| Background | Transparent; the scene contains its own flat color areas |
| Purpose | A visual anchor for the Overview welcome area and support for Moonwell's calm natural identity |
| Use | To the right of welcome text; responsive sizing without clipping or text overlap |
| Accessibility | Decorative image beside complete text; `alt=""` and `aria-hidden="true"` |

The composition depicts a crescent moon, a deciduous tree, and a stone shaft well with a wooden draw frame, crossbeam, pulley, and rope. The well is built from individual masonry blocks with staggered vertical joints and a stone coping; its shaft is shown as a recessed dark space. The crescent is formed by two coordinated arcs defining the outer circle and inner boundary of the illuminated phase. The tree has a tapering trunk, primary branches, and one connected deciduous crown.

The style simplifies hues, linework, and small textures while preserving object construction, plausible proportions, and spatial relationships. Random starbursts, ambiguous stones, twig-like marks, and other details that imitate real objects without a clear form are not used. The illustration does not convey essential data, replace text, establish the interface's final palette, or copy recognizable symbols or compositions from third-party works.

The SVG contains no text, scripts, animation, filters, masks, embedded raster images, external links, or network dependencies. Its size and placement are evaluated inside the actual Overview welcome area; XML and registry checks do not replace manual visual inspection at different viewport widths. Manual review must also verify object recognition, coherent construction, natural connections, perspective, and the absence of details that misrepresent a real-world referent.

## 8. Deferred categories

Textures, additional illustrations, standalone animation files, and sound effects are not added yet. Their inclusion requires a concrete use case, a separate specification, quality criteria, and provenance records. Empty directories are not created.
