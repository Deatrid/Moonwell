#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Deatrid
# Modified by Deatrid on 2026-12-05
"""Validate Moonwell notices, licence markers, and local-only demo assets."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPDX = "SPDX-License-Identifier: GPL-3.0-or-later"
COPYRIGHT = "Copyright (C) 2026 Deatrid"
MODIFIED = re.compile(r"Modified by Deatrid on 2026-12-05")

errors: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        errors.append(f"{path.relative_to(ROOT)}: cannot read UTF-8 text ({exc})")
        return ""


# Every maintained Markdown document and source file must carry the project's
# licence, copyright, and current modification notices.
managed: list[Path] = []
for pattern in ("*.md", "*.html", "*.css", "*.js", "*.py"):
    managed.extend(ROOT.rglob(pattern))

for path in sorted(set(managed)):
    if path == ROOT / "LICENSE" or ".git" in path.parts:
        continue
    content = read(path)
    relative = path.relative_to(ROOT)
    require(SPDX in content, f"{relative}: missing SPDX identifier")
    require(COPYRIGHT in content, f"{relative}: missing copyright notice")
    require(MODIFIED.search(content) is not None, f"{relative}: missing modification date")

# Keep the two Russian README aliases byte-identical.
readme = read(ROOT / "README.md")
readme_ru = read(ROOT / "README.ru.md")
require(readme == readme_ru, "README.md and README.ru.md must remain identical")

# Verify the canonical licence file without changing its standard text.
license_text = read(ROOT / "LICENSE")
require("GNU GENERAL PUBLIC LICENSE" in license_text, "LICENSE: GPL text not found")
require("Version 3, 29 June 2007" in license_text, "LICENSE: expected GPLv3 version/date not found")

# Confirm that public project notices communicate the selected licence.
for name in ("README.md", "README.en-US.md", "COPYRIGHT.md"):
    content = read(ROOT / name)
    require("GPL-3.0-or-later" in content, f"{name}: GPL-3.0-or-later not declared")

# Give every inline SVG a stable inventory ID and ensure the register covers it.
html = read(ROOT / "index.html")
expected_ids = {
    "moonwell-brand-mark",
    "nav-overview-icon",
    "nav-settings-icon",
    "nav-library-icon",
    "nav-workspace-icon",
    "nav-dialogs-icon",
}
svg_tags = re.findall(r"<svg\b[^>]*>", html, flags=re.IGNORECASE)
svg_ids = set(re.findall(r"<svg\b[^>]*\bid=[\"']([^\"']+)[\"']", html, flags=re.IGNORECASE))
require(len(svg_tags) == 6, f"index.html: expected 6 inline SVG elements, found {len(svg_tags)}")
require(svg_ids == expected_ids, "index.html: inline SVG IDs do not match the provenance register")
for register in (ROOT / "docs" / "ASSET_PROVENANCE.md", ROOT / "docs" / "en-US" / "ASSET_PROVENANCE.md"):
    content = read(register)
    for asset_id in expected_ids:
        require(asset_id in content, f"{register.relative_to(ROOT)}: missing {asset_id}")

# Catch accidental remote runtime dependencies. This is a narrow guard, not a
# general-purpose network or licence scanner.
external_script = re.search(
    r"<script\b[^>]*\bsrc\s*=\s*[\"']https?://", html, re.IGNORECASE
)
external_stylesheet = re.search(
    r"<link\b(?=[^>]*\brel\s*=\s*[\"']stylesheet[\"'])(?=[^>]*\bhref\s*=\s*[\"']https?://)",
    html,
    re.IGNORECASE,
)
css = read(ROOT / "styles.css")
require(external_script is None, "index.html: remote script reference found")
require(external_stylesheet is None, "index.html: remote stylesheet reference found")
require(re.search(r"@import[^;]*https?://", css, re.IGNORECASE) is None,
        "styles.css: remote @import found")
require(re.search(r"url\(\s*[\"']?https?://", css, re.IGNORECASE) is None,
        "styles.css: remote url() asset found")

if errors:
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    print(f"Moonwell checks failed: {len(errors)} error(s).", file=sys.stderr)
    raise SystemExit(1)

print("Moonwell checks passed.")
print(f"Validated {len(set(managed))} maintained source and documentation file(s).")
print(f"Validated {len(svg_ids)} inline SVG provenance ID(s).")
