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

    def test_svg_has_a_detailed_moonlit_scene_and_no_external_content(self) -> None:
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
        self.assertEqual(root.find(f"{SVG_NAMESPACE}title").text, "Moonwell")
        self.assertIn("stone archway", root.find(f"{SVG_NAMESPACE}desc").text.lower())
        self.assertEqual("".join(by_id["wordmark"].itertext()).strip(), "Moonwell")
        self.assertEqual(len(list(by_id["wordmark"])), 1)
        self.assertIn("moon", by_id)
        self.assertIn("stars", by_id)
        self.assertIn("shooting-stars", by_id)
        shooting_star_elements = list(by_id["shooting-stars"])
        self.assertEqual(sum(element.tag == f"{SVG_NAMESPACE}path" for element in shooting_star_elements), 1)
        self.assertEqual(sum(element.tag == f"{SVG_NAMESPACE}circle" for element in shooting_star_elements), 1)
        self.assertIn("distant-hills", by_id)
        self.assertIn("middle-hills", by_id)
        self.assertIn("ancient-forest", by_id)
        self.assertIn("spring-water", by_id)
        self.assertIn("far-bank", by_id)
        self.assertIn("stone-archway", by_id)
        self.assertIn("V348Q1153 340 1101 348", source)
        self.assertIn("id=\"foreground-rocks\"", source)
        self.assertIn("moonwell-reflection", by_id)
        arch_source = ET.tostring(by_id["stone-archway"], encoding="unicode")
        self.assertIn("A66 66 0 0 1 856 260", arch_source)
        self.assertIn("Radial joints", source)
        self.assertNotIn("archside-stones", by_id)
        self.assertIn("foreground-rocks", by_id)
        self.assertIn("near-bank", by_id)
        self.assertNotIn("well", by_id)
        self.assertNotIn("garden-path", by_id)

        text_nodes = [element for element in root.iter() if element.tag == f"{SVG_NAMESPACE}text"]
        self.assertEqual(len(text_nodes), 1)
        title = text_nodes[0]
        self.assertEqual(title.text, "Moonwell")
        self.assertEqual(title.attrib.get("font-size"), "86")
        self.assertIn("serif", title.attrib.get("font-family", "").lower())
        self.assertEqual(title.attrib.get("paint-order"), "stroke fill")
        self.assertGreater(float(title.attrib.get("stroke-width", "0")), 2)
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
        for readme in READMES:
            parser = ImageSourceParser()
            parser.feed(readme.read_text(encoding="utf-8"))
            matches = [item for item in parser.images if item.get("src") == ASSET_PATH]
            self.assertEqual(len(matches), 1, readme.name)
            alt = matches[0].get("alt") or ""
            self.assertIn("Moonwell", alt, readme.name)

            source = readme.read_text(encoding="utf-8")
            self.assertLess(source.index(ASSET_PATH), source.index("[Русский]"), readme.name)
            self.assertNotIn("# Moonwell", source, readme.name)

    def test_media_gallery_labels_the_banner_as_decorative_artwork(self) -> None:
        parser = ImageSourceParser()
        parser.feed(GALLERY.read_text(encoding="utf-8"))
        matches = [
            item for item in parser.images
            if (item.get("src") or "").endswith("moonwell-repository-banner.svg")
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].get("alt"), "")
        self.assertEqual(matches[0].get("aria-hidden"), "true")
        self.assertIn("каменная арка", GALLERY.read_text(encoding="utf-8").lower())
