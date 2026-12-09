# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Regression tests for the modular GitHub repository-page banner."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import tomllib
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "repository-page"
MANIFEST = PAGE / "banner" / "manifest.toml"
BUILDER = PAGE / "tools" / "build_banner.py"
OUTPUT = PAGE / "assets" / "moonwell-repository-banner.svg"
REGISTRY = ROOT / "ASSET_PROVENANCE.toml"
READMES = (ROOT / "README.md", ROOT / "README.en-US.md")
GALLERY = ROOT / "examples" / "media" / "index.html"
SVG_NAMESPACE = "{http://www.w3.org/2000/svg}"
BUILDER_SPEC = importlib.util.spec_from_file_location("moonwell_banner_builder", BUILDER)
if BUILDER_SPEC is None or BUILDER_SPEC.loader is None:
    raise RuntimeError("Could not load the banner builder for regression tests.")
BANNER_BUILDER = importlib.util.module_from_spec(BUILDER_SPEC)
BUILDER_SPEC.loader.exec_module(BANNER_BUILDER)


class ImageSourceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.images: list[dict[str, str | None]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "img":
            self.images.append(dict(attrs))

    
class AnchorTargetParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.hrefs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.hrefs.append(href)


class RepositoryPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = tomllib.loads(MANIFEST.read_text(encoding="utf-8"))
        cls.records = tomllib.loads(REGISTRY.read_text(encoding="utf-8"))["assets"]

    def test_banner_build_is_reproducible_and_current(self) -> None:
        result = subprocess.run(
            [sys.executable, str(BUILDER), "--check"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_manifest_lists_existing_layers_in_paint_order(self) -> None:
        self.assertEqual(self.manifest["width"], 1200)
        self.assertEqual(self.manifest["height"], 400)
        self.assertEqual(self.manifest["view_box"], "0 0 1200 400")
        self.assertEqual(len(self.manifest["layers"]), 8)
        self.assertEqual(self.manifest["layers"], [
            "assets/banner/layers/01-atmosphere.svg",
            "assets/banner/layers/02-celestial.svg",
            "assets/banner/layers/03-wordmark.svg",
            "assets/banner/layers/04-distant-landscape.svg",
            "assets/banner/layers/05-woodland.svg",
            "assets/banner/layers/06-water-reflection.svg",
            "assets/banner/layers/07-stone-arch.svg",
            "assets/banner/layers/08-foreground.svg",
        ])
        self.assertEqual(len(set(self.manifest["layers"])), len(self.manifest["layers"]))
        self.assertEqual(self.manifest["output"], "repository-page/assets/moonwell-repository-banner.svg")
        for relative in self.manifest["layers"]:
            path = PAGE / relative
            with self.subTest(layer=relative):
                self.assertTrue(path.is_file())
                source = path.read_text(encoding="utf-8")
                self.assertTrue(source.startswith("<!--"))
                self.assertIn("SPDX-FileCopyrightText: 2026 Deatrid", source)
                self.assertIn("SPDX-License-Identifier: GPL-3.0-only", source)

    def test_layer_ids_are_unique_and_have_no_external_content(self) -> None:
        seen: set[str] = {"title", "desc"}
        forbidden = {"script", "foreignObject", "image", "use", "animate", "animateMotion", "animateTransform", "style", "link"}
        for relative in self.manifest["layers"]:
            path = PAGE / relative
            root = ET.fromstring(path.read_text(encoding="utf-8"))
            self.assertEqual(root.tag, f"{SVG_NAMESPACE}svg")
            self.assertEqual(root.attrib.get("viewBox"), "0 0 1200 400")
            for element in root.iter():
                self.assertNotIn(element.tag.rsplit("}", 1)[-1], forbidden)
                identifier = element.attrib.get("id")
                if identifier:
                    self.assertNotIn(identifier, seen, f"Duplicate SVG id: {identifier}")
                    seen.add(identifier)
                for name, value in element.attrib.items():
                    self.assertNotIn(name.rsplit("}", 1)[-1].lower(), {"href"})
                    BANNER_BUILDER.validate_local_svg_references(value, relative)

    def test_assembled_banner_is_registered_and_uses_the_expected_title(self) -> None:
        source = OUTPUT.read_text(encoding="utf-8")
        root = ET.fromstring(source)
        self.assertEqual(root.find(f"{SVG_NAMESPACE}title").text, "Moonwell")
        self.assertEqual(root.attrib.get("viewBox"), "0 0 1200 400")
        self.assertEqual((root.attrib.get("width"), root.attrib.get("height")), ("1200", "400"))
        self.assertEqual(len([item for item in root.iter() if item.tag == f"{SVG_NAMESPACE}text"]), 1)
        self.assertIn("SPDX-FileCopyrightText: 2026 Deatrid", source)
        self.assertIn("SPDX-License-Identifier: GPL-3.0-only", source)
        identifiers = {item.attrib.get("id") for item in root.iter()}
        self.assertIn("mw-woodland", identifiers)
        self.assertIn("mw-stone-arch", identifiers)
        self.assertIn("mw-arch-masonry", identifiers)
        self.assertIn("mw-water-reflection", identifiers)
        self.assertIn("mw-tree-broad", identifiers)
        self.assertIn("mw-tree-spruce", identifiers)
        self.assertIn("mw-tree-spreading", identifiers)
        self.assertIn("mw-tree-columnar", identifiers)
        self.assertIn("mw-celestial", identifiers)
        self.assertIn("mw-wordmark", identifiers)
        self.assertNotIn("mw-old-tree", identifiers)
        self.assertNotIn("mw-stone-well", identifiers)
        matches = [item for item in self.records if item["path"] == "repository-page/assets/moonwell-repository-banner.svg"]
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["id"], "moonwell-illustration-repository-banner")
        self.assertEqual(matches[0]["status"], "approved")

    def test_all_banner_files_have_consistent_provenance_and_rights(self) -> None:
        expected = {
            "repository-page/assets/moonwell-repository-banner.svg",
            *self.manifest["layers"],
        }
        records = [item for item in self.records if item["path"] in expected]
        self.assertEqual({item["path"] for item in records}, expected)
        self.assertEqual(len(records), 9)
        for record in records:
            with self.subTest(path=record["path"]):
                self.assertEqual(record["kind"], "original")
                self.assertEqual(record["creator"], "Deatrid (AI-assisted)")
                self.assertEqual(record["rights_holder"], "Deatrid")
                self.assertEqual(record["copyright"], ["2026 Deatrid"])
                self.assertEqual(record["origin"], "created-internally")
                self.assertEqual(record["status"], "approved")

    def test_readmes_reference_the_local_assembled_banner(self) -> None:
        expected = "repository-page/assets/moonwell-repository-banner.svg"
        for readme in READMES:
            source = readme.read_text(encoding="utf-8")
            parser = ImageSourceParser()
            parser.feed(source)
            matches = [item for item in parser.images if item.get("src") == expected]
            self.assertEqual(len(matches), 1, readme.name)
            self.assertLess(source.index(expected), source.index('<a href="README.md">'))
            self.assertIn("Moonwell", matches[0].get("alt") or "")

    def test_readmes_use_real_html_language_switch_links(self) -> None:
        expected = {"README.md", "README.en-US.md"}
        for readme in READMES:
            parser = AnchorTargetParser()
            parser.feed(readme.read_text(encoding="utf-8"))
            with self.subTest(readme=readme.name):
                self.assertTrue(expected.issubset(set(parser.hrefs)))

    def test_builder_rejects_external_css_resources(self) -> None:
        self.assertIn("style", BANNER_BUILDER.FORBIDDEN_ELEMENTS)
        self.assertIn("link", BANNER_BUILDER.FORBIDDEN_ELEMENTS)
        BANNER_BUILDER.validate_local_svg_references("fill:url(#night-gradient)", "fixture.svg")
        for value in (
            "fill:url(https://example.org/gradient.svg#paint)",
            "fill:url(//example.org/gradient.svg#paint)",
            "fill:url(data:image/svg+xml;base64,AAAA)",
            '@import "https://example.org/fonts.css"',
        ):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    BANNER_BUILDER.validate_local_svg_references(value, "fixture.svg")

    def test_media_gallery_references_the_assembled_banner(self) -> None:
        source = GALLERY.read_text(encoding="utf-8")
        parser = ImageSourceParser()
        parser.feed(source)
        expected = "../../repository-page/assets/moonwell-repository-banner.svg"
        self.assertIn(expected, [item.get("src") for item in parser.images])
        self.assertIn("каменная арка", source.lower())

    def test_maintenance_guides_are_present_in_both_languages(self) -> None:
        ru = (PAGE / "README.md").read_text(encoding="utf-8")
        en = (PAGE / "README.en-US.md").read_text(encoding="utf-8")
        self.assertIn("Модульное построение баннера", ru)
        self.assertIn("Modular banner construction", en)
        self.assertIn("[English (US)](README.en-US.md)", ru)
        self.assertIn("[Русский](README.md)", en)
        self.assertNotIn(" | Atmosphere,", ru)
        self.assertEqual(ru.count("layers/0"), 8)
        self.assertEqual(en.count("layers/0"), 8)

    def test_no_old_flat_banner_path_remains(self) -> None:
        for readme in READMES:
            self.assertNotIn("assets/graphics/illustrations/moonwell-repository-banner.svg", readme.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
