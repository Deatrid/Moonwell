<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Interface concepts

These concepts are small, repeatable starting points. They are not rigid templates; each should be adapted to the user's actual task and information structure.

## 01 — Overview

**Purpose:** give a quick understanding of current status and the next useful action.

**Typical anatomy:**
- Page title and concise context.
- One primary summary or status area.
- A small set of useful metrics, if they help a decision.
- Recent activity or changes.
- One obvious next action.

**Interaction rules:**
- Metrics must have meaning and context, not exist to decorate the page.
- Recent activity should be ordered consistently and use readable timestamps.
- A dashboard should not become a wall of cards.

**Good fit:** utility apps, project tools, launchers, small admin surfaces.

## 02 — Settings

**Purpose:** let users understand and change preferences without guesswork.

**Typical anatomy:**
- Settings grouped by topic.
- Short labels and optional one-line descriptions.
- Toggles for immediate binary preferences.
- Select controls for a small number of mutually exclusive options.
- A note when changes are temporary, immediate, or require saving.

**Interaction rules:**
- Do not use a toggle for an action that runs once.
- Keep the control close to its label and explanation.
- Make the current value visible.
- Avoid deeply nested categories for a small application.

**Good fit:** desktop utilities, editors, launchers, personal tools.

## 03 — Library / Collection

**Purpose:** help users find, scan, and open saved items.

**Typical anatomy:**
- A clear collection title and item count where useful.
- Search for text-based discovery.
- A small number of useful filters.
- List or grid items with title, type, and one-line context.
- A clear empty state when no items match.

**Interaction rules:**
- Search should filter the visible set, not merely decorate the toolbar.
- Filters should expose their selected state.
- Cards should be clickable only when the whole card is a genuine action; otherwise use a labelled action control.
- Avoid showing metadata that does not help scan or choose.

**Good fit:** asset browsers, note collections, preset managers, small catalogs.

## 04 — Workspace / Editor

**Purpose:** help users create or update one item in a focused space.

**Typical anatomy:**
- Short title and optional context.
- The minimum set of fields needed for the task.
- Clear required/optional indicators.
- A primary save/apply action and a safe secondary action where needed.
- Helpful feedback after completion.

**Interaction rules:**
- Use semantic labels associated with form fields.
- Validate at the point where the user can act on the problem.
- Preserve entered data when validation fails.
- Keep optional fields optional.
- Avoid decorative side panels unless they provide useful guidance.

**Good fit:** small editors, setup flows, metadata forms, utility configuration.

## 05 — Dialogs / Feedback

**Purpose:** handle short decisions and confirm the outcome of actions.

**Typical anatomy:**
- A specific title describing the decision.
- A short explanation of the consequence.
- A safe exit action.
- One primary action, labelled with the actual verb.
- A brief non-blocking notification after routine success.

**Interaction rules:**
- Do not use a confirmation dialog for harmless, reversible actions.
- Put the consequence in plain language.
- Never label a destructive action only as “OK”.
- Keep keyboard focus inside a modal dialog and return it to the invoking control when closed.
- Use a live region for status messages.

**Good fit:** delete/overwrite confirmation, create-item flows, short notices, completion feedback.

## Choosing a concept

Start with the task, not the visual style:

- Need to understand status? Start with **Overview**.
- Need to change preferences? Start with **Settings**.
- Need to find or browse things? Start with **Library**.
- Need to create or edit one thing? Start with **Workspace**.
- Need to make a short decision or communicate an outcome? Start with **Dialogs / Feedback**.

Combine concepts only when the workflow requires it. Do not create a new pattern just to make a screen look different.
