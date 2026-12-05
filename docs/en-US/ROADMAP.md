<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Roadmap

The roadmap is deliberately small. Moonwell should grow only when a real interface task exposes a missing pattern.

## Phase 0 — Establish direction

- [x] Define product purpose and non-goals.
- [x] Establish the restrained visual direction.
- [x] Build a dependency-free interactive reference demo.
- [x] Document the initial concept set and design tokens.
- [x] Record accessibility and clean-room boundaries.

## Phase 1 — Validate the concepts

- [ ] Use the patterns in at least one small real application.
- [ ] Identify redundant elements and remove them.
- [ ] Review keyboard and screen-reader behaviour with real assistive technology.
- [ ] Check text and control contrast against WCAG criteria.
- [ ] Decide whether the patterns should remain framework-agnostic or target a first implementation stack.

## Phase 2 — Extract reusable building blocks

- [ ] Define a small component inventory based on validated patterns.
- [ ] Specify component inputs, states, and interaction contracts.
- [ ] Separate semantic tokens from component-specific styles.
- [ ] Add examples and usage guidance for each stable component.
- [ ] Add automated checks only where they provide meaningful coverage.

## Phase 3 — Package, only if needed

- [ ] Choose a target ecosystem and build tool based on actual use.
- [ ] Define versioning and compatibility policy.
- [ ] Add package metadata and release workflow.
- [x] Select an open-source licence: GNU GPL-3.0-or-later.

## Out of scope unless a real need appears

- Large component catalogues.
- Theme builders and visual editors.
- Procedural or generated textures.
- Heavy animation systems.
- Multiple framework adapters before one implementation is proven.
