<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell

Moonwell is an independent project for compact, clear, and reusable user-interface concepts. The project develops incrementally: demonstrations are first validated as concepts and may become stable components or part of a library only after a separate decision.

**Primary language:** Russian.  
**Additional locale:** English (US).  
**License for original materials:** [GNU GPL-3.0-only](LICENSE).

## Project documentation

- [Project principles](docs/PROJECT_PRINCIPLES.md)
- [Repository structure](docs/PROJECT_STRUCTURE.md)
- [Development workflow](docs/DEVELOPMENT_WORKFLOW.md)
- [Quality assurance](docs/QUALITY_ASSURANCE.md)
- [CI trust model](docs/CI_TRUST_MODEL.md)
- [SPDX policy](docs/SPDX_POLICY.md)
- [Asset provenance register](docs/ASSET_PROVENANCE.md)

English editions are located in [English editions](docs/en-US/PROJECT_PRINCIPLES.md).

## Local checks

Checks require Python 3.11 or newer, Git, and a virtual environment:

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install --require-hashes --only-binary=:all: -r requirements-checks.txt
python3 -m unittest discover --start-directory tests --verbose
python3 scripts/check_project.py
```

The checks validate repository structure and Git inventory, SPDX notices, the asset register, Markdown links, language-edition consistency, and the integrity of the `LICENSE` file.

These commands currently validate repository documentation and metadata. They do not replace functional, browser, visual, or manual testing of future UI components.

## Project status

Moonwell does not yet commit to a specific UI framework, build system, or browser-testing platform. Those decisions will be made separately when approved requirements and an implementation demonstrate a real need.
