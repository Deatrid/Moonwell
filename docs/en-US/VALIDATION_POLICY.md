<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Project Validation Policy

**Status:** Normative technical policy  
**Authoritative edition:** Russian  
**Russian edition:** [Политика проверок проекта](../VALIDATION_POLICY.md)  
**Applies to:** All changes included in the Moonwell repository

## 1. Purpose

This policy defines reproducible automated and manual validation for Moonwell. It supplements the [Project Principles](PROJECT_PRINCIPLES.md), [SPDX Policy](SPDX_POLICY.md), and [CI Trust Model](CI_TRUST_MODEL.md).

Validation should catch licensing, localization, formatting, and structural defects before changes are integrated. A successful validator run does not automatically establish legal clearance, design quality, or interface accessibility.

## 2. File inventory

The validator inventories tracked Git files and non-ignored untracked files. Inventory uses NUL delimiters so that spaces and special characters in paths are handled correctly.

Every file must be recognized as one of the following:
- original Moonwell material;
- explicitly registered third-party material;
- the root text of the selected license;
- an accompanying `.license` metadata file.

Unknown formats are not silently skipped. A file without a supported comment syntax requires a valid sidecar file. Exceptions are registered by exact path; globs, broad patterns, and whole-directory exclusions are prohibited.

## 3. Required checks

The automated validator checks:

1. **Required files.** Presence of key documents, the SPDX policy, root `LICENSE`, and validator configuration.
2. **Inventory.** No skipped, unknown, orphaned, or incorrectly classified files.
3. **SPDX.** Correct copyright notices and exactly one license identifier; original materials must use the exact identifier `GPL-3.0-only`.
4. **Third-party materials.** Actual notices must match the exact entry in `SPDX_POLICY.toml`; an HTTPS source and a syntactically valid SPDX License Expression are required.
5. **Exceptions.** Only explicitly described, exact-path entries are permitted; the root `LICENSE` is the only file classified as `license-text`.
6. **Sidecars.** No orphaned, nested, or symbolic-link `.license` files, and no conflicts between sidecars and inline notices.
7. **Markdown.** Blank lines before headings, existence of relative link and local image targets, and prevention of their paths escaping the repository.
8. **Localization.** Automatic discovery of all Markdown documents under docs/ and validation of their counterparts under docs/en-US/; matching heading hierarchy; validation of the language switch and documentation-link routing on both README landing pages and within each docs/ language edition; the only permitted cross-language exception is an explicitly labelled link to the paired document; and allowance only for exact-path exceptions registered in LOCALIZATION_EXCEPTIONS.
9. **LICENSE.** Standard GNU GPL v3 markers and a SHA-256 digest matching the pinned value, so accidental text changes are detected.
10. **Media register.** Every media file in the approved `assets/` and `repository-page/assets/` roots must have an `ASSET_PROVENANCE.toml` record with a valid media type and category, path alignment, creator, rights holder, `copyright` notice list, YYYY-MM-DD date, purpose, status, and consistent SPDX notices between the file and registries.

The required-file list and the README landing-page pair are explicitly defined in the validator. Markdown pairs under docs/ are discovered automatically from their paths, so adding a document does not require manually adding a pair to a list. Exceptions are defined only in LOCALIZATION_EXCEPTIONS, by the exact path of the Russian edition and a non-empty rationale. The validator rejects missing pairs, invalid exception paths, and exceptions for files that no longer exist.

The `repository-page/assets/` directory is restricted to the nine README-banner paths explicitly listed in the validator's `REPOSITORY_PAGE_BANNER_ASSETS` allowlist. Other media files are not permitted there; ordinary illustrations belong under `assets/graphics/illustrations/`.

Media-register checks and future UI validation levels are also described in the [Media System](MEDIA_SYSTEM.md), [Quality Assurance](QUALITY_ASSURANCE.md), and the [Asset Provenance Register](ASSET_PROVENANCE.md).

## 4. Validator unit tests

The `tests/test_check_project.py` suite tests the validation mechanism itself, not just the current project files. Tests must cover valid cases and fail-closed behavior for malformed or duplicate SPDX tags, unsupported formats, missing sidecars, invalid registry entries, invalid media categories and types, invalid dates, missing or mismatched `SPDX-FileCopyrightText` notices, category/path mismatches, unsafe paths, symbolic links, broken Markdown links, missing document pairs, incorrect README language routing and cross-language links within documents, invalid localization exceptions, mismatched translation structures, and modifications to the license text.

Test fixtures use temporary directories. They must not modify the project working tree or depend on the maintainer's personal files.

## 5. Local execution

The exact environment setup and validation sequence are documented in the [Development Workflow](DEVELOPMENT.md). The primary commands are:

```sh
python3 -m unittest discover --start-directory tests --verbose
python3 scripts/check_project.py
```

The validator supports a `--root` argument for checking a separate test Git tree. The minimum Python version is 3.11.

## 6. User-interface checks

The current validator checks repository structure and documentation. It does not claim to perform visual application testing while no application is part of the validated revision.

When executable interfaces are introduced, acceptance criteria for those changes must additionally define applicable functional, visual, responsive, keyboard, and accessibility checks. Such checks are introduced with a concrete implementation and a justified test environment.

## 7. Automation limits

Automated license-format validation does not prove that an author owns the rights. Checking an HTTPS link does not prove that a source is trustworthy. Comparing heading structure does not prove translation quality. Passing CI does not establish that a visual design is usable or accessible.

Ambiguous rights, unknown asset provenance, differences in meaning, and disputed project decisions remain matters for manual audit. Unknown or unverified states must not be marked compliant.
