<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Moonwell — project brief

## Purpose

Moonwell is a small collection of reusable interface concepts for applications that value clarity over novelty. It helps a developer choose a sensible layout and interaction pattern without starting from a blank page.

## Product statement

A lightweight, framework-agnostic reference collection for functional, concise, comfortable, and simple interfaces.

## Intended users

- Developers building small desktop, web, or utility applications.
- Solo developers who want consistent interface patterns without adopting a large design system.
- Contributors who prefer clear examples and written rules over elaborate mockups.

## Core values

1. **Useful before decorative.** Every visible element must support a task, communicate state, or improve orientation.
2. **Simple before clever.** Prefer familiar controls and predictable behaviour.
3. **Quiet by default.** Use a restrained palette, flat surfaces, and limited emphasis.
4. **Small by design.** Keep concepts and components composable; avoid unnecessary abstraction.
5. **Accessible by default.** Support keyboard use, visible focus, semantic markup, and reduced motion.
6. **Independent implementation.** References inform high-level design qualities only; implementation and assets are original.

## Scope for the first milestone

- A static, dependency-free concept gallery.
- Five patterns: overview, settings, library, workspace/editor, and dialogs/feedback.
- Shared visual tokens and component guidance.
- Responsive layouts for narrow and wide screens.
- Working sample interactions sufficient to evaluate each concept.

## Non-goals

- A production-ready component framework.
- A specific framework integration (React, Vue, Svelte, etc.).
- User accounts, remote data, persistence, routing, or backend services.
- Detailed game-inspired skins, textures, shader effects, or 3D UI.
- Pixel-perfect recreation of any reference game.

## Definition of done for a concept

A concept is ready when:

- Its primary task is clear from the page title and structure.
- The main action is visually distinct and labelled.
- Controls have a clear state and sensible behaviour.
- The layout remains usable at mobile widths.
- Keyboard focus is visible and controls are operable without a pointer.
- The concept works without external assets or runtime dependencies.
- Decorative details can be removed without changing the interaction model.

## Current status

The repository contains a first visual and interaction prototype. The patterns and tokens are proposals, not a stable public API. Future work should validate them against real small applications before extracting a reusable package.
