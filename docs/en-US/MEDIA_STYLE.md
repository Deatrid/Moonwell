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

The first iconography edition contains 16 standalone SVG files under `assets/graphics/icons/`. They support navigation across Moonwell's five concept areas and represent common interface actions and states. An original composition is also included for the Overview welcome area: the complete master image `overview-welcome.svg` and three coordinated layers, `overview-welcome-environment.svg`, `overview-welcome-tree.svg`, and `overview-welcome-well.svg`.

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
| Use | To the right of text on wide screens; below it on narrow screens; without arbitrary cropping or text overlap |
| Accessibility | Decorative images beside complete text; `alt=""` and `aria-hidden="true"` |
| Layers | Environment, tree, and well are separate SVG files with the same canvas and `viewBox` |
| Placement | Layers are stacked in one coordinate system; on narrow screens they occupy a dedicated lower area of the panel |

The composition depicts a small landscape with a crescent moon, a deciduous tree, and a stone shaft well with a wooden draw frame. It is arranged in spatial layers: distant terrain establishes an open setting, a middle slope connects the horizon to the shared environment, and the foreground plane gives the tree and well clear ground contact. Terrain contours end inside the canvas and taper smoothly, leaving breathing room around the perimeter instead of meeting the image edges abruptly. The tree and well are scaled in relation to one another: the tree is slightly taller, while the stone shaft is wider than the trunk and visibly narrows toward its base. The opening ellipse, outer coping, and shaft walls share one consistent perspective. The earthen path has visible side boundaries, begins within the foreground, narrows toward the well, and ends at a distinct approach point before the well's base. The crescent occupies open sky and balances the lower visual masses.

The tree has a tapering trunk, visible primary branches, and a crown built from connected foliage masses with restrained internal accents. The well retains the construction of a stone shaft: individual blocks form courses with staggered joints, a stone coping separates the opening from the outer masonry, and timber uprights and a crossbeam support the pulley and rope. A small bucket on the rope helps communicate the mechanism's purpose. The crescent is formed by two coordinated arcs defining the outer circle and inner boundary of the illuminated phase.

The style simplifies hues, texture, and minor linework while preserving object construction, plausible proportions, ground contact, and relationships between spatial layers. Empty space is not filled with arbitrary decoration: each element supports the setting, scale, compositional balance, or object recognition. Random starbursts, ambiguous stones, twig-like marks, and other details that imitate real objects without a clear form are not used. The illustration remains decorative; it conveys no essential data, does not replace text, does not establish the interface's final palette, and does not copy recognizable symbols or compositions from third-party works.

The SVG contains no text, scripts, animation, filters, masks, embedded raster images, external links, or network dependencies. Its size and placement are evaluated inside the actual Overview welcome area; XML and registry checks do not replace manual visual inspection at different viewport widths. Manual review checks fit with the intent and genre, compositional integrity, relationships between spatial layers, visual balance, viewing direction, and purposeful negative space. It also verifies object recognition, coherent construction, ground contact, natural connections, perspective, and the absence of details that misrepresent a real-world referent.

## 8. Deferred categories

Textures, additional illustrations, standalone animation files, and sound effects are not added yet. Their inclusion requires a concrete use case, a separate specification, quality criteria, and provenance records. Empty directories are not created.
