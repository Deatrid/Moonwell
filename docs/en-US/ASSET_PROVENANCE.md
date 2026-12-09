<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Media Asset Provenance Register

**Status:** Normative media provenance and admission register  
**Authoritative edition:** Russian  
**Russian edition:** [Реестр происхождения медиа-активов](../ASSET_PROVENANCE.md)  
**Machine-readable register:** Root file ASSET_PROVENANCE.toml

## 1. Purpose

This register records the provenance, purpose, type, category, and admission status of all distributed Moonwell media: icons, textures, illustrations, animation, and user-interface sound effects. It supplements the [SPDX Policy](SPDX_POLICY.md): SPDX describes a file's license notices, while this register records its origin and admission. General requirements are defined in the [Media System](MEDIA_SYSTEM.md).

## 2. Current state

The current tree contains 16 original SVG icons in the `icon` category, the three-layer vector composition `overview-welcome.svg`, and the repository README banner. The banner is kept as an assembled SVG plus eight separate source SVG layers under `repository-page/assets/`; their assembly order is defined by `repository-page/banner/manifest.toml`. All assets carry embedded SPDX notices and individual schema version 3 records in the central registry. Textures, animation, and sound effects have not been added; their empty directories are not created.

Every new asset must be reviewed and registered before it is included in a distributed project version. A registry entry does not replace manual review of authorship and rights.

## 3. Machine-readable record

Each ASSET_PROVENANCE.toml version 3 record must contain id, path, kind, media_type, category, creator, rights_holder, copyright, created_or_obtained, purpose, origin, and status. The ID is a unique lowercase identifier. The path identifies an existing regular file under assets/. created_or_obtained uses YYYY-MM-DD format. copyright is a non-empty list of exact SPDX-FileCopyrightText notices and must match the file or sidecar. attribution and notes are optional text fields. The validator checks type, category, and directory alignment.

Example of an original asset:

~~~toml
[[assets]]
id = "moonwell-example-ui-tone"
path = "assets/audio/ui/example-tone.wav"
kind = "original"
media_type = "audio"
category = "ui-sound"
creator = "Example Creator"
rights_holder = "Example Rights Holder"
copyright = ["2026 Example Creator"]
created_or_obtained = "2026-12-07"
purpose = "Optional confirmation signal for an approved interface action."
origin = "created-internally"
status = "approved"
notes = "Preserve synthesis parameters and editable source."
~~~

This is an illustrative example; it does not describe an actual file or rights holder.

The category determines the directory and permitted media type: icon — vector-image or raster-image under assets/graphics/icons/; texture — raster-image under assets/graphics/textures/; illustration — vector-image or raster-image under assets/graphics/illustrations/, with repository-page/assets/ as a scoped location for README banner resources; motion — animation under assets/motion/; ui-sound — audio under assets/audio/ui/. For third-party material, kind is third-party and origin contains the exact HTTPS source. The path, source, license, and copyright notices must match the third-party entry in SPDX_POLICY.toml. Do not set status to approved before reviewing rights.

## 4. Required information

Each admitted asset is registered in ASSET_PROVENANCE.toml as a separate record with a unique ID and exact path. Each record must identify:

- a unique ID and exact repository path;
- its purpose and place of use in Moonwell;
- its author and rights holder;
- the exact HTTPS source for third-party material or `created-internally` for original material; a brief creation-process description may be added to `notes`; its media type and category;
- the date obtained or created;
- the exact `SPDX-FileCopyrightText` notices in the required `copyright` field;
- license and terms of use through the SPDX header/sidecar and the exact `SPDX_POLICY.toml` entry for third-party material;
- required attribution and usage limitations;
- compatibility with the project license;
- review status and limitations.

The `rights_holder` field identifies the rights holder and does not have to match the copyright notice text verbatim. The separate `copyright` field records the exact SPDX notices, which must match the file or sidecar. For third-party material, the `copyright` list must also exactly match the `SPDX_POLICY.toml` entry. The license remains in the file's SPDX notice and, for third-party material, in the SPDX registry; it is intentionally not duplicated in a separate field.

For independently created assets, preserve an editable source file when reasonable and briefly record the creation process. Do not invent an author, date, or source retroactively.

## 5. SPDX and binary materials

Binary formats and files without suitable comment syntax require a `.license` sidecar. This is especially relevant to raster images, audio, and animation. Original Moonwell materials use GPL-3.0-only; third-party materials retain their own reviewed licenses and notices.

## 6. Admission of third-party materials

A third-party asset may be admitted only after its rights, source, license, terms of use, attribution, and compatibility have been reviewed. Its SPDX classification and entry in `SPDX_POLICY.toml` must agree with this register.

Unknown provenance, missing permission, or unclear terms mean the asset is **not admitted**. It must not be published until the uncertainty is resolved.

## 7. Register changes

Adding, replacing, or removing an asset and its machine-readable record must happen in the same project change. The Pull Request must identify affected IDs, the reason for the change, and the validation performed.

Checking for SPDX notices does not establish actual rights ownership and does not replace human review.
