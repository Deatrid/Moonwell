<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# SPDX Marking Policy

**Status:** Normative project policy  
**Authoritative edition:** Russian  
**Russian edition:** [Политика маркировки SPDX](../SPDX_POLICY.md)

## 1. Purpose

This policy defines a consistent method for recording authorship, licensing, and provenance for every Moonwell file. It applies to all files in the Git inventory and supplements the [Project Principles](../PROJECT_PRINCIPLES.md).

## 2. Inventory and classification

The validator uses the complete list of tracked and non-ignored untracked files. Each item belongs to one of these categories:

- `project` — original Moonwell material;
- `third-party` — third-party material admitted through an explicit registry entry;
- `license-text` — only the unmodified root `LICENSE` file;
- `.license` — an accompanying metadata file for a specific file whose format does not support a suitable comment.

An unknown format without a sidecar is an error. Globs, extension-based exclusions, and whole-directory exclusions are not permitted.

## 3. Original Moonwell materials

Every original file must contain:
- at least one `SPDX-FileCopyrightText`;
- exactly one `SPDX-License-Identifier`;
- the exact identifier `GPL-3.0-only`.

Notices must appear in the leading comment supported by the file format or in an accompanying `<file-path>.license` file. A notice placed after executable code or document content is not accepted.

Years and authors must reflect actual contributions. The validator must not automatically assign every new file to one author without review.

## 4. Third-party materials

Third-party material is admitted only after rights, license terms, permitted use, compatibility, and attribution requirements have been reviewed. It requires an exact-path entry in `SPDX_POLICY.toml` with these fields:

- `classification = "third-party"`;
- a concise inclusion `reason`;
- an HTTPS `source`;
- the exact SPDX License Expression in `license`;
- the actual copyright notices in `copyright`.

Notices in the file or its sidecar must match the registry. SPDX License Expressions are checked by a library using the SPDX License List. This checks syntax and recognized identifiers; it does not determine legal compatibility or establish rights.

A third-party file must not be represented as original Moonwell material or automatically relicensed under GPL-3.0-only.

## 5. Sidecars and special exceptions

- Files without a supported comment syntax require an accompanying `.license` file.
- A sidecar must correspond to an existing regular file; orphaned sidecars and symbolic links are prohibited.
- Inline notices and a sidecar must not be used for the same file.
- Nested sidecars and TOML registry entries for `.license` files are prohibited.
- Exceptions are allowed only for exact paths with an explicit classification and rationale. Wildcard patterns are not allowed.
- The root `LICENSE` is the only permitted `license-text` file. No fictitious Deatrid copyright notice is added to it.

Example third-party file entry:

```toml
[files."assets/example.svg"]
classification = "third-party"
reason = "Required asset with verified distribution rights."
source = "https://example.org/example.svg"
license = "CC-BY-4.0"
copyright = ["2024 Example Author"]
```

This example illustrates the record format. It does not authorize inclusion of the example or any other third-party asset without an actual rights review.

## 6. Root LICENSE

The `LICENSE` file contains the complete, unmodified standard text of GNU GPL version 3. The validator checks its key markers, regular-file status, and pinned SHA-256 digest. GitHub repository metadata currently displays the generic identifier `GPL-3.0`; Moonwell's precise normative identifier remains `GPL-3.0-only`, as pinned in `SPDX_POLICY.toml` and the file headers. When resolving this difference, follow the project's SPDX policy rather than GitHub's less-specific automatically displayed field.

A changed license text must not be accepted merely by updating the digest. If a replacement is genuinely required, it must be handled as a separate change with verification of the official text and manual review of the diff. Project SPDX headers and fictitious copyright notices must not be added to the standard license text.

## 7. Relationship to the asset register

SPDX_POLICY.toml points to ASSET_PROVENANCE.toml as the separate machine-readable asset register. The asset register defines the ID, path, origin type, admission status, and exact `copyright` notice list; the SPDX policy defines the license, source, and actual notices. For original media, the `copyright` list must match the file or sidecar notices. For third-party assets, notices must agree across the file, ASSET_PROVENANCE.toml, and SPDX_POLICY.toml.

## 8. Automated validation

`scripts/check_project.py` validates the Git inventory, classifications, headers, sidecars, registry, SPDX License Expressions, local Markdown links, localization pairs, and integrity of `LICENSE`.

SPDX License Expressions are parsed using dependencies with pinned versions and SHA-256 hashes in `requirements-doc-checks.txt`. Install them in a virtual environment as described in the [Development Workflow](DEVELOPMENT.md).

For original media files, the `copyright` list in ASSET_PROVENANCE.toml must exactly match `SPDX-FileCopyrightText` in the header or sidecar. For third-party media, the `copyright` lists in both registries must match. The `rights_holder` field separately identifies the rights holder and does not replace copyright notices.

Automated validation does not replace manual review of permitted use, license compatibility, source reliability, and actual authorship.

## 9. Media files

This policy applies to all graphic, animation, and audio files. Binary formats and files without suitable comment syntax require an accompanying `.license` file. The provenance register additionally records media type, category, rights holder, creation or acquisition date, and the exact `copyright` notice list. For original media, this list must match `SPDX-FileCopyrightText` in the file or sidecar; for third-party material, it must also match the notices in `SPDX_POLICY.toml`. The presence of an SPDX header or sidecar does not establish that rights are valid.

## 10. External development and validation tools

The following tools are used only in development or CI environments. They are not copied into the Moonwell tree or distributed as part of the project's source files. The listed licenses apply to the respective external packages and action; they do not change the license of original Moonwell files.

| Tool | Pinned version | License | Purpose |
|---|---:|---|---|
| [boolean.py](https://pypi.org/project/boolean.py/5.0/) | 5.0 | BSD-2-Clause | Boolean logic used by the SPDX expression parser |
| [license-expression](https://pypi.org/project/license-expression/30.4.4/) | 30.4.4 | Apache-2.0 | SPDX License Expression validation |
| [actions/checkout](https://github.com/actions/checkout/tree/3d3c42e5aac5ba805825da76410c181273ba90b1) | 7.0.1, pinned by full commit SHA | MIT | Source checkout in GitHub Actions |

Python package versions and SHA-256 artifact hashes are pinned in `requirements-doc-checks.txt`; the GitHub Action is pinned by full commit SHA in the workflow. Their licenses are not file-level exceptions in the repository: the packages and action are not vendored or included in the distributed Moonwell tree. If copies of their source code or binaries are added in the future, each included file will require a separate review and registration.
