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
| Background | Transparent; the still life is contained within the canvas with inset margins |
| Purpose | A quiet visual accent for the Overview welcome area, connected to the idea of a personal workspace |
| Use | To the right of text on wide screens; below it on narrow screens; without clipping or overlap |
| Accessibility | Decorative images beside complete text; `alt=""` and `aria-hidden="true"` |
| Layers | Surface, folio, ceramic vessel with a botanical cutting |
| Placement | Layers are stacked in one coordinate system; on narrow screens they occupy a dedicated lower area of the panel |

The composition is a restrained still life on a tabletop shown in perspective. Its main object is an open folio with distinct pages of unequal width, a visible binding, and a fine spine line. A pencil rests diagonally across one page; a small botanical study relates it to the ceramic vessel and cutting on the right. The objects form one group: their contact shadows, placement on the tabletop, and mutual overlaps share one viewpoint. The surface reads as a perspective plane with a visible front edge rather than an oval display plinth.

The folio is constructed from a cover, a page block, and two leaves of unequal width. Their contours meet at one binding; the cover and page thickness are distinguished through tonal planes rather than heavy outlines. The pencil has a body, graphite tip, ferrule, and eraser, while retaining a clear silhouette at reduced size. The ceramic vessel has a neck, body, and foot; its botanical cutting consists of a fine stem and leaves with varied directions and proportions. It does not duplicate an icon shape or become a competing focal object.

The visual language follows a mature editorial vector approach: restrained paper, timber, ceramic, and foliage hues; gentle tonal separation; natural asymmetry; fine contours; and clear object geometry. Simplification must not turn the still life into a collection of pictograms or toy-like forms. Light pages are separated from the tabletop through shape and subtle shadow; ceramic and pencil are distinguished by material without excessive contrast. The canvas retains breathing room, and decorative details appear only when they serve an object or compositional purpose.

The still life is one suitable subject for the welcome area, not a mandatory Moonwell theme. Other illustrations may use landscapes, architectural scenes, object compositions, or other genres; their subjects are chosen according to the interface task. The three current layers — surface, folio, and vessel — are specific to this image and do not establish a universal media structure.

The SVG contains no text, scripts, animation, filters, masks, embedded raster images, external links, or network dependencies. Each layer uses the same 400 × 240 canvas and exactly matches its corresponding master-file group. Local renders are assessed at the actual welcome-panel size; automated structure and registry checks do not replace visual review at wide and narrow sizes.


## 8. Deferred categories

Textures, additional illustrations, standalone animation files, and sound effects are not added yet. Their inclusion requires a concrete use case, a separate specification, quality criteria, and provenance records. Empty directories are not created.
