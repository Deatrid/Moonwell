<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# SPDX and File Licensing Policy

- **Status:** Normative technical policy.
- **Primary edition:** Russian.
- **English edition:** This document.

## 1. General requirements

- Original Moonwell materials use the SPDX identifier `GPL-3.0-only` exclusively.
- Every maintained file must carry copyright information and exactly one `SPDX-License-Identifier` when its format supports comments.
- The notice must be in the file's leading comment, not after executable code.
- Formats without a supported comment syntax use an exact `<file-path>.license` sidecar.
- Years and authorship notices must reflect actual contributions. Do not assign every file automatically to one author.
- An unknown format or binary file without a valid sidecar is not silently skipped.

## 2. Inventory

The validator inventories Git-tracked files and non-ignored untracked files. Every file must be checked; broad directory and extension exclusions are prohibited.

Sidecar checks include:
- target file existence;
- no orphaned or nested sidecars;
- no simultaneous inline notice and sidecar;
- regular files without symbolic links;
- exact license and copyright-notice matching for registered third-party materials.

## 3. Third-party materials and exceptions

Third-party material does not become Moonwell property and is not automatically relicensed under GPL-3.0-only. Its source, author, license, notices, and permitted use must be established before inclusion.

Including third-party material requires:
1. an exact path and registry entry;
2. an HTTPS source or another verifiable documented basis when created locally;
3. an SPDX expression validated by an SPDX parser;
4. actual notices in the file or its sidecar;
5. manual review of license compatibility, lawful use, and attribution.

Exceptions to normal notices are defined only for an exact path in `SPDX_POLICY.toml`, with a classification and reason. Globs, patterns, and exceptions for entire file types are prohibited. The only current exception is the root `LICENSE`, which contains the standard GNU GPLv3 text.

## 4. Root license integrity

The `LICENSE` file is checked as a regular non-symlink file and compared with a pinned SHA-256 digest. The `LICENSE -text` rule in `.gitattributes` prevents line-ending normalization from changing its bytes.

Do not add project SPDX headers, corrections, or extra notices to the standard license text. The GPL-3.0-only selection is recorded in project files and policy.

## 5. Automated and manual review

The local checker and CI validate leading headers, SPDX License Expression syntax, unknown formats without sidecars, inventory, the asset register, local Markdown links, language-edition structure, and the root `LICENSE` SHA-256.

The parser checks SPDX expression syntax but does not make a legal compatibility determination. Source, authorship, permission, exclusive rights, and distribution terms are reviewed by a person. Passing metadata checks does not prove ownership of copyright.
