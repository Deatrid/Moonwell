<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Design principles

Moonwell uses a restrained visual language: a calm foundation, natural colour relationships, clear hierarchy, and a small number of expressive accents. Its character comes from proportion, spacing, typography, simple forms, and consistent behaviour—not from reproducing a particular artistic source.

The goal is to make practical interfaces feel considered and memorable without sacrificing usability, accessibility, or clarity.

## 1. Function comes first

- Start each screen with one primary user task.
- Give the page a clear title and a short explanation only when it helps.
- Keep the primary action easy to find.
- Use secondary actions with less visual weight.
- Do not add decorative UI that competes with task completion.

## 2. Be concise

- Prefer short labels and direct language.
- Avoid repeating the same information in headings, badges, helper text, and buttons.
- Ask for the minimum information needed at the current step.
- Keep optional fields clearly optional.
- Prefer progressive disclosure to showing every setting at once.

## 3. Keep surfaces flat and quiet

Use solid fills, borders, spacing, and typography to separate content. A restrained shadow may indicate elevation when necessary, but it must not become a visual style in itself.

**Do not use:**

- Generated, procedural, or noise-based textures.
- Fake stone, wood, parchment, leather, or fabric surfaces.
- Busy backgrounds, ornamental wallpaper, or repeated decorative patterns.
- Heavy gradients, glow, bevels, or faux-3D controls.
- Animation whose only purpose is spectacle.
- Excessive frames, borders, icons, or ornamental separators.

A flat colour is preferable to a simulated material. An ordinary border is preferable to an illustrated frame.

## 4. Build an independent visual system

Use broad, non-exclusive qualities only as starting principles, never as ready-made layouts:

- A natural, quiet palette with restrained warm and cool accents.
- Clear visual hierarchy and simple, original forms.
- Calm composition with occasional expressive focal points.
- Enough space around primary tasks and controls.
- Contrast between a neutral foundation and accents that communicate state or priority.

Do not transfer exact palettes, coordinates, proportions, screen sequences, silhouettes, icons, or compositions recognisable as part of a specific third-party product. Do not use screenshots or extracted images as interface source material.

Every visual choice must be explainable through a Moonwell need: readability, action priority, feedback, accessibility, or consistency.

## 5. Build a small visual vocabulary

- Use one primary accent and a small set of semantic accents.
- Reserve decorative or display typography for short headings.
- Keep body text and controls highly readable.
- Prefer original line icons with simple geometry.
- Use spacing and alignment before adding another divider or card.
- Use a consistent radius scale and border treatment.

## 6. Make interaction predictable

- Buttons look and behave like buttons; links navigate.
- Toggles show an on/off state and are labelled.
- Search and filters update visible results.
- Destructive actions explain their consequence and provide a safe exit.
- Notifications are short and do not interrupt the task.
- Do not hide essential information behind hover-only behaviour.

## 7. Keep responsive behaviour intentional

- Content should reflow rather than shrink into unreadable columns.
- Navigation should remain discoverable on narrow screens.
- Forms should use comfortable control widths.
- Do not rely on hover for touch interactions.

## 8. Keep the implementation light

- Prefer platform capabilities before adding dependencies.
- Avoid remote fonts, images, and icon libraries unless they provide clear value.
- Avoid expensive effects and unnecessary DOM complexity.
- Keep motion subtle and honour reduced-motion preferences.

## Design test

Before adding a visual element, ask:

1. Does it clarify hierarchy, state, or action?
2. Does it make the interface easier to understand?
3. Would the screen become harder to use without it?
4. Can this choice be explained through a user task without referring to a specific external screen or asset?

If the answer to the first three questions is no, or the fourth question cannot be answered independently, do not add the element without further justification.
