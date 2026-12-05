<!-- SPDX-License-Identifier: GPL-3.0-or-later -->
<!-- Copyright (C) 2026 Deatrid -->
<!-- Modified by Deatrid on 2026-12-05 -->

# Asset provenance register

This document records the observable provenance of Moonwell materials. It does not replace authorship confirmation, a rights holder's permission, or legal review.

## Inventory

There are six inline SVG elements in index.html. The current prototype contains no separate icon files, icon packages, or external icon-loading URLs.

| ID | Use | Visible content | Provenance status |
| --- | --- | --- | --- |
| moonwell-brand-mark | Brand mark | Crescent and two horizontal lines | Author and source are not recorded in the available history |
| nav-overview-icon | Overview navigation | Four rectangular tiles | Author and source are not recorded |
| nav-settings-icon | Settings navigation | Three lines with circular controls | Author and source are not recorded |
| nav-library-icon | Library navigation | Folder outline | Author and source are not recorded |
| nav-workspace-icon | Workspace navigation | Document and text lines | Author and source are not recorded |
| nav-dialogs-icon | Dialogs navigation | Speech bubble and text lines | Author and source are not recorded |

## Evidence status

Established by the current tree: all six SVGs are embedded in index.html; no external icon files, source URLs, or icon packages are connected; earlier documentation contains no individual author, licence, source, or creation-date records for these shapes.

Not established: who created each SVG path; whether the shapes were made from scratch or based on an external example; whether the Moonwell rights holder owns all relevant rights.

The absence of a discovered source link is not proof of original authorship. Until the maintainer confirms provenance or replaces these items with documented assets, the status of all six elements is **verification required**. Do not present them as legally cleared original assets.

## Rule for new materials

Before adding an image, icon, font, sound, text, or other protected material, record:
- the exact URL or a description of how it was created independently;
- author and rights holder;
- licence or written permission;
- date obtained or created;
- repository path and place of use;
- required notices and attribution;
- compatibility with the project licence.

For independently created material, retain the editable source file and a short creation note. Do not add an asset while rights or permitted-use terms remain unclear.

## External dependencies

At the time of this inventory, no external runtime libraries, remote scripts, external stylesheets, web fonts, or remote images were found. The script scripts/check_project.py checks selected common external references but is not a licence scanner and does not prove content provenance.

## Register history

The initial inventory was made on 2026-12-05 by reviewing the current index.html. Historical source files for the SVGs were not found. Unknown provenance is not reconstructed retroactively.
