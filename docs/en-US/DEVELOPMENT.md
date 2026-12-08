<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Development and Local Validation Workflow

**Status:** Normative maintainer instructions  
**Authoritative edition:** Russian  
**Russian edition:** [Процесс разработки и локальной проверки](../DEVELOPMENT.md)

## 1. Environment requirements

The validation environment requires:
- Git;
- Python 3.11 or newer;
- pip with support for hash-checked requirements installation.

The current Moonwell technical foundation does not require Node.js, a frontend package bundler, or an external runtime library.

## 2. Create a virtual environment

From the repository root, run:

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install --require-hashes --only-binary=:all: -r requirements-doc-checks.txt
```

Validation dependencies are installed only in the virtual environment. Do not bypass the pinned hashes.

## 3. Validation sequence

After changing the project, run:

```sh
python3 -m unittest discover --start-directory tests --verbose
python3 scripts/check_project.py
```

The first command runs tests for the validator itself. The second validates the current repository tree. Both commands must complete successfully.

CI runs this sequence on the minimum declared Python version, 3.11, and on Python 3.14. Other Python 3.11+ releases are not individually listed in CI.

To validate a separate Git tree, run:

```sh
python3 scripts/check_project.py --root /path/to/repository
```

The supplied path must be the root of a Git repository. Validation must not depend on the shell's current working directory.

## 4. UI component specification

Before implementing a substantive component or pattern, define the user task and usage boundaries; anatomy and content hierarchy; applicable variants and states; input parameters and events, when needed; keyboard and pointer behavior; semantics, accessible names, and focus management; responsiveness and localization; empty, error, loading, and boundary scenarios; acceptance criteria and asset provenance.

Do not declare an internal implementation to be a public API prematurely. A stable contract is introduced through a separate decision after practical reuse has been validated.

## 5. Preparing a substantive change

For substantive changes, work should be divided into sequential parts:

1. Specification and acceptance criteria.
2. Implementation of the approved solution.
3. Tests and confirmation of the result.

This separation may use separate commits in one Pull Request. Small corrections may use a simplified process when they do not alter requirements, behavior, architecture, or project boundaries.

For substantive work, separating specification, implementation, and validation into logical stages improves traceability. Tasks use separate short-lived branches with clear prefixes: docs/, feat/, fix/, test/, build/, ci/, refactor/, and engineering/.

Before opening a Pull Request, check `git diff --check`, the final diff, new files, localization, SPDX notices, and asset provenance. Do not report checks as successful unless they were performed.

## 6. Pull Requests and integration

A Pull Request must describe:
- the change goal and affected requirements or decisions;
- the project areas changed;
- acceptance criteria;
- validation commands and actual results;
- known limitations and outstanding questions.

Before merging, manually review changes to CI, the validator, tests, the SPDX registry, and dependency files. An automated status does not replace this review.

## 7. Current infrastructure limits

The current technical foundation validates repository structure, documentation, and SPDX metadata. It does not run visual browser tests, build an application, or test the performance or accessibility of a real interface. Those stages will be introduced only after an executable component and a separate set of criteria exist.

## 8. Media admission

Before adding a media file, select its category and target directory using the [Media System](MEDIA_SYSTEM.md), and verify the creator, rights holder, creation or acquisition date, source, and license terms. Add a version 3 record to ASSET_PROVENANCE.toml and an appropriate SPDX header or `.license` sidecar. For original synthesized sounds, preserve synthesis parameters and an editable source where reasonable. Manually review visual or audio quality, then run the unit tests and validator. Do not create empty directories, placeholder files, or unverified records.
