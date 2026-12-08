#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Regression tests for Moonwell's original SVG icon set and local previews."""

from __future__ import annotations

import tomllib
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
ASSET_ROOT = ROOT / "assets" / "graphics" / "icons"
REGISTRY = ROOT / "ASSET_PROVENANCE.toml"
OVERVIEW = ROOT / "examples" / "overview" / "index.html"
GALLERY = ROOT / "examples" / "media" / "index.html"
EXPECTED_ICONS = {
    "overview", "settings", "library", "workspace", "dialogs", "activity",
    "tasks", "add", "check", "search", "filter", "info", "warning", "clock",
    "calendar", "chevron-right",
}
SVG_NAMESPACE = "{http://www.w3.org/2000/svg}"


class ImageSourceParser(HTMLParser):
    """Collect image sources from a static HTML page."""

    def __init__(self) -> None:
        super().__init__()
        self.sources: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "img":
            values = dict(attrs)
            if values.get("src"):
                self.sources.append(values["src"] or "")


class MediaAssetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.records = tomllib.loads(REGISTRY.read_text(encoding="utf-8"))["assets"]

    def test_registry_contains_exact_first_edition_icon_set(self) -> None:
        icon_records = [record for record in self.records if record["category"] == "icon"]
        registered = {Path(record["path"]).stem for record in icon_records}
        self.assertEqual(len(icon_records), len(EXPECTED_ICONS))
        self.assertEqual(registered, EXPECTED_ICONS)
        self.assertEqual(len({record["id"] for record in icon_records}), len(EXPECTED_ICONS))
        self.assertEqual(
            {record["path"] for record in icon_records},
            {f"assets/graphics/icons/{name}.svg" for name in EXPECTED_ICONS},
        )

    def test_icon_directory_matches_the_registry(self) -> None:
        actual = {path.name for path in ASSET_ROOT.glob("*.svg")}
        expected = {f"{name}.svg" for name in EXPECTED_ICONS}
        self.assertEqual(actual, expected)
        for record in self.records:
            path = ROOT / record["path"]
            self.assertTrue(path.is_file(), f"Missing registered asset: {record['path']}")

    def test_icons_follow_the_shared_svg_contract(self) -> None:
        for name in sorted(EXPECTED_ICONS):
            path = ASSET_ROOT / f"{name}.svg"
            source = path.read_text(encoding="utf-8")
            with self.subTest(icon=name):
                root = ET.fromstring(source)
                self.assertEqual(root.tag, f"{SVG_NAMESPACE}svg")
                self.assertEqual(root.attrib.get("width"), "24")
                self.assertEqual(root.attrib.get("height"), "24")
                self.assertEqual(root.attrib.get("viewBox"), "0 0 24 24")
                self.assertEqual(root.attrib.get("fill"), "none")
                self.assertEqual(root.attrib.get("stroke"), "currentColor")
                self.assertEqual(root.attrib.get("stroke-width"), "1.75")
                self.assertEqual(root.attrib.get("stroke-linecap"), "round")
                self.assertEqual(root.attrib.get("stroke-linejoin"), "round")
                self.assertIn("SPDX-FileCopyrightText: 2026 Deatrid", source)
                self.assertIn("SPDX-License-Identifier: GPL-3.0-only", source)

    def test_icons_contain_no_external_or_active_content(self) -> None:
        forbidden_elements = {
            f"{SVG_NAMESPACE}script",
            f"{SVG_NAMESPACE}foreignObject",
            f"{SVG_NAMESPACE}image",
            f"{SVG_NAMESPACE}use",
        }
        for path in sorted(ASSET_ROOT.glob("*.svg")):
            root = ET.fromstring(path.read_text(encoding="utf-8"))
            with self.subTest(icon=path.name):
                for element in root.iter():
                    self.assertNotIn(element.tag, forbidden_elements)
                    for attribute, value in element.attrib.items():
                        self.assertNotIn(attribute.lower(), {"href", "filter", "mask"})
                        self.assertNotIn("url(", value.lower())

    def test_icon_sources_are_distinct(self) -> None:
        contents = [path.read_bytes() for path in ASSET_ROOT.glob("*.svg")]
        self.assertEqual(len(contents), len(set(contents)), "Duplicate SVG assets found")

    def test_overview_and_gallery_use_only_local_registered_media(self) -> None:
        registered = {record["path"] for record in self.records}
        registered_icons = {
            record["path"] for record in self.records if record["category"] == "icon"
        }
        for page in (OVERVIEW, GALLERY):
            parser = ImageSourceParser()
            parser.feed(page.read_text(encoding="utf-8"))
            parser.close()
            self.assertTrue(parser.sources, f"No media resources found in {page}")
            for source in parser.sources:
                parsed = urlsplit(source)
                self.assertFalse(parsed.scheme or parsed.netloc, f"External resource: {source}")
                resolved = (page.parent / parsed.path).resolve()
                self.assertTrue(resolved.is_relative_to(ROOT.resolve()), f"Path escapes repository: {source}")
                self.assertTrue(resolved.is_file(), f"Missing image resource: {source}")
                relative = resolved.relative_to(ROOT.resolve()).as_posix()
                self.assertIn(relative, registered, f"Unregistered media referenced: {source}")

        gallery_parser = ImageSourceParser()
        gallery_parser.feed(GALLERY.read_text(encoding="utf-8"))
        gallery_parser.close()
        gallery_icons = {
            (GALLERY.parent / urlsplit(source).path).resolve().relative_to(ROOT.resolve()).as_posix()
            for source in gallery_parser.sources
            if "/icons/" in urlsplit(source).path
        }
        self.assertEqual(gallery_icons, registered_icons)


if __name__ == "__main__":
    unittest.main()
