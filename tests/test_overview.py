# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Static regression checks for the Overview prototype's localization contract."""

from __future__ import annotations

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
HTML_PATH = ROOT / "examples" / "overview" / "index.html"
JS_PATH = ROOT / "examples" / "overview" / "app.js"
CSS_PATH = ROOT / "examples" / "overview" / "styles.css"


def translation_keys(source: str, locale: str) -> set[str]:
    """Return the property names in one top-level translation dictionary."""
    match = re.search(
        rf"(?ms)^  {re.escape(locale)}: \{{(.*?)^  \}},?$",
        source,
    )
    if match is None:
        raise AssertionError(f"Missing {locale!r} translation dictionary")
    return set(re.findall(r"(?m)^    ([A-Za-z_$][\w$]*):", match.group(1)))


class OverviewMarkupParser(HTMLParser):
    """Collect structural references needed for basic static HTML checks."""

    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.fragments: list[str] = []
        self.label_targets: list[str] = []
        self.local_resources: list[str] = []
        self.language: str | None = None
        self.has_viewport = False
        self.scripts_without_defer: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.append(values["id"])
        if tag == "html":
            self.language = values.get("lang")
        if tag == "meta" and values.get("name") == "viewport":
            self.has_viewport = True
        if tag == "a" and (values.get("href") or "").startswith("#"):
            self.fragments.append((values.get("href") or "")[1:])
        if tag == "label" and values.get("for"):
            self.label_targets.append(values["for"])
        if tag == "link" and values.get("href"):
            self.local_resources.append(values["href"] or "")
        resource_attributes = {
            "audio": ("src",),
            "embed": ("src",),
            "iframe": ("src",),
            "img": ("src",),
            "object": ("data",),
            "source": ("src",),
            "track": ("src",),
            "video": ("src", "poster"),
        }
        for attribute in resource_attributes.get(tag, ()):
            if values.get(attribute):
                self.local_resources.append(values[attribute] or "")
        if tag == "script" and values.get("src"):
            self.local_resources.append(values["src"] or "")
            if "defer" not in values:
                self.scripts_without_defer.append(values["src"] or "")

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)


class OverviewLocalizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.html = HTML_PATH.read_text(encoding="utf-8")
        cls.js = JS_PATH.read_text(encoding="utf-8")
        cls.css = CSS_PATH.read_text(encoding="utf-8")
        cls.html_keys = set(
            re.findall(
                r'(?:data-i18n(?:-[a-z]+)?|data-event)="([A-Za-z0-9_-]+)"',
                cls.html,
            )
        )
        cls.html_keys.update(re.findall(r'addActivity\("([A-Za-z0-9_-]+)"', cls.js))

    def test_html_ids_labels_and_fragment_links_are_consistent(self) -> None:
        parser = OverviewMarkupParser()
        parser.feed(self.html)
        parser.close()

        duplicates = sorted({value for value in parser.ids if parser.ids.count(value) > 1})
        known_ids = set(parser.ids)
        missing_fragments = sorted(set(parser.fragments) - known_ids)
        missing_labels = sorted(set(parser.label_targets) - known_ids)

        self.assertFalse(duplicates, f"Duplicate HTML ids: {duplicates}")
        self.assertFalse(missing_fragments, f"Broken fragment links: {missing_fragments}")
        self.assertFalse(missing_labels, f"Labels target missing ids: {missing_labels}")

    def test_prototype_resources_are_local_and_resolvable(self) -> None:
        parser = OverviewMarkupParser()
        parser.feed(self.html)
        parser.close()

        self.assertTrue(parser.local_resources, "The prototype must declare its local resources")
        self.assertEqual(parser.scripts_without_defer, [], "Prototype scripts must not block HTML parsing")
        for resource in parser.local_resources:
            parsed = urlsplit(resource)
            self.assertFalse(parsed.scheme or parsed.netloc, f"External prototype resource: {resource}")
            self.assertTrue(
                (HTML_PATH.parent / parsed.path).is_file(),
                f"Missing local prototype resource: {resource}",
            )

        css_resources = [
            match.group(1).strip().strip("'\\\"")
            for match in re.finditer(r"url\((.*?)\)", self.css, flags=re.IGNORECASE)
        ]
        css_resources.extend(
            match.group(1)
            for match in re.finditer(
                r"@import\s+(?:url\()?\s*['\"]([^'\"]+)",
                self.css,
                flags=re.IGNORECASE,
            )
        )
        for resource in css_resources:
            parsed = urlsplit(resource)
            self.assertFalse(parsed.scheme or parsed.netloc, f"External CSS resource: {resource}")
            self.assertTrue(
                (CSS_PATH.parent / parsed.path).is_file(),
                f"Missing local CSS resource: {resource}",
            )

    def test_prototype_does_not_use_obvious_network_apis(self) -> None:
        forbidden_patterns = (
            r"\bfetch\s*\(",
            r"\bXMLHttpRequest\b",
            r"\bWebSocket\b",
            r"\bEventSource\b",
            r"\bnavigator\.sendBeacon\b",
            r"\bimport\s*\(",
        )
        for pattern in forbidden_patterns:
            with self.subTest(pattern=pattern):
                self.assertNotRegex(self.js, pattern)

    def test_document_has_language_and_mobile_viewport_metadata(self) -> None:
        parser = OverviewMarkupParser()
        parser.feed(self.html)
        parser.close()
        self.assertEqual(parser.language, "ru")
        self.assertTrue(parser.has_viewport, "A viewport meta element is required for responsive layouts")

    def test_every_html_translation_key_exists_in_both_locales(self) -> None:
        for locale in ("ru", "en"):
            with self.subTest(locale=locale):
                missing = self.html_keys - translation_keys(self.js, locale)
                self.assertFalse(
                    missing,
                    f"{locale} translation dictionary is missing: {sorted(missing)}",
                )

    def test_document_language_uses_the_selected_locale(self) -> None:
        self.assertIn(
            'document.documentElement.lang = locale === "ru" ? "ru" : "en-US";',
            self.js,
        )

    def test_custom_validation_message_tracks_locale_switch(self) -> None:
        match = re.search(
            r'localeToggle\.addEventListener\("click", \(\) => \{([\\s\\S]*?)\\n\}\);',
            self.js,
        )
        self.assertIsNotNone(match, "Locale switch handler must exist")
        self.assertRegex(
            match.group(1),
            r"taskInput\.validity\.customError",
            "The locale switch must detect an already active custom validation error",
        )
        self.assertRegex(
            match.group(1),
            r"taskInput\.setCustomValidity\(currentStrings\(\)\.emptyTask\)",
            "An active validation error must be refreshed in the selected locale",
        )

    def test_task_form_allows_localized_custom_validation(self) -> None:
        match = re.search(r'<form\b[^>]*\bid="task-form"[^>]*>', self.html)
        self.assertIsNotNone(match, "Overview task form must exist")
        self.assertRegex(
            match.group(0),
            r"\bnovalidate(?:\s|>|=)",
            "Native form validation must not block the localized submit handler",
        )


if __name__ == "__main__":
    unittest.main()
