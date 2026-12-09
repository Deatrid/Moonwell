<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Quality Assurance

**Status:** Normative quality model  
**Authoritative edition:** Russian  
**Russian edition:** [Обеспечение качества Moonwell](../QUALITY_ASSURANCE.md)

## 1. Quality model

Quality is checked at several independent levels. One level does not replace another: correct logic does not establish visual clarity, visual similarity does not establish accessibility, and passing CI does not establish material provenance.

| Level | What is checked | When it applies |
| --- | --- | --- |
| 0. Repository | SPDX, inventory, structure, links, localization, assets | Every change |
| 1. Unit | Isolated logic, utilities, data transformations | For changed logic |
| 2. Component | Component states, inputs, and interactions | When real components exist |
| 3. Integration | Components working together and connected flows | For related scenarios |
| 4. End-to-end | Key user journeys in a browser | After the browser stack is approved |
| 5. Visual regression | Unintended appearance changes | After stable visual baselines are approved |
| 6. Manual review | Clarity, usability, accessibility, responsiveness, and specification compliance | For substantive UI changes |

Levels are introduced as the corresponding product exists. Listing a level here does not mean its infrastructure has already been implemented.

## 2. UI component checks

The specification for each component or pattern defines the applicable variants and states. Where relevant, checks cover default, hover, focused, pressed, and selected states; disabled, loading, error, empty, and success states; the primary user flow and boundary values; keyboard operation, visible focus, semantics, and accessible names; text scaling, contrast, reduced motion; narrow and wide screens, overflow, long strings in both localizations, and different input methods.

A component does not have to implement every listed state. Inapplicable states must be identified in the specification with a brief explanation.

For the current Overview, Moonwell applies an additional internal distinguishability target: the boundaries of the task input, checkbox, and language button, as well as the focus outline, must provide at least 3:1 contrast against the tested adjacent backgrounds. This is a conservative, consistent project baseline. It does not claim that [WCAG 2.2 Success Criterion 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast) requires a separate contrasting border for every control with a visible text label; the W3C Understanding document describes that exception.

## 3. Visual regression

Visual baselines are created only for approved components or demonstrations in a fixed environment. Each baseline set records the browser and version, operating system, viewport size, scale, color scheme, locale, fonts, and reduced-motion settings.

Dynamic data, timestamps, random values, and network resources must be controlled. A baseline change requires an explanation and manual inspection. Comparison thresholds must not be used to hide meaningful defects.

Screenshots, traces, and CI reports are diagnostic artifacts. Their publication, retention period, and inclusion in the repository are decided separately.

## 4. Accessibility and manual review

Automated tools detect only a subset of issues. Manual review of affected UI includes keyboard operation, focus visibility and order, understandable labels, semantics, scaling, responsiveness, and dialog behavior. Assistive-technology checks are performed for relevant scenarios when applicable.

For a substantive change, record the commit and environment, scenarios and actual steps, expected and actual results, status PASS/FAIL/BLOCKED/NOT RUN, and known limitations or checks not performed.

A check that was not performed cannot have PASS status. Not finding an issue is not evidence when the check did not cover the relevant scenario.

## 5. Completion criteria

A change is ready for integration when acceptance criteria are met, applicable automated checks pass, affected UI receives manual review, localizations are synchronized, and SPDX and material provenance are checked.

Known problems, deferred checks, and limitations must be stated explicitly. Do not claim general accessibility, visual stability, or cross-browser compatibility based on one narrow automated test.

The current CI checks the repository, SPDX, and documentation. Component, browser, and visual checks will be introduced together with real components and a justified choice of tools.

## 6. Media review

Media is reviewed before a file is admitted to the public tree. This supplements automated ASSET_PROVENANCE.toml and SPDX validation. For the first SVG icon edition, automated tests check set membership, XML structure, dimensions, viewBox, stroke/currentColor consistency, embedded SPDX notices, and the absence of external references or active content. For the Overview composition, tests additionally check the exact 400 × 240 viewBox for the master image and each layer, XML structure, SPDX notices, individual registry records, equality between each layer and its corresponding master-image group, paint order, and local use of the three layers in Overview and the master image in the gallery. Manual review of an illustration assesses its fit with the intent and genre, compositional integrity, spatial layers, hierarchy of primary and secondary focal points, visual-mass balance, viewing direction, and purposeful use of negative space. It also checks silhouette clarity at the actual display size, fit within the welcome area, clipping and text overlap at responsive widths, and distinction against the background. Object dimensions and proportions, consistent perspective, inset background contours, and their soft terminals are assessed separately. For roads and other elongated forms, review the continuity of their side boundaries, visible beginning, logical endpoint, perspective-dependent width, and relationship between the endpoint and the surrounding scene. When real-world objects are depicted, verify their characteristic shape and construction, proportions, perspective, plausible connections, ground contact, and material consistency. Any detail that makes an object look inaccurate or ambiguous must be refined or removed; reducing the number of objects is preferable to accumulating decorative shorthand. Textures must not interfere with reading; illustrations must be appropriate and must not replace required text; animation must have a functional reason, avoid irritating flashing, and respect reduced-motion preferences; sounds must be distinguishable, moderate in loudness, and not fatiguing when repeated. Important states and actions must remain understandable without sound and with animation disabled. Manual review is recorded in the Pull Request and is not replaced by a passing CI run.

## 7. Checks for the first Overview prototype

The following manual checks apply to `examples/overview/` before the prototype is considered complete:

- open `index.html` directly in current desktop and mobile browsers without a network connection;
- check 320 px, intermediate, and wide viewports for horizontal overflow or lost content;
- operate every interactive element with the keyboard and verify visible focus and the skip-navigation link;
- add a task, check and uncheck it, and verify that active, completed, and total counters are all derived from the same list, alongside activity-feed entries and live-region announcements;
- switch between Russian and English and verify that labels, the date, input errors, events, and announcements change without reloading;
- on a wide screen, verify exact alignment of the three welcome-illustration layers; at widths up to 520 px, verify that they move below the text without clipping or overlap; also assess scene legibility at approximately 300 × 180;
- check long strings in both localizations, text scaling, and the system reduced-motion preference;
- confirm that the demonstration requests no external resources and stores no data outside the page.

The repository CI currently validates source metadata and structure but does not run browser tests. Until these checks are actually performed, their status is NOT RUN, not PASS.
