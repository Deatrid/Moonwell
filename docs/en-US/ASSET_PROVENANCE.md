<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Media Asset Provenance Register

**Status:** Normative media provenance and admission register  
**Authoritative edition:** Russian  
**Russian edition:** [Реестр происхождения активов](../ASSET_PROVENANCE.md)  
**Machine-readable register:** Root file ASSET_PROVENANCE.toml

## 1. Purpose

This register records the provenance, purpose, type, category, and admission status of all distributed Moonwell media: icons, textures, illustrations, animation, and user-interface sound effects. It supplements the [SPDX Policy](../SPDX_POLICY.md): SPDX describes a file's license notices, while this register records its origin and admission. General requirements are defined in the [Media System](MEDIA_SYSTEM.md).

## 2. Current state

The current tree contains no separately distributed media files, so ASSET_PROVENANCE.toml contains an empty assets = [] array. The register does not require empty directories.

The absence of an entry does not establish original authorship. Every new asset must be reviewed and recorded before it is included in a distributed project revision.

## 3. Machine-readable record

Each ASSET_PROVENANCE.toml version 2 record must contain id, path, kind, media_type, category, creator, rights_holder, created_or_obtained, purpose, origin, and status. The ID is a unique lowercase identifier. The path identifies an existing regular file under assets/. created_or_obtained uses YYYY-MM-DD format. attribution and notes are optional text fields. The validator checks type, category, and directory alignment.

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
created_or_obtained = "2026-12-07"
purpose = "Optional confirmation signal for an approved interface action."
origin = "created-internally"
status = "approved"
notes = "Preserve synthesis parameters and editable source."
~~~

The category determines the directory and permitted media type: icon — vector-image or raster-image under assets/graphics/icons/; texture — raster-image under assets/graphics/textures/; illustration — vector-image or raster-image under assets/graphics/illustrations/; motion — animation under assets/motion/; ui-sound — audio under assets/audio/ui/. For third-party material, kind is third-party and origin contains the exact HTTPS source. The path, source, license, and copyright notices must match the third-party entry in SPDX_POLICY.toml. Do not set status to approved before reviewing rights.

## 4. Required information

Each admitted asset is registered in ASSET_PROVENANCE.toml as a separate record with a unique ID and exact path. Each record must identify:

- a unique ID and exact repository path;
- its purpose and place of use in Moonwell;
- its author and rights holder;
- its exact source or a description of independent creation; its media type and category;
- the date obtained or created;
- its license or permission and permitted use;
- required attribution and notices;
- compatibility with the project license;
- review status and limitations.

For independently created assets, preserve an editable source file when reasonable and briefly record the creation process. Do not invent an author, date, or source retroactively.

## 5. SPDX and binary materials

Binary formats and files without suitable comment syntax require a `.license` sidecar. This is especially relevant to raster images, audio, and animation. Original Moonwell materials use GPL-3.0-only; third-party materials retain their own reviewed licenses and notices.

## 6. Admission of third-party materials

A third-party asset may be admitted only after its rights, source, license, terms of use, attribution, and compatibility have been reviewed. Its SPDX classification and entry in `SPDX_POLICY.toml` must agree with this register.

Unknown provenance, missing permission, or unclear terms mean the asset is **not admitted**. It must not be published until the uncertainty is resolved.

## 7. Register changes

Adding, replacing, or removing an asset and its machine-readable record must happen in the same project change. The Pull Request must identify affected IDs, the reason for the change, and the validation performed.

Checking for SPDX notices does not establish actual rights ownership and does not replace human review.
