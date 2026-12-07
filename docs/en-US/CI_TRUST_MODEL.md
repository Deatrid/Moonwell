<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# CI Trust Model

**Status:** Normative automation-security document  
**Authoritative edition:** Russian  
**Russian edition:** [Модель доверия CI](../CI_TRUST_MODEL.md)

## 1. Purpose

This document defines the trust boundaries of GitHub Actions and local validation scripts in Moonwell. It supplements the [Validation Policy](../VALIDATION_POLICY.md) and does not replace manual review.

## 2. Events and permissions

The validation workflow must follow these restrictions:

- Pull Requests use the standard `pull_request` event, not the privileged `pull_request_target` event.
- The workflow receives only `contents: read` permission.
- Repository secrets are not used.
- External Actions are pinned to full commit SHAs.
- Credential persistence is disabled for `actions/checkout` using `persist-credentials: false`.
- Python dependencies are installed with exact versions and SHA-256 hashes; installation is limited to prebuilt wheel packages.
- The workflow does not publish releases or packages, deploy the application, modify branches, or write data to the repository.
- Jobs have an execution timeout.

## 3. Trust boundary

The `pull_request` event validates the Pull Request revision against its target branch. The workflow, tests, and validator can be changed in the same Pull Request that they validate.

A successful CI run confirms only that the validation mechanism in the tested revision completed successfully. It does not prove that the validator or workflow remained independently trusted.

This is an explicit trust boundary for a personal project. The maintainer is responsible for manually reviewing CI infrastructure changes before they are merged. The current CI must not be described as an independent attestation of its own validation code.

## 4. Sensitive changes

The following components require particular attention:

- `.github/workflows/**`;
- `scripts/check_project.py`;
- `tests/**`;
- `SPDX_POLICY.toml`;
- `requirements-doc-checks.txt`;
- `SPDX_POLICY.*`, `ASSET_PROVENANCE.toml`, `VALIDATION_POLICY.*`, `QUALITY_ASSURANCE.*`, and `PROJECT_STRUCTURE.*`;
- `LICENSE` and its pinned digest.

Changes to these components should be narrowly scoped and reviewed carefully. Before merging, manually compare the diff with the target branch and confirm that checks, token permissions, Action and dependency pinning, path handling, and error reporting have not been weakened.

## 5. GitHub protection and future hardening

Protection of `main`, required status checks, and the prohibition of force-pushes are configured separately in GitHub. The presence of a workflow does not mean branch protection is enabled.

If external maintainers join the project or independent validation becomes necessary, a separate trusted service or GitHub App that publishes a status from its own trusted context may be considered. Merely renaming a workflow or switching to a privileged event does not create an independent guarantee.
