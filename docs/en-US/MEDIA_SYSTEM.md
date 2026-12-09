<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Media System

**Status:** Normative media-system foundation; specific artistic decisions remain subject to further design  
**Authoritative edition:** Russian  
**Russian edition:** [Медиа-система Moonwell](../MEDIA_SYSTEM.md)

## 1. Purpose and scope

This document defines Moonwell media categories and the rules for organizing, admitting, documenting, and evaluating media materials. It covers graphics, textures, illustrations, animation, and user-interface sound effects.

The first edition includes 16 original SVG icons and an original composition for the Overview welcome area. It is provided as one complete master image and three standalone SVG layers corresponding to the specific still life: surface, folio, and ceramic vessel with a botanical cutting. The local gallery presents the complete composition, while the Overview prototype uses the coordinated layers. Their structure is not a universal template and does not introduce a component library, public API, graphics pipeline, or technology dependencies.

The final palette, typography, component geometry, texture styles, illustrations for other scenarios, animation parameters, and sound characteristics are not established here. The first iconography and Overview illustration contracts are defined in a separate [Media Style Guide](MEDIA_STYLE.md); other categories will be specified when concrete use cases exist.

## 2. Artistic references and independent creation

The artistic and functional research references are:

- *The Legend of Zelda: Ocarina of Time* (1998, Nintendo 64) — functional clarity, contextual actions, grouping of items and information, readable states, and natural spatial organization.
- *The Legend of Zelda: Majora's Mask* (2000, Nintendo 64) — distinctive identities for information areas, symbolic iconography, information-rich presentations, and recognizable categories.

Moonwell studies general principles of information organization, feedback, visual hierarchy, and artistic expression. These works are not templates to reproduce.

Without a verified legal basis, Moonwell must not transfer or reproduce recognizable game assets, specific screen compositions, original icons, logos, fonts, textures, images, audio recordings, musical themes, or distinctive sound sequences. Original Moonwell materials must be independently designed and created.

## 3. Media categories

The media system uses these categories:

| Registry category | Contents | Intended location |
| --- | --- | --- |
| `icon` | Functional and supplementary icons | `assets/graphics/icons/` |
| `texture` | Backgrounds, surfaces, and subtle textures | `assets/graphics/textures/` |
| `illustration` | Illustrations, thematic images, and visual explanations | `assets/graphics/illustrations/` |
| `motion` | Standalone animation assets, only when separate files are justified | `assets/motion/` |
| `ui-sound` | Short user-interface sound effects | `assets/audio/ui/` |

`repository-page/assets/` is a narrow exception for only the nine explicitly approved root-README banner files: the assembled SVG and its eight source SVG layers. It is not a general alternative illustration directory; new paths require an explicit validator-allowlist change and a decision-log entry.

This is a target layout, not a requirement to create directories in advance. A directory is added together with the first admitted file in its category.

Background music and musical compositions are not part of the baseline media set. Any future inclusion requires separate justification and a separate decision.

## 4. Media requirements

### 4.1. Graphics and iconography

Graphic materials may include vector and raster icons, state indicators, navigation symbols, textures, and illustrations.

Requirements:

- an element's shape and content must remain distinguishable at its intended display size;
- icons must communicate a recognizable function and use a consistent visual grammar;
- color must not be the sole means of communicating a state or meaning;
- textures and decorative surfaces must not reduce readability, contrast, or visual hierarchy;
- illustrations must explain, identify, or support content rather than replace necessary labels;
- adaptation to screen size and content density must preserve meaning and distinguishability.

Late-1990s aesthetics may inform expressive shapes, materials, composition, and icon character. Reproducing Nintendo 64 limitations such as low resolution or a restricted palette is not a requirement.

### 4.2. Textures and surfaces

Textures may distinguish functional areas and establish a material character for the interface. Possible research directions include matte, stone, metal, paper, fabric, and wood surfaces, as well as soft color transitions and geometric textures.

A texture is justified only when it does not interfere with reading, recognition, or interaction. Decorative texture must not become persistent visual noise.

### 4.3. Illustrations

Illustrations may be used in empty states, welcome and information areas, catalog sections, visual explanations, and demonstrations.

Each illustration must have a defined purpose, placement, and expected contribution to understanding. Illustrations must not be added merely to fill empty space. The master image, `overview-welcome.svg`, represents a complete still life for the Overview welcome area; it is decorative, conveys no essential data, and does not replace text. The current Overview prototype places the composition through three registered local layers: `overview-welcome-surface.svg`, `overview-welcome-folio.svg`, and `overview-welcome-vessel.svg`.

Composition must follow the image's intent and genre. Spatial organization, viewpoint, primary focal point, visual balance, viewing direction, and the use of negative space must be deliberate. Foreground, middle, and background layers are used where they help establish an environment; still-life, object, and botanical illustrations use the supports, grouping, and structures appropriate to their subjects. Objects must relate to one another and to the scene rather than appearing as independent symbols. Details are included only when they serve an object, spatial, or compositional purpose. The subject is not prescribed by a fixed landscape or symbol set: it is chosen according to the interface area's purpose, the intended message, and the appropriate genre. Overview may use a landscape, still life, architectural scene, or another composition when it supports a calm workspace context without distracting from information.

Standalone SVG layers are created only when they provide a real benefit for responsive placement or independent use. Their names, number, and boundaries are composition-specific; a still life may use surface, objects, and botanical elements, while a landscape may use atmosphere, terrain, and foreground. The complete master composition remains the original unified work. All layers preserve one shared coordinate system and exact correspondence with their groups in the master file.

Object dimensions and proportions must be assessed in relation to one another and to the intended scene scale; perspective must remain coherent within each object and across adjoining surfaces. Background masses must not look accidentally cut off by the canvas: their contours should end inside the `viewBox`, with soft transitions, gradual tapering, or natural terminals and a small breathing margin before the image boundaries. Roads and other elongated forms must have readable boundaries along their full length, with a discernible beginning and endpoint; their width and direction must follow perspective, and the endpoint must lead to an understandable destination or resolve naturally into the environment. Such forms must not run arbitrarily beyond the canvas unless cropping is a deliberate compositional choice.

When one composition must adapt to different interface areas and sizes, it may be divided into semantically complete layers. Layers retain a shared `viewBox`, coordinate placement, and proportions; each file has an independent purpose, a transparent background where needed, and its own provenance record. Decomposition follows semantic and spatial object boundaries rather than arbitrary cropping. The complete composition remains available for holistic review. Layers may be independently scaled, hidden, or moved only within the scenario for which they were prepared. This is a technique for a specific composition, not a requirement to create universal fragment sets or a component library.

When an illustration depicts real-world referents—such as celestial bodies, plants, architectural objects, tools, or natural materials—their silhouettes, structures, proportions, perspective, and connections must remain plausible. Simplify the graphic treatment, not the object's defining construction. Remove uncertain details or objects that cannot be represented accurately enough; prefer fewer convincing elements and a clear composition. Stylistic simplification must not turn objects into toy-like symbols or replace their characteristic geometry with repeated decorative forms.

### 4.4. Animation and motion

Animation primarily supports state changes, navigation, and feedback: revealing or closing areas, expanding content, selection, confirmation, and indicator updates.

Requirements:

- motion must have a clear functional reason;
- transitions must be predictable and must not delay task completion;
- essential information must not be communicated through motion alone;
- irritating flashing and excessively repetitive effects are not permitted;
- the user's reduced-motion preference must be respected;
- a static presentation must retain meaning and accessibility when animation is disabled.

Standalone animation files are admitted only when there is a demonstrated need. Simple interface transitions do not require a pre-existing media asset library.

## 5. Optional sound design

### 5.1. Purpose

Sound effects may provide supplementary feedback for selection, navigation, activation, confirmation, cancellation, notification, warning, error, completion, or transition events.

Sound is optional. All actions, states, and results must remain understandable with sound fully disabled. A sound event does not replace text, an icon, a visual state, or an accessible announcement.

Continuous musical accompaniment is not part of the baseline design.

### 5.2. Proposed sound vocabulary

| Event | Sound direction |
| --- | --- |
| Selection | Quiet, short tonal accent |
| Navigation | Soft, short pulse |
| Activation | More pronounced but muted signal |
| Confirmation | Short two-tone rising sequence |
| Cancel or return | Short descending signal |
| Notification | Small, distinguishable tonal accent |
| Warning | Short sequence with a distinguishable rhythm or interval |
| Error | Muted signal with a different tonal character |
| Completion | Short sequence of two or three tones |
| Transition | Subtle pulse with a short decay |

These are functional descriptions, not finished sounds. Specific frequencies, timbres, durations, intervals, loudness, and envelopes are not yet approved.

### 5.3. Synthesis and originality

The preferred creation method is independent synthesis of short signals from simple waveforms and controlled envelopes. Research may use sine, triangle, and pulse waves, combinations of several tones, short noise impulses, filtering, and time-varying frequency or amplitude.

The sound character may reflect the concise and functional expressiveness of Nintendo 64-era interfaces, but must not copy recognizable sounds, melodies, interval sequences, or recordings from specific games.

For synthesized sounds, preserve the original generation parameters, creation method, and editable source where reasonable. This makes the signal reproducible and helps maintain a consistent sound system.

### 5.4. Restraint and controls

Do not play a sound for every pointer hover or insignificant change. Sounds should be short, quiet, distinguishable, and not fatiguing during repeated use.

An interface specification that uses sound must define:

- a way to disable all sound effects;
- independent sound-effect volume control;
- the ability to disable individual categories, where provided;
- no critical information communicated only through sound;
- behavior during repeated and frequent events.

The presence and placement of controls, as well as the initial sound state, are defined by the specification of the relevant interface. Sound must respect user choice and applicable environment restrictions.

## 6. Formats and technology neutrality

This document does not establish universal formats for every media category, sample rates, codecs, containers, synthesis algorithms, playback libraries, processing tools, or a build system. The first icon system and the Overview illustration use standalone editable SVG files. This does not prescribe formats for future textures, illustrations for other scenarios, animation, or sound.

Format selection must consider quality, size, support in target environments, editability, source availability, licensing terms, and maintenance complexity.

Binary files and formats without suitable comment syntax require an accompanying `.license` file under the [SPDX Policy](SPDX_POLICY.md). No dependency is introduced solely to populate a media directory.

## 7. Registry and media admission

Every distributed media file must be stored in its corresponding `assets/` directory and recorded in `ASSET_PROVENANCE.toml` before it is included in the project. The validator rejects common media file extensions outside `assets/`; when a new or uncommon format is selected, its extension must be added to the validator's recognized media-format set in the same change. This does not prescribe specific codecs or formats. Registry version 3 provides:

- `id` — permanent unique identifier;
- `path` — exact file path;
- `kind` — `original` or `third-party`;
- `media_type` — `vector-image`, `raster-image`, `audio`, or `animation`;
- `category` — one of the categories in section 3;
- `creator` — author or creator;
- `rights_holder` — rights holder;
- `copyright` — non-empty list of exact SPDX-FileCopyrightText notices;
- `created_or_obtained` — creation or acquisition date in ISO 8601 `YYYY-MM-DD` format;
- `purpose` — purpose;
- `origin` — `created-internally` for original material or the exact HTTPS source for third-party material;
- `status` — `approved` for material admitted to the public tree;
- `attribution` and `notes` — optional explanations.

The category determines the permitted directory and media type. The validator checks that these fields agree and that `copyright` matches the actual SPDX notices in the file or sidecar. For third-party materials, this list is also compared with `SPDX_POLICY.toml`. The asset register does not duplicate the license: it remains in the SPDX notice and, for third-party files, in the SPDX policy. An `approved` status does not replace human confirmation of authorship and rights.

Third-party material is admitted only after review of its source, rights holder, license, permitted use, attribution, and compatibility with the project. Third-party material retains its own license terms and does not automatically become GPL-3.0-only.

## 8. Media quality assurance

Before admission, each material receives category-appropriate review:

- purpose and placement are defined;
- dimensions, scaling, and quality suit the intended use;
- graphics remain readable and distinguishable;
- textures do not reduce contrast or readability;
- illustrations do not mislead or replace required text;
- animation does not interfere with interaction and respects reduced motion;
- sound is distinguishable, not excessively loud, and not fatiguing when repeated;
- the interface remains understandable without sound and without animation;
- source, authorship, rights holder, date, and license are documented;
- editable source files and creation parameters are preserved where reasonable.

Automated registry and SPDX checks do not establish visual quality, originality, legal clearance, or usability. These aspects require human review.

## 9. Media-system requirements

- **MW-REQ-001:** every distributed media file has an individual provenance record and correct license notices.
- **MW-REQ-002:** the category, media type, and file path agree with the approved structure.
- **MW-REQ-003:** each admitted item documents its creator, rights holder, purpose, origin, and creation or acquisition date.
- **MW-REQ-004:** unknown provenance or unverified rights block admission to the public tree.
- **MW-REQ-005:** sound is supplementary feedback; the interface remains understandable when sound is disabled.
- **MW-REQ-006:** sound effects are independently created or used under a verified legal basis; recognizable sounds and music from third-party works are not copied.
- **MW-REQ-007:** synthesis parameters and editable sources of original sounds are preserved where reasonable.
- **MW-REQ-008:** animation is not the sole carrier of information and respects the reduced-motion preference.

Identifiers are permanent and must not be reused. Changes to requirements are handled through the project decision log.

## 10. Current state and future work

The current tree contains 16 original SVG icons, the vector composition for the Overview welcome area, and a separate SVG illustration used only as the repository README banner. Every asset is registered in `ASSET_PROVENANCE.toml`; the local gallery under `examples/media/` presents the icon set and both illustrations. Textures, animation, and sound effects have not been added, and their empty directories are not created.

The following decisions remain open:

- the overall final visual system, palette, and typography;
- iconography beyond the first edition;
- the approach to textures and future in-app illustrations;
- whether standalone animation files are needed;
- the exact sound palette and set of interface signals;
- media formats and creation tools;
- playback architecture and sound controls.

**Core principle:** every media item must have a purpose, documented provenance, and measurable value for perception or interaction. Artistic expression supports functionality; it does not replace it.
