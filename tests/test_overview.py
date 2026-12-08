# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Static regression checks for the Overview prototype's localization contract."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML_PATH = ROOT / "examples" / "overview" / "index.html"
JS_PATH = ROOT / "examples" / "overview" / "app.js"


def translation_keys(source: str, locale: str) -> set[str]:
    """Return the property names in one top-level translation dictionary."""
    match = re.search(
        rf"(?ms)^  {re.escape(locale)}: \{{(.*?)^  \}},?$",
        source,
    )
    if match is None:
        raise AssertionError(f"Missing {locale!r} translation dictionary")
    return set(re.findall(r"(?m)^    ([A-Za-z_$][\w$]*):", match.group(1)))


class OverviewLocalizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.html = HTML_PATH.read_text(encoding="utf-8")
        cls.js = JS_PATH.read_text(encoding="utf-8")
        cls.html_keys = set(
            re.findall(
                r'data-i18n(?:-[a-z]+)?="([A-Za-z0-9_-]+)"',
                cls.html,
            )
        )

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
