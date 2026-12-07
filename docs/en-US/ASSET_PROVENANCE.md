<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Asset Provenance Register

- **Status:** Normative technical policy.
- **Primary edition:** Russian.
- **English edition:** This document.

## 1. Purpose

This document defines how Moonwell tracks visual and other external resources: SVG, raster images, icons, fonts, audio, video, and other files included in demonstrations and components.

The machine-readable register is the root-level `ASSET_PROVENANCE.toml` file. This Markdown document defines the rules; it does not replace registry records or rights review.

## 2. What must be registered

Every individual resource file included in the repository or a distributable build must be registered. For inline SVG and other resources embedded directly in HTML/CSS/JS, provenance must be documented in the nearest specification or comment with a unique asset ID linked to the project register.

The absence of an external link or the presence of a file in an old commit does not establish original authorship.

## 3. Required fields

Each record contains:
- a permanent unique ID;
- an exact relative path;
- origin type: `original` or `third-party`;
- author or creator;
- source;
- SPDX license;
- admission status;
- copyright information.

Third-party resources additionally require an HTTPS source and attribution text. Manual review must establish permitted use and compatibility with GPL-3.0-only; a syntactically valid SPDX expression is not proof of compatibility.

## 4. Approval and distribution restriction

Only resources with `approved` status may enter a distributable version. Material with unknown provenance, unclear licensing, or missing permission must not be added to `assets/` or used in components until the issue is resolved.

Original Moonwell assets must be independently created and licensed under GPL-3.0-only. Third-party resources retain their original licenses and required notices; automatic relicensing is prohibited.

## 5. Validation

The validator checks unique IDs and paths, file existence, absence of symbolic links, required fields, and a registry entry for every file with a recognized image, font, audio, or video extension.

Human review remains mandatory for authorship, rights, source, permission, correct attribution, and license compatibility.
