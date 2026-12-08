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
    "environment-layer": ROOT / "assets" / "graphics" / "illustrations" / "overview-welcome-environment.svg",
    "tree-layer": ROOT / "assets" / "graphics" / "illustrations" / "overview-welcome-tree.svg",
    "well-layer": ROOT / "assets" / "graphics" / "illustrations" / "overview-welcome-well.svg",
}
FRAGMENT_RECORDS = {
    "environment-layer": (
        "moonwell-illustration-overview-welcome-environment",
        "assets/graphics/illustrations/overview-welcome-environment.svg",
    ),
    "tree-layer": (
        "moonwell-illustration-overview-welcome-tree",
        "assets/graphics/illustrations/overview-welcome-tree.svg",
    ),
    "well-layer": (
        "moonwell-illustration-overview-welcome-well",
        "assets/graphics/illustrations/overview-welcome-well.svg",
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
    if re.search(r"[AaHhLlSsTtVv]", data):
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

    def test_linework_remains_fine_and_material_specific(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        stroke_widths = [
            float(element.attrib["stroke-width"])
            for element in root.iter()
            if element.attrib.get("stroke-width") is not None
        ]
        self.assertTrue(stroke_widths)
        self.assertLessEqual(max(stroke_widths), 2.6)
        self.assertGreaterEqual(min(stroke_widths), 0.5)

        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        self.assertEqual(elements["well-windlass"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(elements["well-shaft"].tag, f"{SVG_NAMESPACE}path")
        self.assertEqual(elements["well-masonry"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(elements["tree-branches"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(elements["foliage-planes"].tag, f"{SVG_NAMESPACE}g")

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

    def test_landscape_background_and_path_keep_breathing_room(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        bounded_shapes = (
            "distant-ridge",
            "middle-slope",
            "foreground-ground",
            "winding-path",
            "path-light-edge",
            "path-shadow-edge",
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

        # The filled road has two deliberate ends and is closed inside the scene.
        road = elements["winding-path"].attrib.get("d", "")
        self.assertTrue(road.startswith("M137 216"))
        self.assertIn("233 174", road)
        self.assertIn("243 180", road)
        self.assertTrue(road.endswith("Z"))
        self.assertIn("path-light-edge", elements)
        self.assertIn("path-shadow-edge", elements)

    def test_tree_and_well_dimensions_share_a_plausible_scale(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        crown_points = [
            point
            for element in elements["tree-crown"].iter()
            if element.tag == f"{SVG_NAMESPACE}path"
            for point in path_coordinate_pairs(element.attrib.get("d", ""))
        ]
        crown_x, crown_y = zip(*crown_points)
        crown_width = max(crown_x) - min(crown_x)
        tree_height = max(
            point[1] for point in path_coordinate_pairs(elements["tree-root-contact"].attrib["d"])
        ) - min(crown_y)

        shaft_points = path_coordinate_pairs(elements["well-shaft"].attrib["d"])
        shaft_x, shaft_y = zip(*shaft_points)
        shaft_height = max(shaft_y) - min(shaft_y)
        well_total_height = 205 - 97
        shaft_top_width = 310 - 254
        shaft_base_width = 302 - 263

        self.assertGreaterEqual(crown_width, 100)
        self.assertLessEqual(crown_width, 120)
        self.assertGreater(tree_height, well_total_height * 1.3)
        self.assertLess(tree_height, well_total_height * 1.6)
        self.assertGreater(shaft_height, 45)
        self.assertLess(shaft_height, 55)
        self.assertGreater(shaft_top_width, shaft_base_width)
        self.assertGreater(shaft_top_width / shaft_base_width, 1.25)
        self.assertLess(shaft_top_width / shaft_base_width, 1.5)

        opening = elements["well-opening"].attrib
        self.assertEqual(opening.get("rx"), "23")
        self.assertEqual(opening.get("ry"), "4.1")
        self.assertGreater(float(opening["rx"]), float(opening["ry"]) * 5)

    def test_composition_uses_three_semantic_layers_in_paint_order(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        layer_ids = [
            child.attrib.get("id")
            for child in root
            if child.tag == f"{SVG_NAMESPACE}g"
        ]
        self.assertEqual(
            layer_ids,
            ["environment-layer", "tree-layer", "well-layer"],
        )

        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }
        required = {
            "distant-ridge",
            "middle-slope",
            "foreground-ground",
            "winding-path",
            "moon-crescent",
            "tree-trunk",
            "tree-branches",
            "tree-crown",
            "foliage-planes",
            "tree-root-contact",
            "well-draw-frame",
            "well-pulley",
            "well-shaft",
            "well-masonry",
            "well-outer-coping",
            "well-opening",
            "well-rope",
            "well-bucket",
            "well-opening-front-edge",
        }
        self.assertTrue(required.issubset(elements))

    def test_real_world_anchors_have_explicit_structure(self) -> None:
        root = ET.fromstring(ASSET.read_text(encoding="utf-8"))
        elements = {
            element.attrib["id"]: element
            for element in root.iter()
            if "id" in element.attrib
        }

        self.assertEqual(elements["tree-trunk"].tag, f"{SVG_NAMESPACE}path")
        self.assertEqual(elements["tree-crown"].tag, f"{SVG_NAMESPACE}g")
        self.assertGreaterEqual(len(elements["tree-crown"]), 24)
        self.assertEqual(elements["well-draw-frame"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(elements["well-masonry"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(len(elements["well-draw-frame"]), 3)
        self.assertEqual(len(elements["well-masonry"]), 9)
        self.assertEqual(elements["well-windlass"].tag, f"{SVG_NAMESPACE}g")
        self.assertEqual(len(elements["well-windlass"]), 5)
        self.assertEqual(
            elements["well-layer"].attrib.get("transform"),
            "translate(22.56 16.4) scale(0.92)",
        )
        self.assertNotIn("well-pulley", elements)

        well_order = [
            element.attrib.get("id")
            for element in elements.values()
            if element.attrib.get("id") in {
                "well-outer-coping",
                "well-opening",
                "well-rope",
                "well-bucket",
                "well-opening-front-edge",
            }
        ]
        self.assertEqual(
            well_order,
            [
                "well-outer-coping",
                "well-opening",
                "well-rope",
                "well-bucket",
                "well-opening-front-edge",
            ],
        )

        bucket_shape = elements["well-bucket"].attrib.get("d", "")
        near_rim = elements["well-opening-front-edge"].attrib.get("d", "")
        self.assertIn("158", bucket_shape)
        self.assertIn("298 161", near_rim)

        crescent = elements["moon-crescent"].attrib.get("d", "")
        self.assertEqual(crescent.count("A"), 2)
        self.assertTrue(crescent.endswith("Z"))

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
            "overview-welcome-environment.svg",
            "overview-welcome-tree.svg",
            "overview-welcome-well.svg",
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
