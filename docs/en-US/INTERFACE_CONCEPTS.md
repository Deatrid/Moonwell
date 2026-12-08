<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Interface Concepts

**Status:** Initial map of applied concepts  
**Primary edition:** Russian  
**Russian edition:** [Концепции интерфейсов Moonwell](../INTERFACE_CONCEPTS.md)

## Purpose

Moonwell is a catalog of original concepts for functional, concise, and understandable interfaces. It is not a UI framework, a collection of decorative skins, or an attempt to reproduce a particular product's interface. Each concept demonstrates a complete user task, clear information hierarchy, and predictable states.

## Shared visual and functional direction

- The visual reference is the atmosphere of Nintendo 64-era interfaces: approximately 70% Ocarina of Time and 30% Majora's Mask.
- Use restrained natural hues, calm surfaces, simple geometry, original symbols, and careful separators.
- References define atmosphere only. Do not copy recognizable compositions, proportions, color combinations, shapes, icons, text, game assets, or screen sequences.
- Function and readability take priority over decoration. The 70/30 reference is not a literal formula for mixing colors or elements.
- Avoid noisy textures, visual clutter, heavy animation, decorative elements without a purpose, and required background music.
- Sound is optional; every state must remain understandable without sound or animation.
- The first original iconography edition includes symbols for the five concept areas, Activity and Tasks, and common interface actions; its contract is defined in the [Media Style Guide](MEDIA_STYLE.md).

## Technology

Initial demonstrations use plain HTML, CSS, and JavaScript without UI frameworks or third-party libraries. Each demonstration must open independently, work without network access, and require no build system. This is a decision for the concepts, not a mandatory restriction on a future library; any technology change requires separate justification.

## Five concept areas

### 1. Overview

**Task:** Understand the state of a workspace quickly and identify the next step.

Contents: compact navigation; welcome and context; active, completed, and total task counts derived from the same current list; current task list; recent activity. All metrics must reflect the interface's current state rather than unrelated sample numbers. Actions: add a task, mark it complete, and return it to the active state. Russian and English text can be switched without reloading; the date, counters, activity feed, and announcements follow the selected language. The welcome area includes an original decorative SVG composition that supports the workspace mood without replacing text or conveying essential data. Its subject is chosen for the artistic purpose of the particular illustration rather than from a mandatory object set. The current composition uses three coordinated semantic layers — surface, folio, and ceramic vessel with a botanical cutting — on one shared coordinate system; they form one still life on wide screens and move into a dedicated lower area of the welcome panel on narrow screens.

Do not add charts or metrics merely to fill space. Every metric should support a decision.

**Status:** The first prototype is implemented in `examples/overview/`; it is a demonstration, not a stable component.

### 2. Settings

**Task:** Find and safely change preferences while understanding their scope and consequences.

Use semantic grouping, search when the number of settings justifies it, explicit labels, consequence descriptions, sensible defaults, and saving/error states. Destructive and reset actions require separate confirmation.

**Status:** Not implemented.

### 3. Library

**Task:** Find, browse, sort, and organize a collection of records or resources.

Provide search, filters, sorting, clear item presentation, empty and no-results states. Metadata management must not overwhelm the primary browsing experience.

**Status:** Not implemented.

### 4. Workspace

**Task:** Work with focus on one selected object or task.

Provide clear content structure, contextual actions, preserved orientation, quiet status feedback, and handling for unsaved changes. Do not turn the screen into an overloaded control panel.

**Status:** Not implemented.

### 5. Dialogs

**Task:** Perform short confirmation, clarification, or input actions without losing context.

Provide accessible focus management, a clear title and description, keyboard dismissal, explicit primary and secondary actions, and proper error handling. Do not use a dialog for information that can be shown directly on the page.

**Status:** Not implemented.

## Shared acceptance criteria

Each concept must define its user task, minimal hierarchy, scenario-relevant states, responsive behavior, keyboard accessibility, Russian and English localization, absence of unnecessary dependencies, and original materials. Checks must distinguish PASS, FAIL, BLOCKED, and NOT RUN. Never claim a check that was not actually performed.

## Sequence

Develop concepts one at a time: task and state specification → original implementation → manual checks → corrections → audit → integration. Only after repeated patterns have been validated should they be considered for extraction into shared components.
