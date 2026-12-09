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

The first iconography edition contains 16 standalone SVG files under `assets/graphics/icons/`. They support navigation across Moonwell's five concept areas and represent common interface actions and states. An original composition is also included for the Overview welcome area: the complete master image `overview-welcome.svg` and three coordinated layers — `overview-welcome-surface.svg`, `overview-welcome-folio.svg`, and `overview-welcome-vessel.svg`.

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

## 7. General principles for constructing illustrations

This section supplements the [Media System](MEDIA_SYSTEM.md) and describes a general approach to creating original Moonwell illustrations. It does not establish one mandatory artistic style, genre, subject, object set, palette, perspective method, or layer structure. Decisions are made for the specific interface task and should preserve the project's shared direction: functional clarity, restraint, understandable hierarchy, and expression without unnecessary decoration.

### 7.1. Purpose before appearance

Before drawing, define the illustration's role, placement, expected size, relationship to nearby text and other elements, and the background on which it will appear. Choose the subject and genre according to the scenario: it may be a landscape, still life, architectural scene, object study, abstract composition, or another suitable form. No subject or visual symbol is mandatory across Moonwell.

An illustration supports context, helps orientation, or complements the perception of content. It must not replace required text, obscure an interface state, or fill empty space without a clear purpose.

### 7.2. Composition before detail

First establish the viewpoint, large shapes, primary focal point, balance of visual masses, viewing direction, and negative space. Depending on the genre, these may be spatial layers and terrain, a supporting surface and the arrangement of objects, architectural axes, or the rhythm of abstract forms. Symmetry is not required: asymmetrical balance is appropriate when the composition remains clear and stable.

Begin with large silhouettes and color masses. The image should retain an understandable structure without small details; add detail only after checking the overall composition, and do not let it disrupt the hierarchy of meaning.

### 7.3. Convincing forms and spatial logic

Dimensions, proportions, perspective, and the relationships between elements should form a consistent system. Review characteristic object contours, relative scale, support and contact points, occlusion, joined parts, and the direction of surfaces. Elements in one scene should appear to occupy a shared space unless the intent calls for a deliberately flat or symbolic composition.

Photorealism is not the goal. Geometric simplification and stylization are acceptable, but they should preserve the defining features and internal logic of the depicted form. For symbolic or abstract objects, consistency within the chosen visual system matters more than physical accuracy. Simplification should not reduce objects to ambiguous signs, toy-like silhouettes, or repeated decorative templates without an artistic reason.

### 7.4. Color, light, materials, and line

Choose colors according to the subject, materials, and placement context. Restrained natural hues support Moonwell's shared direction, but they do not form a mandatory palette for every illustration. Tonal separation, color, and contrast should support visual hierarchy and distinguish meaningful forms.

When a scene implies a particular light source, keep the direction of light and the character of shadows consistent. Materials may be conveyed through silhouettes, planes, limited tonal transitions, and selective accents. A texture, highlight, outline, or decorative line is not necessary by itself: use it when it helps explain form, material, depth, or composition. Avoid outlining every edge in the same way or overloading the image with textures, contour effects, and small ornaments. The specific line style and degree of stylization remain dependent on the intent.

### 7.5. Image frame and elongated forms

The canvas should retain enough internal space for the image's scale and intended placement. When background masses are not intended to be full-bleed, their contours should generally end inside the canvas—with a small margin, natural taper, or soft terminal—instead of stopping abruptly at the edge. A full-bleed background is acceptable when it is a deliberate compositional choice.

Roads, paths, rivers, branches, lines, and other elongated forms should have understandable direction and boundaries. Their beginnings and endings should follow the scene's logic: lead to an object or area, resolve naturally into the environment, or clearly continue beyond the frame when the crop is intentional. Width and boundary relationships should follow perspective; accidental disappearance, abrupt cutoff, or extension beyond the canvas should not substitute for a considered ending.

### 7.6. Complete composition and semantic layers

Design and review the complete composition first. Consider layer separation only after its subject, geometry, occlusion order, and visual balance have been established. The number, names, and boundaries of layers depend on the specific image and a real interface need; there is no universal set such as “background — object — foreground” for every case.

When separation is justified, layers should retain the master composition's shared coordinate system, dimensions, proportions, positions, and paint order. Their boundaries should follow semantic and spatial relationships rather than arbitrary cropping. Test separate use in its intended scenario; when a fragment has no independent role, keep it within the complete composition.

### 7.7. Reviewing the result

Review an illustration at its intended display size, within its actual container, and against the backgrounds for which it is designed. Assess the large silhouettes without internal detail, legibility when reduced, balance against nearby text, clarity of object forms, absence of accidental tangencies and overlaps, and preservation of the composition during adaptation.

Automated checks can confirm file structure, coordinates, SVG restrictions, local references, and asset provenance, but they cannot assess artistic credibility. Visual acceptance remains a separate manual check under [Quality Assurance](QUALITY_ASSURANCE.md).

## 8. First Overview illustration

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


## 9. Repository page banner

The README banner is a standalone documentation illustration, not part of the interface prototype. Its 1200 × 400 canvas is designed as one coherent night landscape: the Moonwell wordmark occupies the open space on the left, while the water, grove, and stone arch form the scene to the right. The crescent sits in the upper-right sky, with a faint broken reflection below it on the water. Their alignment should feel physically convincing, but the moon does not need to share the arch's geometric center. The reflection must not become a bright column, waterfall, or continuous stripe.

The stone arch is the main architectural anchor. Its continuous ring, wedge-shaped voussoirs, readable intrados, piers, and foundations should read as one structure with believable thickness and support against the banks. The arch should relate to the water opening and the surrounding space rather than read as a standalone pictogram.

The grove includes a broadleaf tree with a branching crown, a slender spruce, a low spreading tree, and a narrower columnar silhouette. Their differences come from height, proportion, crown shape, and branching. All trees retain one coherent vector language and comparable simplification/detail density; avoid identical spherical or cloud-like crowns, overly geometric contours, single over-detailed hero trees, and accidental tangencies. Trees meet the ground naturally and remain in scale with the arch.

Use clear spatial planes and consistent soft moonlight. Restrained natural and stone hues, light atmospheric haze, sparse stars, and quiet horizontal ripples establish depth without noisy textures or clutter. Shoreline and terrain contours resolve naturally; accidental tangencies and abrupt frame-edge cutoffs are not acceptable. Moonwell remains the only text and retains sufficient negative space.

The source consists of eight coordinated SVG modules sharing one canvas and coordinate system:

| Module | Purpose |
| --- | --- |
| `01-atmosphere.svg` | Night sky, soft haze, and shared gradients. |
| `02-celestial.svg` | Crescent moon and sparse celestial accents. |
| `03-wordmark.svg` | The single Moonwell wordmark. |
| `04-distant-landscape.svg` | Distant ridges and terrain layers. |
| `05-woodland.svg` | A varied group of simplified trees. |
| `06-water-reflection.svg` | Water surface, moon reflection, and horizontal ripples. |
| `07-stone-arch.svg` | Stone arch, opening, voussoirs, and piers. |
| `08-foreground.svg` | Shoreline, contact stones, and sparse foreground vegetation. |

The paint order is defined in `repository-page/banner/manifest.toml`; shared definitions are declared only in the first module. Layers are intended for joint assembly, not independent display. The builder `repository-page/tools/build_banner.py` creates `repository-page/assets/moonwell-repository-banner.svg`, referenced by the root README files. Each of the eight source modules and the assembled SVG has its own SPDX header and provenance entry in `ASSET_PROVENANCE.toml`: creator = "Deatrid (AI-assisted)", rights_holder = "Deatrid", copyright = ["2026 Deatrid"], origin = "created-internally", and status = "approved". They are distributed under the project's GPL-3.0-only license. No third-party images, game assets, external fonts, or network dependencies are used.

Automated checks confirm SVG structure, unique identifiers, local references, layer order, provenance, and reproducible export. They do not assess artistic quality; visual acceptance of the complete composition remains a separate manual review.
## 10. Deferred categories

Textures, new illustrations for in-app scenarios, standalone animation files, and sound effects are not added yet. Any further media requires a concrete use case, a separate specification, quality criteria, and provenance records. Empty directories are not created.
