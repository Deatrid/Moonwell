<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

<div align="center">

<p align="center">
  <img src="repository-page/assets/moonwell-repository-banner.svg" alt="Moonwell — a moonlit landscape with sparse stars, an ancient forest silhouette, a stone archway, and moonlit water." width="100%">
</p>

<p align="center">
  <a href="README.md">Русский</a> ·
  <a href="README.en-US.md">English (US)</a>
</p>

</div>

---

Moonwell is an independent project for creating compact, understandable, and reusable user-interface concepts.

Its purpose is to develop clear ways of presenting information and organizing interaction without unjustified complexity, excessive infrastructure, or premature commitment to a specific technology stack.

## Current status

> The repository contains the project's normative and technical foundation, its first standalone interactive Overview prototype, 16 original SVG icons, and its first vector illustration.
>
> The prototype remains a demonstration, not a full application, stable component library, or public API. Media files are local; no external resources are used.

## Language and localization

Russian is the project's primary language. The English (US) edition is maintained separately and must match the Russian edition in meaning and requirements.

Choose the page language:

[Русский →](README.md)

## Project documents

- [Project Principles](docs/en-US/PROJECT_PRINCIPLES.md)
- [SPDX Policy](docs/en-US/SPDX_POLICY.md)
- [CI Trust Model](docs/en-US/CI_TRUST_MODEL.md)
- [Project Validation Policy](docs/en-US/VALIDATION_POLICY.md)
- [Asset Provenance Register](docs/en-US/ASSET_PROVENANCE.md)
- [Media System](docs/en-US/MEDIA_SYSTEM.md)
- [Media Style Guide](docs/en-US/MEDIA_STYLE.md)
- [Repository Page Maintenance](repository-page/README.en-US.md)
- [Development Workflow](docs/en-US/DEVELOPMENT.md)
- [Project Structure](docs/en-US/PROJECT_STRUCTURE.md)
- [Interface Concepts](docs/en-US/INTERFACE_CONCEPTS.md)
- [UI Quality Assurance](docs/en-US/QUALITY_ASSURANCE.md)
- [Decision Log](docs/en-US/DECISION_LOG.md)

This English page links only to English editions of project documents. Russian editions are available from the Russian-language page.

## Online previews

After GitHub Pages is enabled for the `main` branch with `/(root)` as the publishing source, the project landing page will be available at the [Moonwell project site](https://deatrid.github.io/Moonwell/). It opens the interactive [Overview](examples/overview/index.html) and the [original media gallery](examples/media/index.html) in separate tabs. Both demonstrations use files from the published repository revision; local data changes are not stored outside the browser tab.

## Run Overview locally

From the root of a cloned repository, start Python's built-in HTTP server:

```sh
python3 -m http.server 8000
```

Open `http://127.0.0.1:8000/examples/overview/` in a browser. Stop the server with `Ctrl+C`. No additional dependencies are required. Added tasks and state changes exist only in the open page and reset when it is reloaded.

## Project validation

Local dependency installation and validation commands are documented in the [development workflow](docs/en-US/DEVELOPMENT.md). Automated checks cover file inventory, SPDX notices, registered exceptions, Markdown, local links, and synchronization of language editions.

Automated checks supplement manual review. They do not replace review of asset provenance, accessibility, or interface usability.

## License

Original Moonwell materials are distributed under GNU General Public License version 3 only — SPDX: `GPL-3.0-only`. The complete, unmodified license text is in [LICENSE](LICENSE). Third-party materials retain their own licenses and rights-holder terms.

## Initial interface concepts

Implementation has started with the first demonstration direction — [Overview](examples/overview/index.html). Original icons and a welcome illustration have been prepared for it; all media can be viewed in the [local media gallery](examples/media/index.html). This remains a standalone HTML/CSS/JavaScript prototype, not a stable component or API. It uses no frameworks, third-party libraries, or external resources.

The planned concept areas are Overview, Settings, Library, Workspace, and Dialogs. Their purpose and criteria are described in the [interface concepts specification](docs/en-US/INTERFACE_CONCEPTS.md).
