# Design principles

Moonwell uses a restrained visual language with a subtle classic-fantasy atmosphere. The influence of *Ocarina of Time* and *Majora's Mask* is intentionally indirect: mood, natural colour relationships, clear object silhouettes, quiet monumentality, and the contrast between calm and unusual spaces.

The proposed mood balance is approximately **70% Ocarina of Time and 30% Majora’s Mask**. This is a creative direction, not a measured rule: the first reference contributes the calm, grounded fantasy foundation; the second contributes a smaller amount of twilight mood, unusual accents, and expressive symbolism. The goal is not to make modern interfaces look old. The goal is to make practical interfaces feel considered and memorable without sacrificing usability.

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

## 4. Use references as atmosphere, not templates

Broad qualities worth carrying forward:

- A natural, grounded palette with restrained warm and cool accents.
- Clear silhouettes and recognisable symbols.
- Calm composition with occasional distinctive focal points.
- A sense of order, place, and quiet mystery.
- Contrast between open, calm areas and more expressive accents.

Do not reproduce a game menu, inventory arrangement, HUD, map, character, mask, logo, emblem, texture, sound, or other recognisable game asset. Do not use extracted screenshots as project assets.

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

If the answer to all three is no, leave it out.
