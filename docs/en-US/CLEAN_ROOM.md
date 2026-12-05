<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Independent implementation policy (Clean Room)

This repository is the workspace for independently designing and implementing Moonwell. Research into specific products, games, screens, and other references stays in the separate Dirty Room workspace. What crosses the boundary is not research material, but only neutrally phrased requirements and Moonwell's own decisions.

These rules are intended to reduce the risk of unintentionally reproducing another implementation and to make the origin of project decisions traceable.

## 1. Boundary between Dirty Room and Clean Room

**Dirty Room** is for research: specific names and links, screenshots, screen analyses, notes about distinctive elements, and comparisons of other implementations.

**Clean Room** is for independent work on Moonwell: user-task requirements, information-architecture decisions, original tokens, components, markup, styles, icons, examples, and tests.

Only an abstracted observation may cross into Clean Room when it:
- has meaning on its own, without the source product's name or image;
- describes a general, non-exclusive quality rather than a specific arrangement or artistic solution;
- has been converted into a requirement about a user task or interface quality;
- can be understood and implemented without access to the source screen.

If a requirement cannot be explained without referring to a particular screen, image, composition, or other distinctive reference element, it stays in Dirty Room and is not copied into this repository.

Examples of neutral requirements:
- “The primary action must be more visually prominent than secondary actions.”
- “Users must be able to understand the current state without hovering.”
- “The layout must reflow on narrow screens.”
- “Colour accents must be limited and have a clear role.”

Do not transfer instructions such as “make this screen look like [product name],” exact arrangements, measurements, coordinates, palettes, internal resource names, or reproduction steps.

## 2. Material that must not be transferred into Moonwell

- Source, decompiled, or copied code; implementation fragments; and internal files from third-party projects.
- Extracted images, textures, models, fonts, audio, sprites, screenshots, or other assets without explicit permission and an appropriate licence.
- Logos, trademarks, names, or styling that could imply an official relationship or suggest that Moonwell originates from another product.
- Character, item, emblem, or other recognisable creative artwork belonging to third parties.
- Pixel-perfect or near-identical reproductions of distinctive screens, menus, HUDs, inventories, maps, or compositions.
- Text, dialogue, descriptions, or other creative material copied from third-party works.
- Research notes, screenshots, or links that would turn Clean Room implementation into step-by-step reproduction of a source.

Common interface conventions, accessibility requirements, and functional ideas may be used independently, but Moonwell's concrete implementation must be designed anew.

## 3. Decision and implementation workflow

1. Describe the problem as a user task, not as a similarity to another screen.
2. Write a neutral requirement and acceptance criteria.
3. Record each significant decision in `docs/DECISION_LOG.md` with an ID in the form `MW-DEC-NNN`.
4. Before implementation, commit the approved neutral specification and decision-log entry separately, using the `docs(spec):` prefix.
5. Implement the decision independently in HTML, CSS, JavaScript, or a subsequently selected stack in a separate commit using `feat:`, `fix:`, or `refactor:`. Include the decision ID in the commit message.
6. Record validation: acceptance criteria, manual checks, tests, and affected files.
7. If implementation reveals that a requirement must change, update the specification and decision log in a new commit first, then continue implementation in a separate commit.

Do not combine a material requirement change and its implementation in one commit. Typographical corrections and purely editorial changes may remain documentation-only commits.

### Existing history

The repository's initial commit added the documentation and source implementation together. Earlier versions of the README and design-principles document also contained specific reference titles and a percentage describing their presumed influence. Those details have been replaced with neutral requirements in the current documents, but the older versions remain accessible in Git history. They are not the current specification. Do not rewrite the history or describe it as more detailed than it is. These limitations are recorded in `MW-DEC-006` and `MW-DEC-007`. The separate-commit rule applies to subsequent changes.

## 4. Decision log and provenance

For each significant decision, record:
- the neutral user need or task;
- options that were actually considered;
- the selected decision and the reason;
- related files and commits;
- acceptance criteria and checks actually performed;
- the origin of input requirements at a safely abstracted level.

Do not retroactively invent dates, discussions, options, or test results. When history is unknown, say so and mark the entry as retrospective. When a decision changes, create a new record instead of rewriting the old one.

See `docs/DECISION_LOG.md`.

## 5. Third-party material and dependencies

The current prototype declares no external images, fonts, icons, textures, or runtime libraries. Before adding third-party material, record:
- the exact source and files;
- the author or rights holder, when known;
- the licence or basis for permitted use;
- required notices and attribution;
- where it is used in the repository.

Do not add material while its origin, licence, or permission remains unclear.

## 7. Asset register and change validation

Every non-text asset, including inline SVG, must be recorded in docs/en-US/ASSET_PROVENANCE.md with its source or independent-creation method, author / rights holder, licence or permission, date, use location, and attribution. Unknown details must be stated.

Before distribution, verify SPDX, copyright and modification-date notices; preservation of the complete LICENSE; a successful run of python3 scripts/check_project.py; passing GitHub Actions; and exact implementation SHAs in the decision log.

Automated checks do not establish authorship, validate every possible licence combination, or replace manual review. Do not release assets marked “verification required” without rights-holder confirmation or replacement.

## 6. Limitations of this workflow

These rules describe a practical independent-development process, not a legal certification. Moonwell's Dirty Room / Clean Room separation is a separation of workspaces and material types, not a separation between independent teams or employees: one author may have access to both contexts.

A strict legal clean-room procedure may require additional organizational and evidentiary safeguards depending on the circumstances. Therefore, describe Moonwell as using a **Clean Room-inspired workflow** and independent-implementation rules, not as legally certified clean-room software.
