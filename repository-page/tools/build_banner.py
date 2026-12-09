#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Assemble the repository README banner from its ordered SVG source layers."""

from __future__ import annotations

import argparse
import sys
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE_ROOT = ROOT / "repository-page"
MANIFEST_PATH = PAGE_ROOT / "banner" / "manifest.toml"
SVG_NAMESPACE = "http://www.w3.org/2000/svg"
SVG = f"{{{SVG_NAMESPACE}}}"
FORBIDDEN_ELEMENTS = {"script", "foreignObject", "image", "use", "animate", "animateMotion", "animateTransform"}


def load_manifest() -> dict:
    """Load the banner assembly manifest and validate its fixed schema."""
    try:
        manifest = tomllib.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as error:
        raise ValueError(f"Cannot read banner manifest: {error}") from error

    expected = {"version", "width", "height", "view_box", "title", "description", "output", "layers"}
    if set(manifest) != expected:
        raise ValueError("Banner manifest has unexpected or missing fields.")
    if manifest["version"] != 1:
        raise ValueError("Unsupported banner manifest version.")
    if manifest["width"] != 1200 or manifest["height"] != 400:
        raise ValueError("The repository banner canvas must remain 1200 × 400.")
    if manifest["view_box"] != "0 0 1200 400":
        raise ValueError("The repository banner viewBox does not match its canvas.")
    if manifest["title"] != "Moonwell" or not manifest["description"].strip():
        raise ValueError("The banner title and description must be present.")
    if not isinstance(manifest["layers"], list) or not manifest["layers"]:
        raise ValueError("The banner requires an explicit non-empty layer list.")
    if len(manifest["layers"]) != len(set(manifest["layers"])):
        raise ValueError("The banner layer list contains duplicate entries.")
    return manifest


def parse_layer(relative_path: str, width: int, height: int, view_box: str) -> ET.Element:
    """Load one SVG layer while rejecting path traversal and active or remote content."""
    layer_root = (PAGE_ROOT / "banner" / relative_path).resolve()
    try:
        layer_root.relative_to((PAGE_ROOT / "banner").resolve())
    except ValueError as error:
        raise ValueError(f"Layer path escapes the banner source directory: {relative_path}") from error
    if not layer_root.is_file():
        raise ValueError(f"Missing banner layer: {relative_path}")

    try:
        root = ET.parse(layer_root).getroot()
    except (ET.ParseError, OSError) as error:
        raise ValueError(f"Invalid SVG layer {relative_path}: {error}") from error

    if root.tag != SVG + "svg":
        raise ValueError(f"Layer is not an SVG document: {relative_path}")
    if root.attrib.get("width") != str(width) or root.attrib.get("height") != str(height):
        raise ValueError(f"Layer canvas mismatch: {relative_path}")
    if root.attrib.get("viewBox") != view_box:
        raise ValueError(f"Layer viewBox mismatch: {relative_path}")

    for element in root.iter():
        if element.tag.rsplit("}", 1)[-1] in FORBIDDEN_ELEMENTS:
            raise ValueError(f"Forbidden SVG element in {relative_path}: {element.tag}")
        for name, value in element.attrib.items():
            if name.rsplit("}", 1)[-1].lower() == "href":
                raise ValueError(f"External or linked content is not allowed in {relative_path}")
            if "url(http://" in value.lower() or "url(https://" in value.lower():
                raise ValueError(f"Remote resource reference is not allowed in {relative_path}")
    return root


def assemble() -> str:
    """Build one complete SVG from the manifest's ordered semantic layers."""
    manifest = load_manifest()
    ET.register_namespace("", SVG_NAMESPACE)
    root = ET.Element(
        SVG + "svg",
        {
            "width": str(manifest["width"]),
            "height": str(manifest["height"]),
            "viewBox": manifest["view_box"],
            "role": "img",
            "aria-labelledby": "title desc",
        },
    )
    title = ET.SubElement(root, SVG + "title", {"id": "title"})
    title.text = manifest["title"]
    desc = ET.SubElement(root, SVG + "desc", {"id": "desc"})
    desc.text = manifest["description"]

    seen_ids = {"title", "desc"}
    defs_count = 0
    for index, relative_path in enumerate(manifest["layers"]):
        layer = parse_layer(relative_path, manifest["width"], manifest["height"], manifest["view_box"])
        for child in list(layer):
            if child.tag == SVG + "defs":
                defs_count += 1
                if index != 0 or defs_count != 1:
                    raise ValueError("Shared SVG definitions must occur exactly once in the first layer.")
            for element in child.iter():
                element_id = element.attrib.get("id")
                if element_id:
                    if element_id in seen_ids:
                        raise ValueError(f"Duplicate SVG id in banner layers: {element_id}")
                    seen_ids.add(element_id)
            root.append(child)

    if defs_count != 1:
        raise ValueError("The first banner layer must provide the shared SVG definitions.")
    ET.indent(root, space="  ")
    serialized = ET.tostring(root, encoding="unicode", xml_declaration=False)
    header = (
        "<!--\n"
        "SPDX-FileCopyrightText: 2026 Deatrid\n"
        "SPDX-License-Identifier: GPL-3.0-only\n"
        "-->\n"
    )
    return header + serialized + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check that the published SVG matches its source layers")
    args = parser.parse_args()

    try:
        expected = assemble()
        output_relative = load_manifest()["output"]
        output_path = (ROOT / output_relative).resolve()
        output_path.relative_to(PAGE_ROOT.resolve())
    except (ValueError, OSError) as error:
        print(f"Banner build failed: {error}", file=sys.stderr)
        return 2

    if args.check:
        try:
            actual = output_path.read_text(encoding="utf-8")
        except OSError as error:
            print(f"Banner output is missing or unreadable: {error}", file=sys.stderr)
            return 1
        if actual != expected:
            print("Banner output is out of date. Run: python3 repository-page/tools/build_banner.py", file=sys.stderr)
            return 1
        print("Repository banner source and assembled output are synchronized.")
        return 0

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(expected, encoding="utf-8")
    print(f"Built {output_relative} from {len(load_manifest()['layers'])} ordered SVG layers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
