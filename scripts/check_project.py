#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Validate Moonwell's repository structure, SPDX notices, assets, and Markdown."""
from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
import tomllib
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
POLICY_FILE = "SPDX_POLICY.toml"
PROJECT_LICENSE = "GPL-3.0-only"
HASH_EXTENSIONS = {
    ".bash", ".cfg", ".conf", ".env", ".ini", ".properties", ".py",
    ".sh", ".toml", ".yaml", ".yml", ".txt",
}
HTML_EXTENSIONS = {".htm", ".html", ".md", ".svg", ".xml"}
C_EXTENSIONS = {
    ".c", ".cc", ".cpp", ".go", ".h", ".hpp", ".java", ".js",
    ".jsx", ".mjs", ".php", ".rs", ".scss", ".ts", ".tsx",
}
CSS_EXTENSIONS = {".css"}
HASH_FILENAMES = {".editorconfig", ".gitattributes", ".gitignore", "Dockerfile", "Makefile"}
ASSET_EXTENSIONS = {
    ".avif", ".gif", ".ico", ".jpeg", ".jpg", ".png", ".svg", ".webp",
    ".woff", ".woff2", ".ttf", ".otf", ".mp3", ".ogg", ".wav", ".mp4", ".webm",
}
TAG_RE = re.compile(r"SPDX-([A-Za-z][A-Za-z0-9-]*):\s*(\S(?:.*\S)?)")
ALLOWED_TAGS = {
    "FileCopyrightText", "License-Identifier", "FileContributor",
    "FileComment", "FileNotice",
}


def inventory(root: Path) -> list[str]:
    """Return tracked and non-ignored untracked paths using NUL separators."""
    command = [
        "git", "-C", str(root),
        "ls-files", "--cached", "--others", "--exclude-standard", "-z",
    ]
    result = subprocess.run(command, check=True, capture_output=True)
    return sorted({
        item.decode(sys.getfilesystemencoding(), "surrogateescape")
        for item in result.stdout.split(b"\0") if item
    })


def safe_relative_path(value: str) -> bool:
    path = PurePosixPath(value)
    return (
        bool(value)
        and not path.is_absolute()
        and ".." not in path.parts
        and "\\" not in value
        and path.as_posix() == value
    )


def comment_style(path: str) -> str | None:
    item = Path(path)
    if item.name in HASH_FILENAMES or item.suffix.lower() in HASH_EXTENSIONS:
        return "hash"
    if item.suffix.lower() in HTML_EXTENSIONS:
        return "html"
    if item.suffix.lower() in CSS_EXTENSIONS:
        return "css"
    if item.suffix.lower() in C_EXTENSIONS:
        return "c"
    return None


def leading_header(content: str, style: str) -> str | None:
    content = content.removeprefix("\ufeff")
    if style == "html":
        match = re.match(r"\A\s*<!--(.*?)-->", content, re.S)
        return match.group(1) if match else None
    if style in {"c", "css"}:
        match = re.match(r"\A\s*/\*(.*?)\*/", content, re.S)
        if match:
            return match.group(1)
        if style == "css":
            return None
        lines = []
        for line in content.splitlines():
            value = line.lstrip()
            if value.startswith("//"):
                lines.append(value[2:].lstrip())
            elif lines and not value:
                lines.append("")
            else:
                break
        return "\n".join(lines) if lines else None
    if style == "hash":
        lines = content.splitlines()
        index = 1 if lines and lines[0].startswith("#!") else 0
        header = []
        for line in lines[index:]:
            value = line.lstrip()
            if value.startswith("#"):
                header.append(value[1:].lstrip())
            elif header and not value:
                header.append("")
            else:
                break
        return "\n".join(header) if header else None
    return None


def parse_spdx_tags(header: str, path: str, errors: list[str]) -> dict[str, list[str]]:
    tags: dict[str, list[str]] = {}
    for raw in header.splitlines():
        line = raw.strip().removeprefix("*").strip()
        if "SPDX-" not in line:
            continue
        match = TAG_RE.fullmatch(line)
        if not match:
            errors.append(f"{path}: malformed SPDX tag: {line}")
            continue
        name, value = match.groups()
        if name not in ALLOWED_TAGS:
            errors.append(f"{path}: unsupported SPDX tag SPDX-{name}")
            continue
        tags.setdefault(name, []).append(value)
    if not tags.get("FileCopyrightText"):
        errors.append(f"{path}: missing SPDX-FileCopyrightText")
    if len(tags.get("License-Identifier", [])) != 1:
        errors.append(f"{path}: exactly one SPDX-License-Identifier is required")
    return tags


def validate_license_expression(expression: str, path: str, errors: list[str]) -> None:
    try:
        from license_expression import get_spdx_licensing
        get_spdx_licensing().parse(expression, validate=True, strict=True)
    except ImportError:
        errors.append(
            f"{path}: install the pinned SPDX parser from requirements-checks.txt"
        )
    except Exception as error:
        errors.append(f"{path}: invalid SPDX License Expression {expression!r}: {error}")


def read_text(path: str, root: Path, errors: list[str]) -> str | None:
    try:
        return (root / path).read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{path}: not UTF-8 text; use a matching .license sidecar")
    except OSError as error:
        errors.append(f"{path}: cannot read file: {error}")
    return None


def load_toml(path: str, root: Path, errors: list[str]) -> dict:
    content = read_text(path, root, errors)
    if content is None:
        return {}
    try:
        return tomllib.loads(content)
    except tomllib.TOMLDecodeError as error:
        errors.append(f"{path}: invalid TOML: {error}")
        return {}


def validate_policy(root: Path, paths: set[str], errors: list[str]) -> dict:
    data = load_toml(POLICY_FILE, root, errors)
    allowed = {
        "version", "project_license", "license_file", "license_sha256",
        "asset_manifest", "required_files", "localization_pairs", "files",
    }
    if set(data) - allowed:
        errors.append(f"{POLICY_FILE}: unsupported root keys")
    if type(data.get("version")) is not int or data.get("version") != 1:
        errors.append(f"{POLICY_FILE}: version must be integer 1")
    if data.get("project_license") != PROJECT_LICENSE:
        errors.append(f"{POLICY_FILE}: project_license must be exactly {PROJECT_LICENSE}")
    if data.get("license_file") != "LICENSE":
        errors.append(f"{POLICY_FILE}: license_file must be LICENSE")
    digest = data.get("license_sha256")
    if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        errors.append(f"{POLICY_FILE}: license_sha256 must be 64 lowercase hexadecimal characters")
    if data.get("asset_manifest") != "ASSET_PROVENANCE.toml":
        errors.append(f"{POLICY_FILE}: asset_manifest must be ASSET_PROVENANCE.toml")

    required = data.get("required_files")
    if not isinstance(required, list) or any(not isinstance(item, str) for item in required):
        errors.append(f"{POLICY_FILE}: required_files must be a list of paths")
    else:
        for item in required:
            if not safe_relative_path(item):
                errors.append(f"{POLICY_FILE}: unsafe required path: {item}")
            elif item not in paths:
                errors.append(f"{POLICY_FILE}: required file missing from Git inventory: {item}")

    pairs = data.get("localization_pairs")
    if not isinstance(pairs, list):
        errors.append(f"{POLICY_FILE}: localization_pairs must be an array of tables")
        pairs = []
    for index, pair in enumerate(pairs):
        if not isinstance(pair, dict) or set(pair) != {"ru", "en"}:
            errors.append(f"{POLICY_FILE}: localization pair {index + 1} must contain only ru and en")
            continue
        for locale, item in pair.items():
            if not isinstance(item, str) or not safe_relative_path(item):
                errors.append(f"{POLICY_FILE}: invalid {locale} localization path in pair {index + 1}")
            elif item not in paths:
                errors.append(f"{POLICY_FILE}: localization file missing from Git inventory: {item}")

    file_rules = data.get("files", {})
    if not isinstance(file_rules, dict):
        errors.append(f"{POLICY_FILE}: files must be a TOML table")
        file_rules = {}
    if set(file_rules) != {"LICENSE"}:
        errors.append(f"{POLICY_FILE}: only the exact root LICENSE exception is currently allowed")
    license_rule = file_rules.get("LICENSE", {})
    if (
        not isinstance(license_rule, dict)
        or set(license_rule) != {"classification", "reason"}
        or license_rule.get("classification") != "license-text"
        or not isinstance(license_rule.get("reason"), str)
        or not license_rule.get("reason", "").strip()
    ):
        errors.append(f"{POLICY_FILE}: LICENSE requires an exact license-text classification and reason")
    return data


def load_asset_registry(root: Path, paths: set[str], errors: list[str]) -> dict[str, dict]:
    path = "ASSET_PROVENANCE.toml"
    data = load_toml(path, root, errors)
    if set(data) != {"version", "assets"}:
        errors.append(f"{path}: only version and assets root keys are allowed")
    if type(data.get("version")) is not int or data.get("version") != 1:
        errors.append(f"{path}: version must be integer 1")
    entries = data.get("assets", [])
    if not isinstance(entries, list):
        errors.append(f"{path}: assets must be an array of tables")
        return {}

    by_path: dict[str, dict] = {}
    seen_ids: set[str] = set()
    required = {"id", "path", "kind", "creator", "source", "license", "status", "copyright"}
    allowed = required | {"attribution", "notes"}
    for index, entry in enumerate(entries):
        label = f"{path}: asset entry {index + 1}"
        if not isinstance(entry, dict) or not required.issubset(entry) or set(entry) - allowed:
            errors.append(f"{label}: invalid fields")
            continue
        asset_id, asset_path = entry["id"], entry["path"]
        if not isinstance(asset_id, str) or not asset_id.strip() or asset_id in seen_ids:
            errors.append(f"{label}: id must be non-empty and unique")
            continue
        seen_ids.add(asset_id)
        if not isinstance(asset_path, str) or not safe_relative_path(asset_path):
            errors.append(f"{label}: path must be normalized and repository-relative")
            continue
        if not asset_path.startswith("assets/"):
            errors.append(f"{label}: registered asset must be stored under assets/")
        if asset_path in by_path:
            errors.append(f"{label}: path is registered more than once: {asset_path}")
            continue
        source = root / asset_path
        if asset_path not in paths or not source.is_file() or source.is_symlink():
            errors.append(f"{label}: asset path must exist as a regular non-symlink file: {asset_path}")
        entry_valid = True
        kind = entry["kind"]
        if not isinstance(kind, str) or kind not in {"original", "third-party"}:
            errors.append(f"{label}: kind must be original or third-party")
            entry_valid = False
            kind = ""
        if not isinstance(entry["creator"], str) or not entry["creator"].strip():
            errors.append(f"{label}: creator is required")
            entry_valid = False
        if entry["status"] != "approved":
            errors.append(f"{label}: only approved assets may be registered for distribution")
            entry_valid = False
        copyright_notices = entry["copyright"]
        if not isinstance(copyright_notices, list) or not copyright_notices or any(
            not isinstance(item, str) or not item.strip() for item in copyright_notices
        ):
            errors.append(f"{label}: copyright must be a non-empty string array")
            entry_valid = False
            copyright_notices = []
        license_value = entry["license"]
        if not isinstance(license_value, str) or not license_value.strip():
            errors.append(f"{label}: license is required")
            entry_valid = False
            license_value = ""
        else:
            validate_license_expression(license_value, label, errors)
        if kind == "original":
            if entry["source"] != "created-internally":
                errors.append(f"{label}: original assets must use source = created-internally")
                entry_valid = False
            if license_value != PROJECT_LICENSE:
                errors.append(f"{label}: original assets must use {PROJECT_LICENSE}")
                entry_valid = False
        elif kind == "third-party":
            source_url = entry["source"]
            parsed = urlsplit(source_url) if isinstance(source_url, str) else None
            if not parsed or parsed.scheme != "https" or not parsed.netloc:
                errors.append(f"{label}: third-party assets require an HTTPS source")
                entry_valid = False
            if not isinstance(entry.get("attribution"), str) or not entry["attribution"].strip():
                errors.append(f"{label}: third-party assets require attribution text")
                entry_valid = False
        if entry_valid:
            by_path[asset_path] = entry

    for item in paths:
        if Path(item).suffix.lower() in ASSET_EXTENSIONS and not item.endswith(".license"):
            if item not in by_path:
                errors.append(f"{item}: asset file is missing from {path}")
    return by_path


def check_spdx(paths: list[str], root: Path, assets: dict[str, dict], errors: list[str]) -> None:
    known = set(paths)
    sidecars: dict[str, str] = {}
    for item in paths:
        if not item.endswith(".license"):
            continue
        target = item[:-8]
        if not target or target.endswith(".license") or target not in known:
            errors.append(f"{item}: orphaned or nested .license sidecar")
        else:
            if target in sidecars:
                errors.append(f"{item}: duplicate sidecar for {target}")
            sidecars[target] = item

    for item in paths:
        if item.endswith(".license"):
            continue
        source = root / item
        if source.is_symlink() or not source.is_file():
            errors.append(f"{item}: expected a regular file, not a symlink")
            continue
        if item == "LICENSE":
            if item in sidecars:
                errors.append("LICENSE: the root license-text exception must not have a sidecar")
            continue

        style = comment_style(item)
        content = None
        if style:
            try:
                content = source.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                content = None
        header = leading_header(content, style) if content is not None and style else None
        sidecar = sidecars.get(item)
        if header is not None and sidecar:
            errors.append(f"{item}: inline SPDX header and sidecar must not both be present")
            continue
        metadata_path = item
        if header is not None:
            tags = parse_spdx_tags(header, item, errors)
        else:
            if not sidecar:
                reason = "unknown or binary format requires a .license sidecar" if content is None or style is None else "missing leading SPDX header or sidecar"
                errors.append(f"{item}: {reason}")
                continue
            metadata_path = sidecar
            metadata = read_text(sidecar, root, errors)
            if metadata is None:
                continue
            tags = parse_spdx_tags(metadata, sidecar, errors)

        license_values = tags.get("License-Identifier", [])
        if len(license_values) != 1:
            continue
        expression = license_values[0]
        entry = assets.get(item)
        expected = entry["license"] if entry else PROJECT_LICENSE
        if expression != expected:
            errors.append(f"{metadata_path}: expected SPDX license {expected!r}, found {expression!r}")
        validate_license_expression(expression, metadata_path, errors)
        if entry:
            expected_notices = sorted(entry["copyright"])
            actual_notices = sorted(tags.get("FileCopyrightText", []))
            if actual_notices != expected_notices:
                errors.append(f"{metadata_path}: SPDX copyright notices do not match the asset registry")


def heading_signature(content: str) -> list[tuple[int, str | None]]:
    result: list[tuple[int, str | None]] = []
    fenced = False
    marker = ""
    fence_length = 0
    for line in content.splitlines():
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if match:
            token = match.group(1)
            if not fenced:
                fenced, marker, fence_length = True, token[0], len(token)
            elif token[0] == marker and len(token) >= fence_length:
                fenced = False
            continue
        if fenced:
            continue
        match = re.match(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if match:
            number = re.match(r"(\d+)\.", match.group(2))
            result.append((len(match.group(1)), number.group(1) if number else None))
    return result


def check_markdown(paths: list[str], root: Path, pairs: list, errors: list[str]) -> None:
    for item in paths:
        if Path(item).suffix.lower() != ".md":
            continue
        content = read_text(item, root, errors)
        if content is None:
            continue
        lines = content.splitlines()
        fenced = False
        marker = ""
        fence_length = 0
        for index, line in enumerate(lines):
            match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
            if match:
                token = match.group(1)
                if not fenced:
                    fenced, marker, fence_length = True, token[0], len(token)
                elif token[0] == marker and len(token) >= fence_length:
                    fenced = False
                continue
            if not fenced and re.match(r"^\s{0,3}#{1,6}\s+", line):
                if index and lines[index - 1].strip():
                    errors.append(f"{item}:{index + 1}: blank line required before Markdown heading")

        for target in re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", content):
            target = target.strip().strip("<>")
            if not target:
                errors.append(f"{item}: empty Markdown link target")
                continue
            parsed = urlsplit(target)
            if parsed.scheme in {"http", "https", "mailto"} or target.startswith("#"):
                continue
            relative = unquote(parsed.path)
            if not relative:
                continue
            target_path = (root / item).parent.joinpath(relative).resolve()
            try:
                target_path.relative_to(root.resolve())
            except ValueError:
                errors.append(f"{item}: Markdown link escapes repository root: {target}")
                continue
            if not target_path.is_file():
                errors.append(f"{item}: local link target does not exist: {target}")

    for index, pair in enumerate(pairs):
        if not isinstance(pair, dict) or set(pair) != {"ru", "en"}:
            continue
        ru_path, en_path = pair["ru"], pair["en"]
        ru_text = read_text(ru_path, root, errors)
        en_text = read_text(en_path, root, errors)
        if ru_text is not None and en_text is not None:
            if heading_signature(ru_text) != heading_signature(en_text):
                errors.append(f"{ru_path} and {en_path}: heading structure or numbering differs")


def check_license(root: Path, expected_digest: str, errors: list[str]) -> None:
    path = root / "LICENSE"
    if path.is_symlink() or not path.is_file():
        errors.append("LICENSE: must be a regular non-symlink file")
        return
    try:
        payload = path.read_bytes()
    except OSError as error:
        errors.append(f"LICENSE: cannot read file: {error}")
        return
    actual = hashlib.sha256(payload).hexdigest()
    if actual != expected_digest:
        errors.append(f"LICENSE: SHA-256 mismatch; expected {expected_digest}, found {actual}")
        return
    try:
        text = payload.decode("utf-8")
    except UnicodeDecodeError:
        errors.append("LICENSE: expected UTF-8 text")
        return
    for marker in (
        "GNU GENERAL PUBLIC LICENSE",
        "Version 3, 29 June 2007",
        "END OF TERMS AND CONDITIONS",
        "How to Apply These Terms to Your New Programs",
    ):
        if marker not in text:
            errors.append(f"LICENSE: missing expected GPL v3 marker: {marker}")


def run_checks(root: Path) -> list[str]:
    errors: list[str] = []
    if not root.is_dir():
        return [f"repository path does not exist: {root}"]
    try:
        paths = inventory(root)
    except (OSError, subprocess.CalledProcessError) as error:
        return [f"cannot inventory Git files: {error}"]
    if POLICY_FILE not in paths:
        return [f"required policy file is missing: {POLICY_FILE}"]

    policy = validate_policy(root, set(paths), errors)
    assets = load_asset_registry(root, set(paths), errors)
    check_spdx(paths, root, assets, errors)
    check_markdown(paths, root, policy.get("localization_pairs", []), errors)
    digest = policy.get("license_sha256")
    if isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest):
        check_license(root, digest, errors)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the Moonwell repository.")
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root to validate")
    args = parser.parse_args()
    root = args.root.resolve()
    if sys.version_info < (3, 11):
        print("Moonwell checks require Python 3.11 or newer.", file=sys.stderr)
        return 2
    errors = run_checks(root)
    if errors:
        print("Moonwell validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1
    count = len(inventory(root))
    print(f"Moonwell repository checks passed for {count} Git files.")
    print("SPDX metadata, localization pairs, asset provenance, Markdown links, and LICENSE integrity passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
