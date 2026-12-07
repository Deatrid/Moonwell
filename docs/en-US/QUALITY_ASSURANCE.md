<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Quality Assurance

- **Status:** Normative validation policy.
- **Primary edition:** Russian.
- **English edition:** This document.

## 1. Quality model

Validation is organized in layers. No single test type replaces another: correct logic does not prove visual clarity, visual similarity does not prove accessibility, and a passing CI run does not establish the legal provenance of materials.

| Layer | Purpose | Use |
| --- | --- | --- |
| 0. Repository | SPDX, structure, links, localization, assets | Every change |
| 1. Unit | Isolated logic and utilities | Changed logic |
| 2. Component | States and interaction of an individual component | Once components exist |
| 3. Integration | Coordinated behavior across elements and flows | Related UI scenarios |
| 4. End-to-end | Key user journeys in a browser | After a browser stack is approved |
| 5. Visual regression | Unintended visual changes in a controlled environment | After baselines are created and approved |
| 6. Manual review | Usability, visual hierarchy, accessibility, responsiveness | Significant UI changes |

## 2. Interface validation

For each changed pattern, validate applicable scenarios:

- the primary user path and expected transitions;
- empty state, no results, error, loading, success, and disabled states;
- keyboard navigation, visible focus, logical focus order, and dialog behavior;
- semantic structure, control names, error messages, and assistive-technology support;
- contrast, text scaling, reduced motion, and states that do not rely on color alone;
- narrow and wide viewports, overflow, long translations, and different input methods;
- boundary values, slow responses, and missing optional data.

Not every component must implement every listed state. Its specification must identify applicable states and justify those that do not apply.

## 3. Visual regression

Visual baselines are created only for approved concepts and a fixed test environment. Each baseline set documents the browser and version, operating system, viewport, scale, color scheme, locale, fonts, and reduced-motion settings.

Dynamic data, timestamps, random values, and unstable external resources must be controlled or excluded from comparison. Tolerances must not be chosen to hide meaningful defects. Updating a baseline requires a rationale and manual review.

Screenshots, reports, and traces from CI are diagnostic artifacts with a limited retention period. They must not be published automatically as release materials or committed to the repository without a separate decision.

## 4. Accessibility and manual review

Automated tools can detect some issues but cannot certify full accessibility. Manual review includes keyboard operation, focus order and visibility, semantic structure, clarity of labels and messages, text scaling, responsiveness, and dialog behavior.

For a substantive change, record:
- the commit and validation environment;
- the scenarios and steps performed;
- expected and actual results;
- status: `PASS`, `FAIL`, `BLOCKED`, or `NOT RUN`;
- known limitations and checks not performed.

A check that was not performed must not be reported as successful. An unknown state is not evidence of compliance.

## 5. Completion criteria

A change is ready for integration when:
1. acceptance criteria are met;
2. required automated checks pass;
3. manual review is completed for affected UI scenarios;
4. documentation and localizations are synchronized;
5. SPDX and asset provenance are checked;
6. known issues are disclosed rather than hidden;
7. the result matches the approved specification.

The current Moonwell CI validates repository structure, Markdown, SPDX, and asset metadata. Browser, component, and visual layers will be added only alongside a real implementation and a justified choice of tools.
