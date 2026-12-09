#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Regression tests for the first original Moonwell vector illustration."""

from __future__ import annotations

import re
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
FRAGMENTS = {
    "surface-layer": ROOT / "assets" / "graphics" / "illustrations" / "overview-welcome-surface.svg",
    "folio-layer": ROOT / "assets" / "graphics" / "illustrations" / "overview-welcome-folio.svg",
    "vessel-layer": ROOT / "assets" / "graphics" / "illustrations" / "overview-welcome-vessel.svg",
}
FRAGMENT_RECORDS = {
    "surface-layer": (
        "moonwell-illustration-overview-welcome-surface",
        "assets/graphics/illustrations/overview-welcome-surface.svg",
    ),
    "folio-layer": (
        "moonwell-illustration-overview-welcome-folio",
        "assets/graphics/illustrations/overview-welcome-folio.svg",
    ),
    "vessel-layer": (
        "moonwell-illustration-overview-welcome-vessel",
        "assets/graphics/illustrations/overview-welcome-vessel.svg",
    ),
}


class ImageParser(HTMLParser):
    """Collect image source and accessibility attributes."""

    def __init__(self) -> None:
        super().__init__()
        self.images: list[dict[str, str | None]] = []
        self.divs: list[dict[str, str | None]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "img":
            self.images.append(dict(attrs))
        if tag == "div":
            self.divs.append(dict(attrs))


def path_coordinate_pairs(data: str) -> list[tuple[float, float]]:
    """Read coordinate pairs from a path using only M, C, Q, and Z commands."""
    if re.search(r"[^0-9.+\-\sMLCQZ]", data):
        raise AssertionError(f"Unexpected path command in bounded geometry: {data}")
    numbers = [float(value) for value in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?\d*)", data)]
    if len(numbers) % 2:
        raise AssertionError(f"Unpaired path coordinates: {data}")
    return list(zip(numbers[0::2], numbers[1::2]))


class IllustrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.records = tomllib.loads(REGISTRY.read_text(encoding="utf-8"))["assets"]

    def test_illustration_and_layers_have_approved_provenance_records(self) -> None:
        expected = {
            ASSET_PATH: "moonwell-illustration-overview-welcome",
            **{record[1]: record[0] for record in FRAGMENT_RECORDS.values()},
        }
        for asset_path, asset_id in expected.items():
            matches = [record for record in self.records if record["path"] == asset_path]
            self.assertEqual(len(matches), 1, asset_path)
            record = matches[0]
            self.assertEqual(record["id"], asset_id)
            self.assertEqual(record["kind"], "original")
            self.assertEqual(record["media_type"], "vector-image")
            self.assertEqual(record["category"], "illustration")
            self.assertEqual(record["origin"], "created-internally")
            self.assertEqual(record["status"], "approved")
            self.assertEqual(record["copyright"], ["2026 Deatrid"])
            self.assertTrue((ROOT / asset_path).is_file())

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

    def test_all_svg_layers_have_no_external_or_active_content(self) -> None:
        forbidden = {
            "script", "foreignObject", "image", "use", "text", "style",
            "animate", "animateMotion", "animateTransform", "set",
        }
        for asset in (ASSET, *FRAGMENTS.values()):
            root = ET.fromstring(asset.read_text(encoding="utf-8"))
            for element in root.iter():
                local_name = element.tag.rsplit("}", 1)[-1]
                self.assertNotIn(local_name, forbidden, asset.name)
                for attribute, value in element.attrib.items():
                    self.assertNotIn(
                        attribute.lower(),
                        {"href", "filter", "mask", "clip-path", "style"},
                        asset.name,
                    )
                    self.assertNotIn("url(", value.lower(), asset.name)

    def test_linework_and_still_life_objects_remain_refined(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        stroke_widths = [
            float(element.attrib["stroke-width"])
            for element in root.iter()
            if element.attrib.get("stroke-width") is not None
        ]
        self.assertTrue(stroke_widths)
        self.assertLessEqual(max(stroke_widths), 1.3)
        self.assertGreaterEqual(min(stroke_widths), 0.5)

        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        self.assertEqual(elements["folio-cover"].tag, f"{SVG_NAMESPACE}path")
        self.assertEqual(elements["folio-left-page"].tag, f"{SVG_NAMESPACE}path")
        self.assertEqual(elements["folio-right-page"].tag, f"{SVG_NAMESPACE}path")
        self.assertEqual(elements["folio-spine"].tag, f"{SVG_NAMESPACE}path")
        self.assertEqual(elements["pencil"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(elements["ceramic-vessel"].tag, f"{SVG_NAMESPACE}path")
        self.assertEqual(elements["botanical-leaves"].tag, f"{SVG_NAMESPACE}g")

    def test_semantic_layers_match_the_full_composition(self) -> None:
        master = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        self.assertEqual(master.attrib.get("viewBox"), "0 0 400 240")
        master_groups = {
            child.attrib.get("id"): child
            for child in master
            if child.tag == f"{SVG_NAMESPACE}g"
        }
        self.assertEqual(set(master_groups), set(FRAGMENTS))

        for layer_id, asset in FRAGMENTS.items():
            fragment_source = asset.read_text(encoding="utf-8")
            fragment = ET.fromstring(fragment_source)
            self.assertEqual(fragment.attrib.get("width"), "400", asset.name)
            self.assertEqual(fragment.attrib.get("height"), "240", asset.name)
            self.assertEqual(fragment.attrib.get("viewBox"), "0 0 400 240", asset.name)
            self.assertEqual(fragment.attrib.get("aria-hidden"), "true", asset.name)
            self.assertEqual(len(fragment), 1, asset.name)
            self.assertEqual(fragment[0].attrib.get("id"), layer_id, asset.name)
            self.assertEqual(
                ET.tostring(fragment[0]),
                ET.tostring(master_groups[layer_id]),
                asset.name,
            )
            self.assertIn("SPDX-License-Identifier: GPL-3.0-only", fragment_source)

    def test_tabletop_and_objects_keep_breathing_room(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        bounded_shapes = (
            "tabletop",
            "table-front-face",
            "folio-cover",
            "folio-left-page",
            "folio-right-page",
            "ceramic-vessel",
            "botanical-stem",
            "pencil-body",
        )
        for shape_id in bounded_shapes:
            path_data = elements[shape_id].attrib.get("d", "")
            points = path_coordinate_pairs(path_data)
            self.assertTrue(points, shape_id)
            xs, ys = zip(*points)
            self.assertGreaterEqual(min(xs), 10, shape_id)
            self.assertLessEqual(max(xs), 390, shape_id)
            self.assertGreaterEqual(min(ys), 10, shape_id)
            self.assertLessEqual(max(ys), 230, shape_id)

        tabletop = elements["tabletop"].attrib.get("d", "")
        self.assertTrue(tabletop.startswith("M30 147"))
        self.assertTrue(tabletop.endswith("Z"))
        self.assertIn("343 126", tabletop)
        self.assertIn("76 220", tabletop)
        self.assertTrue(elements["table-front-face"].attrib.get("d", "").endswith("Z"))

    def test_folio_and_vessel_have_distinct_proportions(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        folio_points = path_coordinate_pairs(elements["folio-cover"].attrib["d"])
        vessel_points = path_coordinate_pairs(elements["ceramic-vessel"].attrib["d"])
        folio_x, folio_y = zip(*folio_points)
        vessel_x, vessel_y = zip(*vessel_points)
        folio_width = max(folio_x) - min(folio_x)
        folio_height = max(folio_y) - min(folio_y)
        vessel_width = max(vessel_x) - min(vessel_x)
        vessel_height = max(vessel_y) - min(vessel_y)

        self.assertGreater(folio_width, 3.5 * vessel_width)
        self.assertGreater(folio_height, 1.7 * vessel_height)
        self.assertGreater(vessel_height, vessel_width)
        self.assertLess(vessel_height, vessel_width * 1.5)

        left_page = path_coordinate_pairs(elements["folio-left-page"].attrib["d"])
        right_page = path_coordinate_pairs(elements["folio-right-page"].attrib["d"])
        left_x, _ = zip(*left_page)
        right_x, _ = zip(*right_page)
        left_width = max(left_x) - min(left_x)
        right_width = max(right_x) - min(right_x)
        self.assertGreater(left_width, right_width)
        self.assertGreater(right_width, 35)
        self.assertLess(right_width, left_width * .8)

    def test_composition_uses_three_semantic_layers_in_paint_order(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        layer_ids = [
            child.attrib.get("id")
            for child in root
            if child.tag == f"{SVG_NAMESPACE}g"
        ]
        self.assertEqual(
            layer_ids,
            ["surface-layer", "folio-layer", "vessel-layer"],
        )

        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        required = {
            "tabletop",
            "table-front-face",
            "folio-cover",
            "folio-page-block",
            "folio-left-page",
            "folio-right-page",
            "folio-spine",
            "pencil",
            "ceramic-vessel",
            "vessel-rim",
            "vessel-mouth",
            "botanical-stem",
            "botanical-leaves",
        }
        self.assertTrue(required.issubset(elements))

    def test_still_life_objects_have_explicit_structure(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }

        for shape_id in ("folio-cover", "folio-left-page", "folio-right-page", "folio-spine", "ceramic-vessel", "vessel-mouth"):
            self.assertEqual(elements[shape_id].tag, f"{SVG_NAMESPACE}path" if shape_id != "vessel-mouth" else f"{SVG_NAMESPACE}ellipse")
        self.assertEqual(elements["pencil"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(elements["botanical-leaves"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(elements["folio-botanical-study"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(len(elements["pencil"]), 8)
        self.assertEqual(len(elements["botanical-leaves"]), 6)
        self.assertIn("folio-page-detail", elements)
        self.assertIn("table-front-face", elements)
        self.assertIn("folio-cover-contour", elements)
        self.assertIn("folio-page-block-edge", elements)
        self.assertIn("pencil-core-line", elements)
        self.assertIn("table-front-edge", elements)
        self.assertEqual(elements["folio-layer"].attrib.get("transform"), "translate(0,-8)")
        for detail_id in ("vessel-foot", "vessel-foot-highlight", "vessel-lip-highlight", "vessel-contour-accent"):
            self.assertIn(detail_id, elements)

    def test_overview_and_gallery_use_registered_local_artwork(self) -> None:
        parser = ImageParser()
        parser.feed(OVERVIEW.read_text(encoding="utf-8"))
        parser.close()
        containers = [
            item for item in parser.divs
            if "welcome-illustration" in (item.get("class") or "").split()
        ]
        self.assertEqual(len(containers), 1)
        self.assertEqual(containers[0].get("aria-hidden"), "true")

        expected_layers = {
            "overview-welcome-surface.svg",
            "overview-welcome-folio.svg",
            "overview-welcome-vessel.svg",
        }
        overview_images = [
            item for item in parser.images
            if (item.get("src") or "").split("/")[-1] in expected_layers
        ]
        self.assertEqual(
            {(item.get("src") or "").split("/")[-1] for item in overview_images},
            expected_layers,
        )
        self.assertEqual(len(overview_images), 3)
        self.assertTrue(all(item.get("alt") == "" for item in overview_images))
        self.assertFalse(any(
            (item.get("src") or "").endswith("overview-welcome.svg")
            for item in parser.images
        ))

        for image in overview_images:
            parsed = urlsplit(image.get("src") or "")
            self.assertFalse(parsed.scheme or parsed.netloc)
            resolved = (OVERVIEW.parent / parsed.path).resolve()
            self.assertTrue(resolved.is_relative_to(ROOT.resolve()))
            self.assertTrue(resolved.is_file())

        gallery_parser = ImageParser()
        gallery_parser.feed(GALLERY.read_text(encoding="utf-8"))
        gallery_parser.close()
        master_images = [
            item for item in gallery_parser.images
            if (item.get("src") or "").endswith("overview-welcome.svg")
        ]
        self.assertEqual(len(master_images), 1)
        self.assertEqual(master_images[0].get("alt"), "")
        self.assertEqual(master_images[0].get("aria-hidden"), "true")
        parsed = urlsplit(master_images[0].get("src") or "")
        self.assertFalse(parsed.scheme or parsed.netloc)
        self.assertEqual(
            (GALLERY.parent / parsed.path).resolve(),
            ASSET.resolve(),
        )

if __name__ == "__main__":
    unittest.main()
