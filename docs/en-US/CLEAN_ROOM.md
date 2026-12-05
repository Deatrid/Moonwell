# Clean-room principles and reference boundaries

Moonwell's GitHub repository is the implementation space. Research and discussion that informed the project concept took place separately. This document records the boundary between broad reference study and original implementation.

## What may inform the design

The reference games *The Legend of Zelda: Ocarina of Time* and *The Legend of Zelda: Majora's Mask* may inform high-level, non-exclusive design qualities, such as:

- the contrast between calm natural spaces and more mysterious environments;
- restrained natural colours with occasional warm or cool accents;
- clear silhouettes and a compact visual hierarchy;
- a sense of order, place, and atmosphere;
- a balance between familiar structures and a small amount of visual character.

These are broad observations, not source materials or implementation templates.

## What must not be copied into Moonwell

- Game source code, decompiled code, or copied algorithms.
- Extracted textures, models, fonts, audio, sprites, screenshots, or other game assets.
- Nintendo or Zelda logos, names used as Moonwell branding, or official-looking marks.
- Character, mask, item, or emblem artwork.
- A pixel-perfect recreation of a game menu, inventory, HUD, map, or other distinctive screen.
- Text or creative material copied from the games' manuals, dialogue, or promotional material.

## Implementation rules

1. Describe desired behaviour in neutral, task-focused requirements.
2. Design Moonwell's own information architecture and component APIs.
3. Create original CSS, markup, icons, and examples.
4. Use common interface conventions where useful, not distinctive game-specific arrangements.
5. Keep a record of design decisions and the reason for each non-obvious pattern.
6. Remove any asset or detail whose origin or permission is unclear.

## Important limitation

This is a practical project boundary and provenance note, not a legal certification. A strict legal clean-room process generally requires documented separation between people who inspect protected implementation details and people who implement the substitute. The current project uses a separate implementation repository and original code, but the research and implementation context is not independently isolated by separate teams. Do not describe this repository as legally certified clean-room software.

## Third-party material

The current prototype uses no external images, fonts, icons, textures, or runtime libraries. If third-party material is added later, record its source, licence, attribution requirements, and the exact files that use it.
