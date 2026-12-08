#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Regression tests for the first original Moonwell vector illustration."""

from __future__ import annotations

import tomllib
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
ASSET = ROOT / "assets" / "graphics" / "illustrations" / "overview-welcome.svg"
REGISTRY = ROOT / "ASSET_PROVENANCE.toml"
OVERVIEW = ROOT / "examples" / "overview" / "index.html"
GALLERY = ROOT / "examples" / "media" / "index.html"
SVG_NAMESPACE = "{http://www.w3.org/2000/svg}"
ASSET_PATH = "assets/graphics/illustrations/overview-welcome.svg"


class ImageParser(HTMLParser):
    """Collect image source and accessibility attributes."""

    def __init__(self) -> None:
        super().__init__()
        self.images: list[dict[str, str | None]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "img":
            self.images.append(dict(attrs))


class IllustrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.records = tomllib.loads(REGISTRY.read_text(encoding="utf-8"))["assets"]

    def test_illustration_has_one_approved_provenance_record(self) -> None:
        matches = [record for record in self.records if record["path"] == ASSET_PATH]
        self.assertEqual(len(matches), 1)
        record = matches[0]
        self.assertEqual(record["id"], "moonwell-illustration-overview-welcome")
        self.assertEqual(record["kind"], "original")
        self.assertEqual(record["media_type"], "vector-image")
        self.assertEqual(record["category"], "illustration")
        self.assertEqual(record["origin"], "created-internally")
        self.assertEqual(record["status"], "approved")
        self.assertEqual(record["copyright"], ["2026 Deatrid"])
        self.assertTrue(ASSET.is_file())

    def test_svg_structure_and_viewbox(self) -> None:
        source = ASSET.read_text(encoding="utf-8")
        root = ET.fromstring(source)
        self.assertEqual(root.tag, f"{SVG_NAMESPACE}svg")
        self.assertEqual(root.attrib.get("width"), "400")
        self.assertEqual(root.attrib.get("height"), "240")
        self.assertEqual(root.attrib.get("viewBox"), "0 0 400 240")
        self.assertEqual(root.attrib.get("aria-hidden"), "true")
        self.assertEqual(root.attrib.get("focusable"), "false")
        self.assertIn("SPDX-FileCopyrightText: 2026 Deatrid", source)
        self.assertIn("SPDX-License-Identifier: GPL-3.0-only", source)

    def test_svg_has_no_external_or_active_content(self) -> None:
        forbidden = {
            "script", "foreignObject", "image", "use", "text", "style",
            "animate", "animateMotion", "animateTransform", "set",
        }
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        for element in root.iter():
            local_name = element.tag.rsplit("}", 1)[-1]
            self.assertNotIn(local_name, forbidden)
            for attribute, value in element.attrib.items():
                self.assertNotIn(
                    attribute.lower(),
                    {"href", "filter", "mask", "clip-path", "style"},
                )
                self.assertNotIn("url(", value.lower())

    def test_landscape_has_distinct_compositional_layers(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        ordered_ids = [
            element.attrib["id"]
            for element in root.iter()
            if "id" in element.attrib
        ]
        required = (
            "background-ridge",
            "middle-ground",
            "foreground-ground",
            "well-path",
            "tree-trunk",
            "tree-crown",
            "well-draw-frame",
            "well-masonry",
            "well-rope",
            "well-bucket",
            "moon-crescent",
        )
        for asset_id in required:
            self.assertIn(asset_id, ordered_ids)

        positions = [ordered_ids.index(asset_id) for asset_id in required]
        self.assertEqual(positions, sorted(positions))
        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        path_ids = (
            "background-ridge",
            "middle-ground",
            "foreground-ground",
            "well-path",
            "tree-trunk",
            "tree-crown",
            "well-rope",
            "well-bucket",
            "moon-crescent",
        )
        for asset_id in path_ids:
            self.assertEqual(elements[asset_id].tag, f"{SVG_NAMESPACE}path")
        self.assertEqual(elements["well-draw-frame"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(elements["well-masonry"].tag, f"{SVG_NAMESPACE}g")

    def test_real_world_anchors_have_explicit_structure(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        elements = {element.attrib["id"]: element for element in root.iter() if "id" in element.attrib}

        self.assertIn("tree-crown", elements)
        self.assertIn("tree-trunk", elements)
        self.assertIn("well-draw-frame", elements)
        self.assertIn("well-masonry", elements)
        self.assertIn("well-rope", elements)
        self.assertIn("well-bucket", elements)
        self.assertIn("well-outer-coping", elements)
        self.assertIn("well-opening", elements)
        self.assertIn("well-opening-front-edge", elements)
        self.assertIn("moon-crescent", elements)

        # The near coping edge must be painted after the rope and bucket.
        layer_order = [
            element.attrib.get("id")
            for element in root.iter()
            if element.attrib.get("id") in {
                "well-outer-coping",
                "well-opening",
                "well-rope",
                "well-bucket",
                "well-opening-front-edge",
            }
        ]
        self.assertEqual(
            layer_order,
            [
                "well-outer-coping",
                "well-opening",
                "well-rope",
                "well-bucket",
                "well-opening-front-edge",
            ],
        )

        crescent = elements["moon-crescent"].attrib.get("d", "")
        self.assertEqual(crescent.count("A"), 2)
        self.assertTrue(crescent.endswith("Z"))
        self.assertIn("A25 25 0 1 0", crescent)
        self.assertIn("A23.5 23.5 0 0 1", crescent)

        draw_frame = elements["well-draw-frame"]
        masonry = elements["well-masonry"]
        self.assertEqual(sum(1 for child in draw_frame if child.tag.endswith("path")), 3)
        self.assertEqual(sum(1 for child in masonry if child.tag.endswith("path")), 12)

    def test_overview_and_gallery_use_the_local_decorative_illustration(self) -> None:
        for page in (OVERVIEW, GALLERY):
            parser = ImageParser()
            parser.feed(page.read_text(encoding="utf-8"))
            parser.close()
            matches = [
                item for item in parser.images
                if item.get("src", "").endswith("overview-welcome.svg")
            ]
            self.assertEqual(len(matches), 1, f"Expected one illustration reference in {page}")
            image = matches[0]
            self.assertEqual(image.get("alt"), "")
            self.assertEqual(image.get("aria-hidden"), "true")
            source = image["src"] or ""
            parsed = urlsplit(source)
            self.assertFalse(parsed.scheme or parsed.netloc)
            resolved = (page.parent / parsed.path).resolve()
            self.assertTrue(resolved.is_relative_to(ROOT.resolve()))
            self.assertEqual(resolved, ASSET.resolve())


if __name__ == "__main__":
    unittest.main()
