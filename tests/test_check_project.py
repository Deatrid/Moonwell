#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Tests for Moonwell repository validation helpers."""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_project


class HeaderTests(unittest.TestCase):
    def setUp(self) -> None:
        self.errors: list[str] = []

    def test_hash_header_after_shebang(self) -> None:
        content = "#!/usr/bin/env python3\n# SPDX-FileCopyrightText: 2026 Deatrid\n# SPDX-License-Identifier: GPL-3.0-only\n"
        header = check_project.leading_header(content, "hash")
        self.assertIsNotNone(header)
        tags = check_project.parse_spdx_tags(header or "", "script.py", self.errors)
        self.assertEqual(tags["License-Identifier"], ["GPL-3.0-only"])
        self.assertEqual(self.errors, [])

    def test_html_header(self) -> None:
        content = "<!--\nSPDX-FileCopyrightText: 2026 Deatrid\nSPDX-License-Identifier: GPL-3.0-only\n-->\n# Title\n"
        header = check_project.leading_header(content, "html")
        self.assertIsNotNone(header)
        tags = check_project.parse_spdx_tags(header or "", "page.md", self.errors)
        self.assertEqual(tags["FileCopyrightText"], ["2026 Deatrid"])
        self.assertEqual(self.errors, [])

    def test_c_block_header(self) -> None:
        content = "/*\n * SPDX-FileCopyrightText: 2026 Deatrid\n * SPDX-License-Identifier: GPL-3.0-only\n */\nconst value = 1;\n"
        header = check_project.leading_header(content, "c")
        self.assertIsNotNone(header)
        tags = check_project.parse_spdx_tags(header or "", "app.js", self.errors)
        self.assertEqual(tags["License-Identifier"], ["GPL-3.0-only"])
        self.assertEqual(self.errors, [])

    def test_header_after_code_is_rejected(self) -> None:
        content = "print('hello')\n# SPDX-FileCopyrightText: 2026 Deatrid\n# SPDX-License-Identifier: GPL-3.0-only\n"
        self.assertIsNone(check_project.leading_header(content, "hash"))

    def test_missing_and_duplicate_license_tags_fail(self) -> None:
        header = "SPDX-FileCopyrightText: 2026 Deatrid\nSPDX-License-Identifier: GPL-3.0-only\nSPDX-License-Identifier: MIT"
        check_project.parse_spdx_tags(header, "item.py", self.errors)
        self.assertTrue(any("exactly one SPDX-License-Identifier" in item for item in self.errors))

    def test_unknown_spdx_tag_fails(self) -> None:
        header = "SPDX-FileCopyrightText: 2026 Deatrid\nSPDX-License-Identifier: GPL-3.0-only\nSPDX-Unknown: value"
        check_project.parse_spdx_tags(header, "item.py", self.errors)
        self.assertTrue(any("unsupported SPDX tag" in item for item in self.errors))


class MarkdownTests(unittest.TestCase):
    def test_heading_signature_ignores_fenced_examples(self) -> None:
        ru = "# Заголовок\n\n## 1. Раздел\n\n```md\n## 99. Пример\n```\n"
        en = "# Title\n\n## 1. Section\n\n```md\n## 99. Example\n```\n"
        self.assertEqual(check_project.heading_signature(ru), check_project.heading_signature(en))

    def test_heading_signature_detects_number_mismatch(self) -> None:
        ru = "# Title\n\n## 1. One\n"
        en = "# Title\n\n## 2. One\n"
        self.assertNotEqual(check_project.heading_signature(ru), check_project.heading_signature(en))


class PathAndInventoryTests(unittest.TestCase):
    def test_safe_relative_path(self) -> None:
        self.assertTrue(check_project.safe_relative_path("docs/guide.md"))
        self.assertFalse(check_project.safe_relative_path("../outside.md"))
        self.assertFalse(check_project.safe_relative_path("/absolute.md"))
        self.assertFalse(check_project.safe_relative_path("docs\\guide.md"))

    def test_git_inventory_is_nul_delimited(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(["git", "init", "--quiet", str(root)], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.email", "test@example.invalid"], check=True)
            subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True)
            (root / "file with spaces.txt").write_text("content", encoding="utf-8")
            subprocess.run(["git", "-C", str(root), "add", "file with spaces.txt"], check=True)
            subprocess.run(["git", "-C", str(root), "commit", "--quiet", "-m", "fixture"], check=True)
            (root / "untracked file.txt").write_text("content", encoding="utf-8")
            found = check_project.inventory(root)
            self.assertIn("file with spaces.txt", found)
            self.assertIn("untracked file.txt", found)


class AssetTests(unittest.TestCase):
    def test_unregistered_asset_is_not_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets").mkdir()
            (root / "assets" / "icon.svg").write_text("<svg/>", encoding="utf-8")
            errors: list[str] = []
            registry = root / "ASSET_PROVENANCE.toml"
            registry.write_text("version = 1\nassets = []\n", encoding="utf-8")
            paths = {"assets/icon.svg"}
            result = check_project.load_asset_registry(root, paths, errors)
            self.assertEqual(result, {})
            self.assertTrue(any("missing from ASSET_PROVENANCE.toml" in item for item in errors))

    def test_malformed_asset_entry_is_reported_without_crashing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets").mkdir()
            (root / "assets" / "item.svg").write_text("<svg/>", encoding="utf-8")
            (root / "ASSET_PROVENANCE.toml").write_text(
                'version = 1\\n'
                '[[assets]]\\n'
                'id = "fixture"\\n'
                'path = "assets/item.svg"\\n'
                'kind = ["original"]\\n'
                'creator = "Test"\\n'
                'source = "created-internally"\\n'
                'license = "GPL-3.0-only"\\n'
                'status = "approved"\\n'
                'copyright = "not-an-array"\\n',
                encoding="utf-8",
            )
            errors: list[str] = []
            check_project.load_asset_registry(root, {"assets/item.svg"}, errors)
            self.assertTrue(any("kind must be original or third-party" in item for item in errors))
            self.assertTrue(any("copyright must be a non-empty string array" in item for item in errors))

    def test_license_file_symlink_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "source.txt").write_text("GNU GENERAL PUBLIC LICENSE", encoding="utf-8")
            (root / "LICENSE").symlink_to(root / "source.txt")
            errors: list[str] = []
            check_project.check_license(root, "0" * 64, errors)
            self.assertTrue(any("regular non-symlink file" in item for item in errors))


class SPDXExpressionTests(unittest.TestCase):
    @unittest.skipUnless(importlib.util.find_spec("license_expression"), "SPDX parser is not installed")
    def test_project_license_expression_is_valid(self) -> None:
        errors: list[str] = []
        check_project.validate_license_expression("GPL-3.0-only", "fixture", errors)
        self.assertEqual(errors, [])

    @unittest.skipUnless(importlib.util.find_spec("license_expression"), "SPDX parser is not installed")
    def test_unknown_license_expression_is_rejected(self) -> None:
        errors: list[str] = []
        check_project.validate_license_expression("Moonwell-Unknown-License", "fixture", errors)
        self.assertTrue(any("invalid SPDX License Expression" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
