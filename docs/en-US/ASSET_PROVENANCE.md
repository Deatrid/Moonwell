<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Asset Provenance Register

**Status:** Material provenance and admission register  
**Authoritative edition:** Russian  
**Russian edition:** [Реестр происхождения активов](../ASSET_PROVENANCE.md)  
**Machine-readable register:** Root file ASSET_PROVENANCE.toml

## 1. Purpose

This register records the provenance of Moonwell artwork and other visual or creative materials. It supplements the [SPDX Policy](../SPDX_POLICY.md): SPDX describes a file's authorship and license notices, while this register records its origin, purpose, and admission status.

## 2. Current state

The current tree contains no separately distributed assets under assets/. Therefore, ASSET_PROVENANCE.toml contains an empty assets = [] array.

The absence of an entry does not establish original authorship. Every new asset must be reviewed and recorded before it is included in a distributed project revision.

## 3. Machine-readable record

Each ASSET_PROVENANCE.toml record must contain id, path, kind, creator, purpose, origin, and status. The ID is a unique lowercase identifier. The path must identify an existing regular file under assets/. Optional attribution and notes fields provide additional text.

Example of an original asset:

~~~toml
[[assets]]
id = "moonwell-example-icon"
path = "assets/icons/example.svg"
kind = "original"
creator = "Deatrid"
purpose = "Icon used by an approved Moonwell example."
origin = "created-internally"
status = "approved"
~~~

For a third-party asset, kind is third-party and origin contains an HTTPS source. The exact path, source, license, and copyright notices must match the third-party entry in SPDX_POLICY.toml. Do not set the status to approved before the rights and terms have been reviewed.

## 4. Required information

Each admitted asset is registered in ASSET_PROVENANCE.toml as a separate record with a unique ID and exact path. Each record must identify:

- a unique ID and exact repository path;
- its purpose and place of use in Moonwell;
- its author and rights holder, when known;
- its exact source or a description of independent creation;
- the date obtained or created;
- its license or permission and permitted use;
- required attribution and notices;
- compatibility with the project license;
- review status and limitations.

For independently created assets, preserve an editable source file when reasonable and briefly record the creation process. Do not invent an author, date, or source retroactively.

## 5. Admission of third-party materials

A third-party asset may be admitted only after its rights, source, license, terms of use, attribution, and compatibility have been reviewed. Its SPDX classification and entry in `SPDX_POLICY.toml` must agree with this register.

Unknown provenance, missing permission, or unclear terms mean the asset is **not admitted**. It must not be published until the uncertainty is resolved.

## 6. Register changes

Adding, replacing, or removing an asset and its machine-readable record must happen in the same project change. The Pull Request must identify affected IDs, the reason for the change, and the validation performed.

Checking for SPDX notices does not establish actual rights ownership and does not replace human review.
