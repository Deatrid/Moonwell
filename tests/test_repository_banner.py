# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Regression tests for the original repository README banner."""

from __future__ import annotations

import tomllib
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSET_PATH = "assets/graphics/illustrations/moonwell-repository-banner.svg"
ASSET = ROOT / ASSET_PATH
REGISTRY = ROOT / "ASSET_PROVENANCE.toml"
READMES = (ROOT / "README.md", ROOT / "README.en-US.md")
GALLERY = ROOT / "examples" / "media" / "index.html"
SVG_NAMESPACE = "{http://www.w3.org/2000/svg}"


class ImageSourceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.images: list[dict[str, str | None]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "img":
            self.images.append(dict(attrs))


class RepositoryBannerTests(unittest.TestCase):
    def test_banner_has_an_approved_provenance_record(self) -> None:
        registry = tomllib.loads(REGISTRY.read_text(encoding="utf-8"))
        matches = [item for item in registry["assets"] if item["path"] == ASSET_PATH]
        self.assertEqual(len(matches), 1)
        record = matches[0]
        self.assertEqual(record["id"], "moonwell-illustration-repository-banner")
        self.assertEqual(record["kind"], "original")
        self.assertEqual(record["media_type"], "vector-image")
        self.assertEqual(record["category"], "illustration")
        self.assertEqual(record["origin"], "created-internally")
        self.assertEqual(record["status"], "approved")
        self.assertEqual(record["copyright"], ["2026 Deatrid"])
        self.assertTrue(ASSET.is_file())

    def test_svg_is_self_contained_and_carries_spdx_notices(self) -> None:
        source = ASSET.read_text(encoding="utf-8")
        root = ET.fromstring(source)
        self.assertEqual(root.tag, f"{SVG_NAMESPACE}svg")
        self.assertEqual(root.attrib.get("width"), "1200")
        self.assertEqual(root.attrib.get("height"), "400")
        self.assertEqual(root.attrib.get("viewBox"), "0 0 1200 400")
        wordmarks = [
            element for element in root.iter()
            if element.attrib.get("id") == "wordmark"
        ]
        self.assertEqual(len(wordmarks), 1)
        self.assertEqual(len(list(wordmarks[0])), 8)
        self.assertTrue(all(
            element.tag == f"{SVG_NAMESPACE}path"
            and element.attrib.get("fill") == "#344b3d"
            for element in wordmarks[0]
        ))
        self.assertFalse(any(
            element.tag == f"{SVG_NAMESPACE}text"
            for element in root.iter()
        ))
        vessels = [
            element for element in root.iter()
            if element.attrib.get("id") == "vessel-group"
        ]
        self.assertEqual(len(vessels), 1)
        self.assertEqual(vessels[0].attrib.get("transform"), "translate(-28 0)")
        leaves = [
            element for element in root.iter()
            if element.attrib.get("id") == "vessel-leaves"
        ]
        self.assertEqual(len(leaves), 1)
        self.assertEqual(len(list(leaves[0])), 5)
        self.assertTrue(all(
            element.tag == f"{SVG_NAMESPACE}path"
            and element.attrib.get("d", "").rstrip().endswith("Z")
            for element in leaves[0]
        ))
        self.assertIn("SPDX-FileCopyrightText: 2026 Deatrid", source)
        self.assertIn("SPDX-License-Identifier: GPL-3.0-only", source)
        forbidden_attributes = {"href", "filter", "mask", "clip-path"}
        forbidden_elements = {"script", "foreignObject", "image", "use", "animate", "animateMotion", "animateTransform"}
        for element in root.iter():
            self.assertNotIn(element.tag.rsplit("}", 1)[-1], forbidden_elements)
            for attribute, value in element.attrib.items():
                attribute_name = attribute.lower()
                self.assertNotIn(attribute_name, forbidden_attributes)
                if attribute_name != "xmlns":
                    normalized = value.lower().replace("'", "").replace('"', "").replace(" ", "")
                    self.assertNotIn("url(http://", normalized)
                    self.assertNotIn("url(https://", normalized)
                    self.assertFalse(value.strip().startswith(("http://", "https://")))

    def test_both_readmes_use_the_local_banner_with_accessible_alt_text(self) -> None:
        for readme in READMES:
            parser = ImageSourceParser()
            parser.feed(readme.read_text(encoding="utf-8"))
            matches = [item for item in parser.images if item.get("src") == ASSET_PATH]
            self.assertEqual(len(matches), 1, readme.name)
            self.assertIn("Moonwell", matches[0].get("alt") or "", readme.name)
            self.assertTrue(ASSET.is_file())
            source = readme.read_text(encoding="utf-8")
            self.assertLess(source.index(ASSET_PATH), source.index("[Русский]"), readme.name)
            self.assertNotIn("# Moonwell", source, readme.name)

    def test_media_gallery_displays_the_local_banner_as_decorative_artwork(self) -> None:
        parser = ImageSourceParser()
        parser.feed(GALLERY.read_text(encoding="utf-8"))
        matches = [
            item for item in parser.images
            if (item.get("src") or "").endswith("moonwell-repository-banner.svg")
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].get("alt"), "")
        self.assertEqual(matches[0].get("aria-hidden"), "true")


if __name__ == "__main__":
    unittest.main()
