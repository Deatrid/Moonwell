# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Static checks for the GitHub Pages preview landing page."""

from __future__ import annotations

import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANDING_PATH = ROOT / "index.html"
MEDIA_GALLERY_PATH = ROOT / "examples" / "media" / "index.html"


class LandingParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.preview_links: list[dict[str, str | None]] = []
        self.external_resources: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "a" and values.get("href") in {"examples/overview/", "examples/media/"}:
            self.preview_links.append({
                "href": values.get("href"),
                "target": values.get("target"),
                "rel": values.get("rel"),
            })
        if tag in {"script", "link", "img", "iframe"} and values.get("src"):
            self.external_resources.append(values["src"] or "")
        if tag == "link" and values.get("href"):
            self.external_resources.append(values["href"] or "")


class ProjectLandingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = LANDING_PATH.read_text(encoding="utf-8")
        cls.parser = LandingParser()
        cls.parser.feed(cls.source)
        cls.parser.close()

    def test_both_previews_open_in_separate_tabs(self) -> None:
        self.assertEqual(
            {item["href"] for item in self.parser.preview_links},
            {"examples/overview/", "examples/media/"},
        )
        self.assertEqual(len(self.parser.preview_links), 2)
        for item in self.parser.preview_links:
            with self.subTest(target=item["href"]):
                self.assertEqual(item["target"], "_blank")
                self.assertIn("noopener", (item["rel"] or "").split())

    def test_landing_page_is_self_contained(self) -> None:
        self.assertEqual(self.parser.external_resources, [])
        self.assertIn('data-ru="ЖИВЫЕ ДЕМОНСТРАЦИИ"', self.source)
        self.assertIn('data-en="LIVE PREVIEWS"', self.source)

    def test_preview_region_accessible_name_is_localized(self) -> None:
        self.assertIn('data-aria-label-ru="Демонстрации Moonwell"', self.source)
        self.assertIn('data-aria-label-en="Moonwell previews"', self.source)
        self.assertIn('element.setAttribute("aria-label", language === "ru" ? element.dataset.ariaLabelRu : element.dataset.ariaLabelEn)', self.source)

    def test_media_gallery_explains_the_overview_illustration_layers(self) -> None:
        media_source = MEDIA_GALLERY_PATH.read_text(encoding="utf-8")
        self.assertIn("мастер-файл", media_source)
        self.assertIn('aria-label="Слои иллюстрации в порядке наложения"', media_source)
        for filename in (
            "overview-welcome-surface.svg",
            "overview-welcome-folio.svg",
            "overview-welcome-vessel.svg",
        ):
            with self.subTest(layer=filename):
                self.assertIn(filename, media_source)

    def test_media_preview_description_mentions_the_layer_guide(self) -> None:
        self.assertIn("описание трёх SVG-слоёв", self.source)
        self.assertIn("a guide to the three SVG layers", self.source)

    def test_landing_page_has_spdx_notice(self) -> None:
        self.assertTrue(self.source.startswith("<!--"))
        self.assertIn("SPDX-FileCopyrightText: 2026 Deatrid", self.source)
        self.assertIn("SPDX-License-Identifier: GPL-3.0-only", self.source)


if __name__ == "__main__":
    unittest.main()
