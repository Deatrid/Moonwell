#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Regression tests for Moonwell's repository validation tool."""
from __future__ import annotations

import hashlib
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_project  # noqa: E402


class HeaderTests(unittest.TestCase):
    def setUp(self) -> None:
        check_project.ERRORS.clear()

    def test_html_header_and_tags(self) -> None:
        text = (
            "<!--\n"
            "SPDX-FileCopyrightText: 2026 Deatrid\n"
            "SPDX-License-Identifier: GPL-3.0-only\n"
            "-->\n"
        )
        header = check_project.leading_header(text, "html")
        self.assertIsNotNone(header)
        tags = check_project.parse_tags(header or "", "sample.md")
        self.assertEqual(tags["License-Identifier"], ["GPL-3.0-only"])
        self.assertEqual(check_project.ERRORS, [])

    def test_hash_header_after_shebang(self) -> None:
        text = (
            "#!/usr/bin/env python3\n"
            "# SPDX-FileCopyrightText: 2026 Deatrid\n"
            "# SPDX-License-Identifier: GPL-3.0-only\n"
            "print('ok')\n"
        )
        header = check_project.leading_header(text, "hash")
        self.assertIsNotNone(header)
        tags = check_project.parse_tags(header or "", "sample.py")
        self.assertEqual(tags["License-Identifier"], ["GPL-3.0-only"])

    def test_css_requires_block_comment_header(self) -> None:
        self.assertIsNone(check_project.leading_header(
            "// SPDX-FileCopyrightText: 2026 Deatrid\n"
            "// SPDX-License-Identifier: GPL-3.0-only\n",
            "css",
        ))
        self.assertIsNotNone(check_project.leading_header(
            "/*\nSPDX-FileCopyrightText: 2026 Deatrid\n"
            "SPDX-License-Identifier: GPL-3.0-only\n*/\n",
            "css",
        ))

    def test_header_after_code_is_not_accepted(self) -> None:
        self.assertIsNone(check_project.leading_header(
            "print('x')\n# SPDX-License-Identifier: MIT\n",
            "hash",
        ))

    def test_missing_and_duplicate_required_tags_fail(self) -> None:
        check_project.parse_tags(
            "SPDX-License-Identifier: GPL-3.0-only\n"
            "SPDX-License-Identifier: GPL-3.0-only\n",
            "sample.py",
        )
        self.assertTrue(any("missing SPDX-FileCopyrightText" in item for item in check_project.ERRORS))
        self.assertTrue(any("exactly one SPDX-License-Identifier" in item for item in check_project.ERRORS))

    def test_unknown_spdx_tag_fails(self) -> None:
        check_project.parse_tags(
            "SPDX-FileCopyrightText: 2026 Deatrid\n"
            "SPDX-License-Identifier: GPL-3.0-only\n"
            "SPDX-Unknown: value\n",
            "sample.py",
        )
        self.assertTrue(any("unsupported SPDX tag" in item for item in check_project.ERRORS))

    def test_project_license_is_exact(self) -> None:
        check_project.check_tags(
            {
                "FileCopyrightText": ["2026 Deatrid"],
                "License-Identifier": ["GPL-3.0-or-later"],
            },
            "sample.md",
        )
        self.assertTrue(any("expected SPDX license 'GPL-3.0-only'" in item for item in check_project.ERRORS))

    @unittest.skipUnless(
        importlib.util.find_spec("license_expression"),
        "pinned SPDX parser is not installed",
    )
    def test_spdx_parser_rejects_unknown_identifier(self) -> None:
        check_project.validate_expression("Not-A-Real-License", "sample.md")
        self.assertTrue(any("invalid SPDX License Expression" in item for item in check_project.ERRORS))


class InventoryTests(unittest.TestCase):
    def setUp(self) -> None:
        check_project.ERRORS.clear()

    def make_root(self, root: Path, extra: str = "") -> None:
        (root / "LICENSE").write_text("GNU GENERAL PUBLIC LICENSE", encoding="utf-8")
        (root / "SPDX_POLICY.toml").write_text(
            "# SPDX-FileCopyrightText: 2026 Deatrid\n"
            "# SPDX-License-Identifier: GPL-3.0-only\n"
            'version = 1\nproject_license = "GPL-3.0-only"\n'
            'asset_manifest = "ASSET_PROVENANCE.toml"\n'
            '[files."LICENSE"]\nclassification = "license-text"\nreason = "unmodified license"\n'
            + extra,
            encoding="utf-8",
        )

    def scan(self, root: Path, paths: list[str]) -> list[str]:
        check_project.ERRORS.clear()
        check_project.check_spdx(paths, root)
        return list(check_project.ERRORS)

    def test_git_inventory_uses_explicit_root(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "candidate.md").write_text("candidate", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "candidate.md"], check=True)
            self.assertEqual(check_project.inventory(root), ["candidate.md"])

    def test_git_inventory_is_nul_delimited(self) -> None:
        result = mock.Mock(stdout=b"README.md\0docs/file with spaces.md\0README.md\0")
        with mock.patch.object(check_project.subprocess, "run", return_value=result) as run:
            self.assertEqual(
                check_project.inventory(),
                ["README.md", "docs/file with spaces.md"],
            )
            self.assertIn("-z", run.call_args.args[0])

    def test_binary_file_uses_sidecar(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(root)
            (root / "image.bin").write_bytes(b"\x00\x01")
            (root / "image.bin.license").write_text(
                "SPDX-FileCopyrightText: 2026 Deatrid\n"
                "SPDX-License-Identifier: GPL-3.0-only\n",
                encoding="utf-8",
            )
            self.assertEqual(
                self.scan(root, [
                    "LICENSE", "SPDX_POLICY.toml", "image.bin", "image.bin.license",
                ]),
                [],
            )

    def test_unknown_format_without_sidecar_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(root)
            (root / "new.asset").write_bytes(b"\x00\x01")
            errors = self.scan(root, ["LICENSE", "SPDX_POLICY.toml", "new.asset"])
            self.assertTrue(any("unsupported format" in item for item in errors))

    def test_sidecar_symlink_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(root)
            (root / "item.bin").write_bytes(b"\x00")
            (root / "metadata.txt").write_text(
                "SPDX-FileCopyrightText: 2026 Deatrid\n"
                "SPDX-License-Identifier: GPL-3.0-only\n",
                encoding="utf-8",
            )
            (root / "item.bin.license").symlink_to(root / "metadata.txt")
            errors = self.scan(root, [
                "LICENSE", "SPDX_POLICY.toml", "item.bin", "item.bin.license",
            ])
            self.assertTrue(any("symbolic links are not permitted" in item for item in errors))

    def test_license_text_exception_is_limited_to_root_license(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(
                root,
                '[files."other.txt"]\nclassification = "license-text"\n'
                'reason = "not a license"\n',
            )
            (root / "other.txt").write_text("not a license", encoding="utf-8")
            errors = self.scan(root, ["LICENSE", "SPDX_POLICY.toml", "other.txt"])
            self.assertTrue(any("only root LICENSE" in item for item in errors))

    def test_third_party_source_requires_https(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(
                root,
                '[files."vendor/item.bin"]\nclassification = "third-party"\n'
                'reason = "fixture"\nsource = "http://example.org/item"\n'
                'license = "MIT"\ncopyright = ["2024 Example Author"]\n',
            )
            (root / "vendor").mkdir()
            (root / "vendor/item.bin").write_bytes(b"\x00")
            (root / "vendor/item.bin.license").write_text(
                "SPDX-FileCopyrightText: 2024 Example Author\n"
                "SPDX-License-Identifier: MIT\n",
                encoding="utf-8",
            )
            errors = self.scan(root, [
                "LICENSE", "SPDX_POLICY.toml", "vendor/item.bin", "vendor/item.bin.license",
            ])
            self.assertTrue(any("requires an HTTPS source" in item for item in errors))

    @unittest.skipUnless(
        importlib.util.find_spec("license_expression"),
        "pinned SPDX parser is not installed",
    )
    def test_third_party_metadata_must_match_registry(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(
                root,
                '[files."vendor/item.bin"]\nclassification = "third-party"\n'
                'reason = "fixture"\nsource = "https://example.org/item"\n'
                'license = "MIT"\ncopyright = ["2024 Example Author"]\n',
            )
            (root / "vendor").mkdir()
            (root / "vendor/item.bin").write_bytes(b"\x00")
            (root / "vendor/item.bin.license").write_text(
                "SPDX-FileCopyrightText: 2024 Different Author\n"
                "SPDX-License-Identifier: MIT\n",
                encoding="utf-8",
            )
            errors = self.scan(root, [
                "LICENSE", "SPDX_POLICY.toml", "vendor/item.bin", "vendor/item.bin.license",
            ])
            self.assertTrue(any("does not match registered" in item for item in errors))

    def test_policy_version_rejects_boolean(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(root)
            policy = root / "SPDX_POLICY.toml"
            policy.write_text(
                policy.read_text(encoding="utf-8").replace("version = 1", "version = true"),
                encoding="utf-8",
            )
            errors = self.scan(root, ["LICENSE", "SPDX_POLICY.toml"])
            self.assertTrue(any("version must be the integer 1" in item for item in errors))

    def test_policy_cannot_register_sidecar(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(
                root,
                '[files."image.bin.license"]\nclassification = "third-party"\n'
                'reason = "fixture"\nsource = "https://example.org/image"\n'
                'license = "MIT"\ncopyright = ["2024 Example Author"]\n',
            )
            (root / "image.bin.license").write_text(
                "SPDX-FileCopyrightText: 2024 Example Author\n"
                "SPDX-License-Identifier: MIT\n",
                encoding="utf-8",
            )
            errors = self.scan(root, ["LICENSE", "SPDX_POLICY.toml", "image.bin.license"])
            self.assertTrue(any("sidecar metadata files must not have registry entries" in item for item in errors))

    def test_orphan_sidecar_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(root)
            (root / "missing.bin.license").write_text(
                "SPDX-FileCopyrightText: 2026 Deatrid\n"
                "SPDX-License-Identifier: GPL-3.0-only\n",
                encoding="utf-8",
            )
            errors = self.scan(root, ["LICENSE", "SPDX_POLICY.toml", "missing.bin.license"])
            self.assertTrue(any("orphan .license sidecar" in item for item in errors))

    def test_wildcard_registry_path_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.make_root(
                root,
                '[files."assets/*.svg"]\nclassification = "third-party"\n'
                'reason = "fixture"\nsource = "https://example.org/assets"\n'
                'license = "MIT"\ncopyright = ["2024 Example Author"]\n',
            )
            errors = self.scan(root, ["LICENSE", "SPDX_POLICY.toml"])
            self.assertTrue(any("wildcard path" in item for item in check_project.ERRORS))


class MarkdownTests(unittest.TestCase):
    def setUp(self) -> None:
        check_project.ERRORS.clear()

    def test_document_language_routing_allows_explicit_edition_switches(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs/en-US").mkdir(parents=True)
            (root / "docs/GUIDE.md").write_text(
                "# Руководство\n\n**Английская редакция:** [English](en-US/GUIDE.md)\n",
                encoding="utf-8",
            )
            (root / "docs/en-US/GUIDE.md").write_text(
                "# Guide\n\n**Russian edition:** [Русская версия](../GUIDE.md)\n",
                encoding="utf-8",
            )
            check_project.check_document_language_routing(
                ["docs/GUIDE.md", "docs/en-US/GUIDE.md"],
                root,
            )
            self.assertEqual(check_project.ERRORS, [])

    def test_document_language_routing_rejects_cross_language_body_links(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs/en-US").mkdir(parents=True)
            (root / "docs/GUIDE.md").write_text(
                "# Руководство\n\nСм. [English edition](en-US/GUIDE.md).\n",
                encoding="utf-8",
            )
            (root / "docs/en-US/GUIDE.md").write_text(
                "# Guide\n\nSee [Russian edition](../GUIDE.md).\n",
                encoding="utf-8",
            )
            check_project.check_document_language_routing(
                ["docs/GUIDE.md", "docs/en-US/GUIDE.md"],
                root,
            )
            self.assertEqual(
                sum("document link crosses into the" in item for item in check_project.ERRORS),
                2,
                check_project.ERRORS,
            )

    def test_document_language_routing_requires_a_labelled_paired_target(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs/en-US").mkdir(parents=True)
            (root / "docs/GUIDE.md").write_text(
                "# Руководство\n\n**См. также:** [English](en-US/GUIDE.md)\n",
                encoding="utf-8",
            )
            (root / "docs/en-US/GUIDE.md").write_text(
                "# Guide\n\n**See also:** [Russian](../GUIDE.md)\n",
                encoding="utf-8",
            )
            check_project.check_document_language_routing(
                ["docs/GUIDE.md", "docs/en-US/GUIDE.md"],
                root,
            )
            self.assertEqual(
                sum("document link crosses into the" in item for item in check_project.ERRORS),
                2,
                check_project.ERRORS,
            )

    def test_matching_heading_structure(self) -> None:
        ru = "# Документ\n\n## 1. Назначение\n\nТекст.\n"
        en = "# Document\n\n## 1. Purpose\n\nText.\n"
        self.assertEqual(check_project.heading_signature(ru), check_project.heading_signature(en))

    def test_mismatched_heading_structure_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "ru.md").write_text("# A\n\n## B\n", encoding="utf-8")
            (root / "en.md").write_text("# A\n\n### B\n", encoding="utf-8")
            check_project.check_markdown(["ru.md", "en.md"], root, (("ru.md", "en.md"),))
            self.assertTrue(any("heading structure does not match" in item for item in check_project.ERRORS))

    def test_docs_markdown_pairs_are_discovered_automatically(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs/en-US").mkdir(parents=True)
            (root / "docs/NEW_GUIDE.md").write_text("# Новый документ\n\n## 1. Назначение\n", encoding="utf-8")
            (root / "docs/en-US/NEW_GUIDE.md").write_text("# New document\n\n## 1. Purpose\n", encoding="utf-8")
            check_project.check_markdown(
                ["docs/NEW_GUIDE.md", "docs/en-US/NEW_GUIDE.md"],
                root,
                (),
            )
            self.assertEqual(check_project.ERRORS, [])

    def test_missing_docs_translation_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs/NEW_GUIDE.md").write_text("# New guide\n", encoding="utf-8")
            check_project.check_markdown(["docs/NEW_GUIDE.md"], root, ())
            self.assertTrue(any("localization pair is incomplete" in item for item in check_project.ERRORS))

    def test_orphan_english_docs_translation_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs/en-US").mkdir(parents=True)
            (root / "docs/en-US/ORPHAN.md").write_text("# Orphan\n", encoding="utf-8")
            check_project.check_markdown(["docs/en-US/ORPHAN.md"], root, ())
            self.assertTrue(any("localization pair is incomplete" in item for item in check_project.ERRORS))

    def test_registered_localization_exception_is_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs/EXEMPT.md").write_text("# Exempt document\n", encoding="utf-8")
            with mock.patch.object(
                check_project,
                "LOCALIZATION_EXCEPTIONS",
                {"docs/EXEMPT.md": "A documented non-user-facing format transition."},
            ):
                check_project.check_markdown(["docs/EXEMPT.md"], root, ())
            self.assertEqual(check_project.ERRORS, [])

    def test_localization_exception_requires_a_rationale(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs/EXEMPT.md").write_text("# Exempt document\n", encoding="utf-8")
            with mock.patch.object(
                check_project,
                "LOCALIZATION_EXCEPTIONS",
                {"docs/EXEMPT.md": "   "},
            ):
                check_project.check_markdown(["docs/EXEMPT.md"], root, ())
            self.assertTrue(any("non-empty rationale" in item for item in check_project.ERRORS))
            self.assertTrue(any("localization pair is incomplete" in item for item in check_project.ERRORS))

    def test_stale_localization_exception_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            with mock.patch.object(
                check_project,
                "LOCALIZATION_EXCEPTIONS",
                {"docs/REMOVED.md": "No longer applicable."},
            ):
                check_project.check_markdown([], root, ())
            self.assertTrue(any("stale localization exception" in item for item in check_project.ERRORS))

    def test_readme_requires_language_switch_and_locale_correct_links(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs/en-US").mkdir(parents=True)
            (root / "docs/GUIDE.md").write_text("# Руководство\n", encoding="utf-8")
            (root / "docs/en-US/GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            (root / "README.md").write_text(
                '<p><a href="README.en-US.md">English</a></p>\n\n[Guide](docs/GUIDE.md)\n',
                encoding="utf-8",
            )
            (root / "README.en-US.md").write_text(
                '<p><a href="README.md">Русский</a></p>\n\n[Guide](docs/en-US/GUIDE.md)\n',
                encoding="utf-8",
            )
            check_project.check_markdown(
                [
                    "README.md", "README.en-US.md",
                    "docs/GUIDE.md", "docs/en-US/GUIDE.md",
                ],
                root,
                (),
            )
            self.assertEqual(check_project.ERRORS, [])

    def test_readme_rejects_cross_locale_document_links(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs/en-US").mkdir(parents=True)
            (root / "docs/GUIDE.md").write_text("# Руководство\n", encoding="utf-8")
            (root / "docs/en-US/GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            (root / "README.md").write_text(
                "[![English](https://example.org/badge.svg)](README.en-US.md)\n\n[Guide](docs/en-US/GUIDE.md)\n",
                encoding="utf-8",
            )
            check_project.check_markdown(
                ["README.md", "README.en-US.md", "docs/GUIDE.md", "docs/en-US/GUIDE.md"],
                root,
                (),
            )
            self.assertTrue(any("Russian landing page must link to Russian documentation" in item for item in check_project.ERRORS))

    def test_readme_routing_normalizes_relative_paths(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs/en-US").mkdir(parents=True)
            (root / "docs/GUIDE.md").write_text("# Руководство\n", encoding="utf-8")
            (root / "docs/en-US/GUIDE.md").write_text("# Guide\n", encoding="utf-8")
            (root / "README.md").write_text(
                "[![English](https://example.org/badge.svg)](./README.en-US.md)\n\n"
                "[Wrong edition](./docs/../docs/en-US/GUIDE.md)\n",
                encoding="utf-8",
            )
            (root / "README.en-US.md").write_text(
                "[![Русский](https://example.org/badge.svg)](./README.md)\n\n"
                "[Guide](./docs/en-US/GUIDE.md)\n",
                encoding="utf-8",
            )
            check_project.check_markdown(
                ["README.md", "README.en-US.md", "docs/GUIDE.md", "docs/en-US/GUIDE.md"],
                root,
                (),
            )
            routing_errors = [
                item for item in check_project.ERRORS
                if "landing page must link to" in item
            ]
            self.assertEqual(len(routing_errors), 1, check_project.ERRORS)
            self.assertIn("Russian landing page must link to Russian documentation", routing_errors[0])

    def test_missing_local_image_target_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "notes.md").write_text("![missing diagram](missing.png)\n", encoding="utf-8")
            check_project.check_markdown(["notes.md"], root, ())
            self.assertTrue(
                any("local link target does not exist" in item for item in check_project.ERRORS),
                check_project.ERRORS,
            )

    def test_missing_local_link_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs/readme.md").write_text("[missing](missing.md)\n", encoding="utf-8")
            check_project.check_markdown(["docs/readme.md"], root, ())
            self.assertTrue(any("local link target does not exist" in item for item in check_project.ERRORS))

    def test_link_cannot_escape_repository(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = parent / "repository"
            root.mkdir()
            (parent / "outside.md").write_text("outside", encoding="utf-8")
            (root / "README.md").write_text("[outside](../outside.md)\n", encoding="utf-8")
            check_project.check_markdown(["README.md"], root, ())
            self.assertTrue(any("local link escapes repository" in item for item in check_project.ERRORS))

    def test_heading_requires_preceding_blank_line(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "doc.md").write_text("Text\n## Heading\n", encoding="utf-8")
            check_project.check_markdown(["doc.md"], root, ())
            self.assertTrue(any("blank line required" in item for item in check_project.ERRORS))


class LicenseTests(unittest.TestCase):
    def setUp(self) -> None:
        check_project.ERRORS.clear()

    def test_license_hash_is_checked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            content = (
                b"GNU GENERAL PUBLIC LICENSE\n"
                b"Version 3, 29 June 2007\n"
                b"END OF TERMS AND CONDITIONS\n"
                b"How to Apply These Terms to Your New Programs\n"
            )
            (root / "LICENSE").write_bytes(content)
            digest = hashlib.sha256(content).hexdigest()
            with mock.patch.object(check_project, "LICENSE_SHA256", digest):
                check_project.check_license_text(root)
                self.assertEqual(check_project.ERRORS, [])
                (root / "LICENSE").write_bytes(content + b"changed")
                check_project.check_license_text(root)
                self.assertTrue(any("SHA-256 mismatch" in item for item in check_project.ERRORS))

    def test_license_symlink_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "target.txt").write_text("GNU GENERAL PUBLIC LICENSE", encoding="utf-8")
            (root / "LICENSE").symlink_to(root / "target.txt")
            check_project.check_license_text(root)
            self.assertTrue(any("symbolic links are not permitted" in item for item in check_project.ERRORS))


class AssetRegistryTests(unittest.TestCase):
    def setUp(self) -> None:
        check_project.ERRORS.clear()

    def make_root(self, root: Path, manifest: str, policy_extra: str = "") -> list[str]:
        manifest = manifest.replace("version = 1\n", "version = 3\n", 1)
        manifest = manifest.replace(
            "[[assets]]\n",
            "[[assets]]\n"
            'media_type = "vector-image"\n'
            'category = "icon"\n'
            'rights_holder = "Test Rights Holder"\n'
            'copyright = ["2026 Test Copyright"]\n'
            'created_or_obtained = "2026-12-07"\n',
        )
        (root / "LICENSE").write_text("GNU GENERAL PUBLIC LICENSE", encoding="utf-8")
        (root / "SPDX_POLICY.toml").write_text(
            "# SPDX-FileCopyrightText: 2026 Deatrid\n"
            "# SPDX-License-Identifier: GPL-3.0-only\n"
            'version = 1\nproject_license = "GPL-3.0-only"\n'
            'asset_manifest = "ASSET_PROVENANCE.toml"\n'
            '[files."LICENSE"]\nclassification = "license-text"\nreason = "unmodified license"\n'
            + policy_extra,
            encoding="utf-8",
        )
        (root / "ASSET_PROVENANCE.toml").write_text(
            "# SPDX-FileCopyrightText: 2026 Deatrid\n"
            "# SPDX-License-Identifier: GPL-3.0-only\n"
            + manifest,
            encoding="utf-8",
        )
        return ["LICENSE", "SPDX_POLICY.toml", "ASSET_PROVENANCE.toml"]

    def validate(self, root: Path, paths: list[str]) -> list[str]:
        check_project.ERRORS.clear()
        check_project.check_asset_registry(paths, root)
        return list(check_project.ERRORS)

    def test_empty_asset_register_is_valid(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = self.make_root(root, "version = 1\nassets = []\n")
            self.assertEqual(self.validate(root, paths), [])

    def test_media_file_outside_assets_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = self.make_root(root, "version = 1\nassets = []\n")
            (root / "outside.svg").write_text("<svg/>", encoding="utf-8")
            paths.append("outside.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("media files must be stored under assets/" in item for item in errors))

    def test_binary_media_file_outside_assets_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = self.make_root(root, "version = 1\nassets = []\n")
            (root / "outside.png").write_bytes(b"\x89PNG\r\n\x1a\n")
            paths.append("outside.png")
            errors = self.validate(root, paths)
            self.assertTrue(any("media files must be stored under assets/" in item for item in errors))

    def test_repository_page_illustration_layer_is_allowed_and_registered(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            relative = "repository-page/assets/banner/layers/01-atmosphere.svg"
            target = root / relative
            target.parent.mkdir(parents=True)
            target.write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "repository-banner-layer"\n'
                f'path = "{relative}"\n'
                'kind = "original"\ncreator = "Test"\n'
                'purpose = "A source layer for the repository banner."\n'
                'origin = "created-internally"\nstatus = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            registry = root / "ASSET_PROVENANCE.toml"
            registry.write_text(
                registry.read_text(encoding="utf-8").replace(
                    'category = "icon"', 'category = "illustration"',
                ),
                encoding="utf-8",
            )
            paths.append(relative)
            self.assertEqual(self.validate(root, paths), [])

    def test_repository_page_illustration_outside_banner_allowlist_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            relative = "repository-page/assets/banner/layers/unlisted.svg"
            target = root / relative
            target.parent.mkdir(parents=True)
            target.write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\\n[[assets]]\\n'
                'id = "unlisted-banner-layer"\\n'
                f'path = "{relative}"\\n'
                'kind = "original"\\ncreator = "Test"\\n'
                'purpose = "Unapproved repository-page media fixture."\\n'
                'origin = "created-internally"\\nstatus = "approved"\\n'
            )
            paths = self.make_root(root, manifest)
            registry = root / "ASSET_PROVENANCE.toml"
            registry.write_text(
                registry.read_text(encoding="utf-8").replace(
                    'category = "icon"', 'category = "illustration"',
                ),
                encoding="utf-8",
            )
            paths.append(relative)
            errors = self.validate(root, paths)
            self.assertTrue(any("asset path does not match category" in item for item in errors))

    def test_unregistered_asset_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/icon.svg").write_text("<svg/>", encoding="utf-8")
            paths = self.make_root(root, "version = 1\nassets = []\n")
            paths.append("assets/graphics/icons/icon.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("missing from ASSET_PROVENANCE.toml" in item for item in errors))

    def test_missing_asset_file_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = (
                'version = 1\n'
                '[[assets]]\n'
                'id = "example-icon"\n'
                'path = "assets/graphics/icons/icon.svg"\n'
                'kind = "original"\n'
                'creator = "Test Author"\n'
                'purpose = "Fixture asset."\n'
                'origin = "created-internally"\n'
                'status = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            errors = self.validate(root, paths)
            self.assertTrue(any("must exist in Git inventory" in item for item in errors))

    def test_duplicate_asset_id_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            for name in ("one.svg", "two.svg"):
                (root / "assets/graphics/icons" / name).write_text("<svg/>", encoding="utf-8")
            common = (
                'id = "same-id"\nkind = "original"\ncreator = "Test"\n'
                'purpose = "Fixture."\norigin = "created-internally"\nstatus = "approved"\n'
            )
            manifest = (
                'version = 1\n[[assets]]\n' + common + 'path = "assets/graphics/icons/one.svg"\n'
                '[[assets]]\n' + common + 'path = "assets/graphics/icons/two.svg"\n'
            )
            paths = self.make_root(root, manifest)
            paths.extend(["assets/graphics/icons/one.svg", "assets/graphics/icons/two.svg"])
            errors = self.validate(root, paths)
            self.assertTrue(any("unique lowercase identifier" in item for item in errors))

    def test_original_asset_requires_internal_origin(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/icon.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "icon"\npath = "assets/graphics/icons/icon.svg"\nkind = "original"\n'
                'creator = "Test"\npurpose = "Fixture."\n'
                'origin = "https://example.org/icon.svg"\nstatus = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            paths.append("assets/graphics/icons/icon.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("origin = created-internally" in item for item in errors))

    def test_third_party_asset_requires_exact_spdx_registration(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/vendor.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "vendor-icon"\npath = "assets/graphics/icons/vendor.svg"\nkind = "third-party"\n'
                'creator = "Vendor"\npurpose = "Fixture."\n'
                'origin = "https://example.org/vendor.svg"\nstatus = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            paths.append("assets/graphics/icons/vendor.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("requires an exact third-party entry" in item for item in errors))

    @unittest.skipUnless(
        importlib.util.find_spec("license_expression"),
        "pinned SPDX parser is not installed",
    )
    def test_third_party_source_must_match_spdx_policy(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/vendor.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "vendor-icon"\npath = "assets/graphics/icons/vendor.svg"\nkind = "third-party"\n'
                'creator = "Vendor"\npurpose = "Fixture."\n'
                'origin = "https://example.org/other.svg"\nstatus = "approved"\n'
            )
            extra = (
                '[files."assets/graphics/icons/vendor.svg"]\nclassification = "third-party"\n'
                'reason = "Fixture."\nsource = "https://example.org/vendor.svg"\n'
                'license = "MIT"\ncopyright = ["2024 Vendor"]\n'
            )
            paths = self.make_root(root, manifest, extra)
            paths.append("assets/graphics/icons/vendor.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("origin does not match" in item for item in errors))

    def test_unapproved_asset_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/icon.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "icon"\npath = "assets/graphics/icons/icon.svg"\nkind = "original"\n'
                'creator = "Test"\npurpose = "Fixture."\n'
                'origin = "created-internally"\nstatus = "pending"\n'
            )
            paths = self.make_root(root, manifest)
            paths.append("assets/graphics/icons/icon.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("only approved assets" in item for item in errors))

    def test_malformed_asset_entry_does_not_crash(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/item.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "invalid"\npath = "assets/graphics/icons/item.svg"\nkind = ["original"]\n'
                'creator = "Test"\npurpose = "Fixture."\n'
                'origin = "created-internally"\nstatus = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            paths.append("assets/graphics/icons/item.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("kind must be original or third-party" in item for item in errors))



    def test_media_date_must_be_a_valid_iso_date(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/icon.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "icon"\npath = "assets/graphics/icons/icon.svg"\n'
                'kind = "original"\ncreator = "Test"\n'
                'purpose = "Fixture."\norigin = "created-internally"\nstatus = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            registry = root / "ASSET_PROVENANCE.toml"
            registry.write_text(
                registry.read_text(encoding="utf-8").replace(
                    'created_or_obtained = "2026-12-07"',
                    'created_or_obtained = "2026-02-30"',
                ),
                encoding="utf-8",
            )
            paths.append("assets/graphics/icons/icon.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("created_or_obtained must be an ISO date" in item for item in errors))

    def test_missing_rights_holder_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/icon.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "icon"\npath = "assets/graphics/icons/icon.svg"\n'
                'kind = "original"\ncreator = "Test"\n'
                'purpose = "Fixture."\norigin = "created-internally"\nstatus = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            registry = root / "ASSET_PROVENANCE.toml"
            registry.write_text(
                registry.read_text(encoding="utf-8").replace(
                    'rights_holder = "Test Rights Holder"\n', "",
                ),
                encoding="utf-8",
            )
            paths.append("assets/graphics/icons/icon.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("required fields or allowed fields" in item for item in errors))

    def test_media_type_must_match_category(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/icon.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "icon"\npath = "assets/graphics/icons/icon.svg"\n'
                'kind = "original"\ncreator = "Test"\n'
                'purpose = "Fixture."\norigin = "created-internally"\nstatus = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            registry = root / "ASSET_PROVENANCE.toml"
            registry.write_text(
                registry.read_text(encoding="utf-8").replace(
                    'media_type = "vector-image"',
                    'media_type = "audio"',
                ),
                encoding="utf-8",
            )
            paths.append("assets/graphics/icons/icon.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("media_type is incompatible with category" in item for item in errors))

    def test_media_category_must_match_directory(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/icon.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "icon"\npath = "assets/graphics/icons/icon.svg"\n'
                'kind = "original"\ncreator = "Test"\n'
                'purpose = "Fixture."\norigin = "created-internally"\nstatus = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            registry = root / "ASSET_PROVENANCE.toml"
            registry.write_text(
                registry.read_text(encoding="utf-8").replace(
                    'category = "icon"',
                    'category = "texture"',
                ).replace(
                    'media_type = "vector-image"',
                    'media_type = "raster-image"',
                ),
                encoding="utf-8",
            )
            paths.append("assets/graphics/icons/icon.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("asset path does not match category" in item for item in errors))


    def test_third_party_copyright_must_match_spdx_policy(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / "assets/graphics/icons/vendor.svg").write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "vendor-icon"\npath = "assets/graphics/icons/vendor.svg"\n'
                'kind = "third-party"\ncreator = "Vendor"\n'
                'purpose = "Fixture."\norigin = "https://example.org/vendor.svg"\n'
                'status = "approved"\n'
            )
            extra = (
                '[files."assets/graphics/icons/vendor.svg"]\nclassification = "third-party"\n'
                'reason = "Fixture."\nsource = "https://example.org/vendor.svg"\n'
                'license = "MIT"\ncopyright = ["2024 Vendor"]\n'
            )
            paths = self.make_root(root, manifest, extra)
            paths.append("assets/graphics/icons/vendor.svg")
            errors = self.validate(root, paths)
            self.assertTrue(any("copyright notices do not match SPDX_POLICY.toml" in item for item in errors))

    @unittest.skipUnless(
        importlib.util.find_spec("license_expression"),
        "pinned SPDX parser is not installed",
    )
    def test_original_asset_copyright_must_match_spdx_header(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            asset_path = "assets/graphics/icons/icon.svg"
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / asset_path).write_text(
                "<!--\n"
                "SPDX-FileCopyrightText: 2026 Different Copyright\n"
                "SPDX-License-Identifier: GPL-3.0-only\n"
                "-->\n<svg/>\n",
                encoding="utf-8",
            )
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "icon"\npath = "assets/graphics/icons/icon.svg"\n'
                'kind = "original"\ncreator = "Test"\n'
                'purpose = "Fixture."\norigin = "created-internally"\n'
                'status = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            paths.append(asset_path)
            check_project.ERRORS.clear()
            check_project.check_spdx(paths, root)
            self.assertTrue(any("does not match ASSET_PROVENANCE.toml" in item for item in check_project.ERRORS))


    def test_empty_copyright_notice_list_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets/graphics/icons").mkdir(parents=True)
            asset_path = "assets/graphics/icons/icon.svg"
            (root / asset_path).write_text("<svg/>", encoding="utf-8")
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "icon"\npath = "assets/graphics/icons/icon.svg"\n'
                'kind = "original"\ncreator = "Test"\n'
                'purpose = "Fixture."\norigin = "created-internally"\n'
                'status = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            registry = root / "ASSET_PROVENANCE.toml"
            registry.write_text(
                registry.read_text(encoding="utf-8").replace(
                    'copyright = ["2026 Test Copyright"]',
                    'copyright = []',
                ),
                encoding="utf-8",
            )
            paths.append(asset_path)
            errors = self.validate(root, paths)
            self.assertTrue(any("copyright must be a non-empty list" in item for item in errors))

    @unittest.skipUnless(
        importlib.util.find_spec("license_expression"),
        "pinned SPDX parser is not installed",
    )
    def test_original_asset_with_matching_copyright_passes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            asset_path = "assets/graphics/icons/icon.svg"
            (root / "assets/graphics/icons").mkdir(parents=True)
            (root / asset_path).write_text(
                "<!--\n"
                "SPDX-FileCopyrightText: 2026 Test Copyright\n"
                "SPDX-License-Identifier: GPL-3.0-only\n"
                "-->\n<svg/>\n",
                encoding="utf-8",
            )
            manifest = (
                'version = 1\n[[assets]]\n'
                'id = "icon"\npath = "assets/graphics/icons/icon.svg"\n'
                'kind = "original"\ncreator = "Test"\n'
                'purpose = "Fixture."\norigin = "created-internally"\n'
                'status = "approved"\n'
            )
            paths = self.make_root(root, manifest)
            paths.append(asset_path)
            check_project.ERRORS.clear()
            check_project.check_spdx(paths, root)
            check_project.check_asset_registry(paths, root)
            self.assertEqual(check_project.ERRORS, [])



if __name__ == "__main__":
    unittest.main()
