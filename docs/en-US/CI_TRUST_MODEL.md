<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell CI Trust Model

- **Status:** Normative automation security policy.
- **Primary edition:** Russian.
- **English edition:** This document.

## 1. Events and permissions

- Pull Requests are validated with the `pull_request` event, not the privileged `pull_request_target` event.
- The workflow receives only `contents: read`.
- Repository secrets are not used in jobs that execute Pull Request code.
- `actions/checkout` is pinned to a full commit SHA; `persist-credentials: false`.
- Python dependencies are pinned to exact versions and SHA-256 hashes; installation uses `--require-hashes` and `--only-binary=:all:`.
- Checks do not publish releases, deploy the application, modify Git refs, or write files to the repository.
- The workflow has a timeout; permissions and dependencies are reviewed whenever CI changes.

## 2. Trust boundary

The `pull_request` event validates the Pull Request revision in the context of its target branch. The workflow, tests, and validator may be modified in the same Pull Request they validate.

A passing CI run confirms only that the validation mechanism in that revision completed successfully. It does not prove that the validator itself is independently unchanged, that requirements are correct, that the interface is accessible, or that materials are legally cleared.

For a single-maintainer project, the maintainer manually reviews changes to workflows, validation scripts, tests, SPDX configuration, and the asset register. CI must not be presented as an independent attestation of its own validation code.

## 3. Sensitive files

The following require particular review:

- `.github/workflows/**`;
- `scripts/**`;
- `tests/**`;
- `SPDX_POLICY.toml` and `ASSET_PROVENANCE.toml`;
- `requirements-checks.txt`;
- build, test, and publishing configuration when introduced.

Changes to these areas should be narrowly scoped. Review permissions, events, action and dependency pinning, absence of secrets, test coverage, and possible bypasses of validation.

## 4. Artifacts and future publishing

Reports, screenshots, and browser-test traces may be retained as diagnostic artifacts when their purpose, contents, access, and retention period are documented. They must not contain secrets, personal data, or unintended user materials.

Package, website, and release publishing are outside the current CI scope. They require a separate trust model, separate permissions, an explicit trigger, and manual review of the result.

## 5. Main-branch protection

GitHub settings must separately protect `main`: prohibit force pushes and deletion, require Pull Requests, and require the successful CI status once it has been configured. A single-maintainer project must not impose a fictitious independent-review requirement. The actual Ruleset state must be checked in repository settings, not inferred from the existence of this document.
