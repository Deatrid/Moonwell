# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Regression tests for the original Moonwell repository README banner."""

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
        self.assertIn("moonlit", record["purpose"].lower())
        self.assertTrue(ASSET.is_file())

    def test_svg_has_the_new_moonlit_scene_and_no_external_content(self) -> None:
        source = ASSET.read_text(encoding="utf-8")
        root = ET.fromstring(source)
        self.assertEqual(root.tag, f"{SVG_NAMESPACE}svg")
        self.assertEqual(root.attrib.get("width"), "1200")
        self.assertEqual(root.attrib.get("height"), "400")
        self.assertEqual(root.attrib.get("viewBox"), "0 0 1200 400")

        by_id = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        self.assertEqual("".join(by_id["wordmark"].itertext()).strip(), "Moonwell")
        self.assertEqual(len(list(by_id["moon"])), 1)
        self.assertTrue(any(element.tag == f"{SVG_NAMESPACE}path" for element in by_id["tree"].iter()))
        self.assertTrue(any(element.tag == f"{SVG_NAMESPACE}path" for element in by_id["well"].iter()))
        self.assertEqual(by_id["well-supports"].tag, f"{SVG_NAMESPACE}g")
        self.assertIn("garden-path", by_id)
        self.assertIn("clear path", "".join(root.itertext()).lower())

        text_nodes = [element for element in root.iter() if element.tag == f"{SVG_NAMESPACE}text"]
        self.assertEqual(len(text_nodes), 1)
        self.assertIn("serif", text_nodes[0].attrib.get("font-family", "").lower())
        self.assertIn("moonlit", "".join(root.itertext()).lower())
        self.assertIn("#111b2c", source)
        self.assertIn("#e2e5d8", source)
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

    def test_both_readmes_use_the_local_banner_and_language_links_below_it(self) -> None:
        expected_phrases = ("лунный", "moonlit")
        for readme in READMES:
            parser = ImageSourceParser()
            parser.feed(readme.read_text(encoding="utf-8"))
            matches = [item for item in parser.images if item.get("src") == ASSET_PATH]
            self.assertEqual(len(matches), 1, readme.name)
            alt = matches[0].get("alt") or ""
            self.assertIn("Moonwell", alt, readme.name)
            self.assertTrue(any(phrase in alt.lower() for phrase in expected_phrases), readme.name)

            source = readme.read_text(encoding="utf-8")
            self.assertLess(source.index(ASSET_PATH), source.index("[Русский]"), readme.name)
            self.assertNotIn("# Moonwell", source, readme.name)

    def test_media_gallery_labels_the_moonlit_banner_as_decorative_artwork(self) -> None:
        parser = ImageSourceParser()
        parser.feed(GALLERY.read_text(encoding="utf-8"))
        matches = [
            item for item in parser.images
            if (item.get("src") or "").endswith("moonwell-repository-banner.svg")
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].get("alt"), "")
        self.assertEqual(matches[0].get("aria-hidden"), "true")
        self.assertIn("лунный сад", GALLERY.read_text(encoding="utf-8").lower())


