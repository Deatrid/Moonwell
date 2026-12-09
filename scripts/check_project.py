#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Deatrid
# SPDX-License-Identifier: GPL-3.0-only
"""Validate Moonwell's repository inventory, SPDX metadata, Markdown, and license text."""
from __future__ import annotations

import argparse
import hashlib
from datetime import date
import re
import subprocess
import sys
import tomllib
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
POLICY = "SPDX_POLICY.toml"
ASSET_REGISTRY = "ASSET_PROVENANCE.toml"
PROJECT_LICENSE = "GPL-3.0-only"
LICENSE_SHA256 = "fb981668c18a279e285fc4d83fba1e836cc84dd4daa73c9697d3cfd2d8aca6e0"
ASSET_REGISTRY_VERSION = 3

MEDIA_CATEGORY_PATHS = {
    "icon": ("assets/graphics/icons/",),
    "texture": ("assets/graphics/textures/",),
    "illustration": ("assets/graphics/illustrations/",),
    "motion": ("assets/motion/",),
    "ui-sound": ("assets/audio/ui/",),
}
MEDIA_ASSET_ROOTS = ("assets/", "repository-page/assets/")
REPOSITORY_PAGE_BANNER_ASSETS = frozenset({
    "repository-page/assets/moonwell-repository-banner.svg",
    "repository-page/assets/banner/layers/01-atmosphere.svg",
    "repository-page/assets/banner/layers/02-celestial.svg",
    "repository-page/assets/banner/layers/03-wordmark.svg",
    "repository-page/assets/banner/layers/04-distant-landscape.svg",
    "repository-page/assets/banner/layers/05-old-tree.svg",
    "repository-page/assets/banner/layers/06-stone-well.svg",
    "repository-page/assets/banner/layers/07-water-reflection.svg",
    "repository-page/assets/banner/layers/08-foreground.svg",
})
MEDIA_CATEGORY_TYPES = {
    "icon": {"vector-image", "raster-image"},
    "texture": {"raster-image"},
    "illustration": {"vector-image", "raster-image"},
    "motion": {"animation"},
    "ui-sound": {"audio"},
}

# Common media formats must follow the media-system asset layout. Binary files
# are checked separately so uncommon formats are covered without fixing codecs.
MEDIA_FILE_EXTENSIONS = {
    ".aac", ".aif", ".aiff", ".apng", ".avif", ".avi", ".bmp", ".flac",
    ".gif", ".heic", ".heif", ".ico", ".jpeg", ".jpg", ".m4a", ".m4v",
    ".mid", ".midi", ".mkv", ".mov", ".mp3", ".mp4", ".oga", ".ogg",
    ".ogv", ".opus", ".png", ".svg", ".svgz", ".tif", ".tiff", ".wav",
    ".webm", ".webp", ".wmv",
}

REQUIRED = {
    ".editorconfig",
    "LICENSE",
    POLICY,
    ASSET_REGISTRY,
    "requirements-doc-checks.txt",
    "README.md",
    "README.en-US.md",
    "index.html",
    "tests/test_project_landing.py",
    "docs/PROJECT_PRINCIPLES.md",
    "docs/en-US/PROJECT_PRINCIPLES.md",
    "docs/PROJECT_STRUCTURE.md",
    "docs/en-US/PROJECT_STRUCTURE.md",
    "docs/QUALITY_ASSURANCE.md",
    "docs/en-US/QUALITY_ASSURANCE.md",
    "docs/VALIDATION_POLICY.md",
    "docs/en-US/VALIDATION_POLICY.md",
    "docs/SPDX_POLICY.md",
    "docs/en-US/SPDX_POLICY.md",
    "docs/CI_TRUST_MODEL.md",
    "docs/en-US/CI_TRUST_MODEL.md",
    "docs/ASSET_PROVENANCE.md",
    "docs/en-US/ASSET_PROVENANCE.md",
    "docs/MEDIA_SYSTEM.md",
    "docs/en-US/MEDIA_SYSTEM.md",
    "docs/DEVELOPMENT.md",
    "docs/en-US/DEVELOPMENT.md",
    "docs/DECISION_LOG.md",
    "docs/en-US/DECISION_LOG.md",
    "examples/overview/index.html",
    "examples/overview/styles.css",
    "examples/overview/app.js",
    "scripts/check_project.py",
    "tests/test_check_project.py",
    "tests/test_overview.py",
    ".github/workflows/project-validation.yml",
}

PAIRS = (
    ("README.md", "README.en-US.md"),
)

# Keys are exact paths of Russian Markdown documents. Each exception requires
# a rationale and is valid only while the referenced document exists.
LOCALIZATION_EXCEPTIONS: dict[str, str] = {}

HASH_EXT = {
    ".bash", ".cfg", ".conf", ".desktop", ".env", ".ini",
    ".py", ".service", ".sh", ".toml", ".yaml", ".yml",
}
HTML_EXT = {".htm", ".html", ".md", ".svg", ".xml"}
C_EXT = {
    ".c", ".cc", ".cpp", ".go", ".h", ".hpp", ".java",
    ".js", ".jsx", ".php", ".rs", ".scss", ".ts", ".tsx",
}
HASH_NAMES = {
    ".editorconfig", ".gitattributes", ".gitignore",
    "Dockerfile", "Makefile", "requirements-doc-checks.txt",
}
TAG_RE = re.compile(r"SPDX-([A-Za-z][A-Za-z0-9-]*):\s*(\S(?:.*\S)?)")
ALLOWED_TAGS = {
    "FileCopyrightText", "License-Identifier",
    "FileContributor", "FileComment", "FileNotice",
}
ERRORS: list[str] = []


def fail(message: str) -> None:
    ERRORS.append(message)


def safe_path(root: Path, path: str) -> Path | None:
    """Resolve a repository-relative path without accepting symlink traversal."""
    candidate = root / path
    current = root
    for part in PurePosixPath(path).parts:
        current = current / part
        if current.is_symlink():
            fail(f"{path}: symbolic links are not permitted in validated files or paths")
            return None
    try:
        resolved = candidate.resolve(strict=False)
        resolved.relative_to(root.resolve())
    except (OSError, ValueError):
        fail(f"{path}: path escapes the repository or cannot be resolved safely")
        return None
    return candidate


def read(path: str, root: Path | None = None) -> str | None:
    root = ROOT if root is None else root
    source = safe_path(root, path)
    if source is None:
        return None
    try:
        return source.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        fail(f"{path}: not UTF-8 text; use a matching .license sidecar")
    except OSError as error:
        fail(f"{path}: cannot read file: {error}")
    return None


def inventory(root: Path | None = None) -> list[str]:
    root = ROOT if root is None else root
    command = [
        "git", "-C", str(root), "ls-files",
        "--cached", "--others", "--exclude-standard", "-z",
    ]
    try:
        result = subprocess.run(command, check=True, capture_output=True)
    except (OSError, subprocess.CalledProcessError) as error:
        raise RuntimeError(f"cannot inventory Git files: {error}") from error
    encoding = sys.getfilesystemencoding()
    return sorted({
        item.decode(encoding, "surrogateescape")
        for item in result.stdout.split(b"\0") if item
    })


def style(path: str) -> str | None:
    item = PurePosixPath(path)
    if item.name in HASH_NAMES or item.suffix.lower() in HASH_EXT:
        return "hash"
    if item.suffix.lower() in HTML_EXT:
        return "html"
    if item.suffix.lower() == ".css":
        return "css"
    if item.suffix.lower() in C_EXT:
        return "c"
    return None


def leading_header(content: str, kind: str) -> str | None:
    content = content.removeprefix("\ufeff")
    if kind == "html":
        match = re.match(r"\A\s*<!--(.*?)-->", content, re.S)
        return match.group(1) if match else None

    if kind in {"c", "css"}:
        match = re.match(r"\A\s*/\*(.*?)\*/", content, re.S)
        if match:
            return match.group(1)
        if kind == "css":
            return None
        collected: list[str] = []
        started = False
        for line in content.splitlines():
            value = line.lstrip()
            if value.startswith("//"):
                started = True
                collected.append(value[2:].lstrip())
            elif started and not value:
                collected.append("")
            else:
                break
        return "\n".join(collected) if started else None

    if kind == "hash":
        lines = content.splitlines()
        index = 1 if lines and lines[0].startswith("#!") else 0
        while index < len(lines) and not lines[index].strip():
            index += 1
        collected = []
        started = False
        for line in lines[index:]:
            value = line.lstrip()
            if value.startswith("#"):
                started = True
                collected.append(value[1:].lstrip())
            elif started and not value:
                collected.append("")
            else:
                break
        return "\n".join(collected) if started else None
    return None


def parse_tags(header: str, path: str) -> dict[str, list[str]]:
    tags: dict[str, list[str]] = {}
    for raw in header.splitlines():
        line = raw.strip().removeprefix("*").strip()
        if "SPDX-" not in line:
            continue
        match = TAG_RE.fullmatch(line)
        if not match:
            fail(f"{path}: malformed SPDX tag: {line}")
            continue
        name, value = match.groups()
        if name not in ALLOWED_TAGS:
            fail(f"{path}: unsupported SPDX tag SPDX-{name}")
            continue
        tags.setdefault(name, []).append(value)

    if not tags.get("FileCopyrightText"):
        fail(f"{path}: missing SPDX-FileCopyrightText")
    if len(tags.get("License-Identifier", [])) != 1:
        fail(f"{path}: exactly one SPDX-License-Identifier is required")
    return tags


def validate_expression(expression: str, path: str) -> None:
    try:
        from license_expression import get_spdx_licensing
        get_spdx_licensing().parse(expression, validate=True, strict=True)
    except ImportError:
        fail(f"{path}: install pinned SPDX parser dependencies from requirements-doc-checks.txt")
    except Exception as error:
        fail(f"{path}: invalid SPDX License Expression {expression!r}: {error}")


def check_tags(
    tags: dict[str, list[str]],
    path: str,
    third_party: dict | None = None,
    expected_copyright: list[str] | None = None,
) -> None:
    licenses = tags.get("License-Identifier", [])
    if len(licenses) != 1:
        return
    expression = licenses[0]
    expected = third_party["license"] if third_party else PROJECT_LICENSE
    if expression != expected:
        fail(f"{path}: expected SPDX license {expected!r}, found {expression!r}")
    validate_expression(expression, path)
    actual = sorted(tags.get("FileCopyrightText", []))
    if third_party:
        expected_notices = sorted(third_party["copyright"])
        if actual != expected_notices:
            fail(f"{path}: SPDX-FileCopyrightText does not match registered third-party notices")
    elif expected_copyright is not None:
        if actual != sorted(expected_copyright):
            fail(f"{path}: SPDX-FileCopyrightText does not match ASSET_PROVENANCE.toml")


def normalized_registry_path(path: str) -> bool:
    item = PurePosixPath(path)
    return (
        bool(path)
        and not item.is_absolute()
        and ".." not in item.parts
        and "." not in item.parts
        and item.as_posix() == path
        and "\\" not in path
        and not any(char in path for char in "*?[]")
    )


def load_policy(paths: set[str], root: Path | None = None) -> dict[str, dict]:
    raw = read(POLICY, root)
    if raw is None:
        return {}
    try:
        data = tomllib.loads(raw)
    except tomllib.TOMLDecodeError as error:
        fail(f"{POLICY}: invalid TOML: {error}")
        return {}

    if set(data) - {"version", "project_license", "asset_manifest", "files"}:
        fail(f"{POLICY}: unsupported root keys")
    version = data.get("version")
    if type(version) is not int or version != 1:
        fail(f"{POLICY}: version must be the integer 1")
    if data.get("project_license") != PROJECT_LICENSE:
        fail(f"{POLICY}: project_license must be exactly {PROJECT_LICENSE}")
    if data.get("asset_manifest") != ASSET_REGISTRY:
        fail(f"{POLICY}: asset_manifest must be exactly {ASSET_REGISTRY}")

    entries = data.get("files", {})
    if not isinstance(entries, dict):
        fail(f"{POLICY}: files must be a TOML table")
        return {}

    result: dict[str, dict] = {}
    for path, entry in entries.items():
        if not normalized_registry_path(path):
            fail(f"{POLICY}: non-normalized or wildcard path: {path}")
            continue
        if path.endswith(".license"):
            fail(f"{POLICY}: sidecar metadata files must not have registry entries: {path}")
            continue
        if path not in paths or not isinstance(entry, dict):
            fail(f"{POLICY}: registered path missing from inventory or invalid entry: {path}")
            continue

        kind = entry.get("classification")
        reason = entry.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            fail(f"{POLICY}: {path} requires a reason")
            continue

        if kind == "license-text":
            if path != "LICENSE" or set(entry) != {"classification", "reason"}:
                fail(f"{POLICY}: only root LICENSE may use license-text classification")
                continue
            result[path] = entry
            continue

        required = {"classification", "reason", "source", "license", "copyright"}
        if kind != "third-party" or set(entry) != required:
            fail(f"{POLICY}: invalid third-party entry for {path}")
            continue

        source = urlsplit(entry["source"]) if isinstance(entry["source"], str) else None
        notices = entry["copyright"]
        if not source or source.scheme != "https" or not source.netloc:
            fail(f"{POLICY}: {path} requires an HTTPS source")
            continue
        if not isinstance(entry["license"], str) or not entry["license"].strip():
            fail(f"{POLICY}: {path} requires a license expression")
            continue
        if (
            not isinstance(notices, list)
            or not notices
            or any(not isinstance(item, str) or not item.strip() for item in notices)
        ):
            fail(f"{POLICY}: {path} requires non-empty copyright notices")
            continue

        validate_expression(entry["license"], f"{POLICY}:{path}")
        result[path] = entry

    if result.get("LICENSE", {}).get("classification") != "license-text":
        fail(f"{POLICY}: root LICENSE requires an explicit license-text entry")
    return result



def check_asset_registry(paths: list[str], root: Path | None = None) -> None:
    """Validate every admitted asset and reject unregistered files under approved asset roots."""
    root = ROOT if root is None else root
    known = set(paths)
    for path in sorted(known):
        if path.endswith(".license"):
            continue
        suffix = PurePosixPath(path).suffix.lower()
        if suffix in MEDIA_FILE_EXTENSIONS and not any(path.startswith(prefix) for prefix in MEDIA_ASSET_ROOTS):
            fail(f"{path}: media files must be stored under assets/ or repository-page/assets/ and registered in {ASSET_REGISTRY}")
    raw = read(ASSET_REGISTRY, root)
    if raw is None:
        return
    try:
        data = tomllib.loads(raw)
    except tomllib.TOMLDecodeError as error:
        fail(f"{ASSET_REGISTRY}: invalid TOML: {error}")
        return

    if set(data) != {"version", "assets"}:
        fail(f"{ASSET_REGISTRY}: only version and assets root keys are allowed")
    if type(data.get("version")) is not int or data.get("version") != ASSET_REGISTRY_VERSION:
        fail(f"{ASSET_REGISTRY}: version must be the integer {ASSET_REGISTRY_VERSION}")

    entries = data.get("assets")
    if not isinstance(entries, list):
        fail(f"{ASSET_REGISTRY}: assets must be an array of tables")
        return

    policy = load_policy(known, root)
    required = {
        "id", "path", "kind", "media_type", "category", "creator",
        "rights_holder", "copyright", "created_or_obtained", "purpose",
        "origin", "status",
    }
    optional = {"attribution", "notes"}
    seen_ids: set[str] = set()
    seen_paths: set[str] = set()

    for index, entry in enumerate(entries):
        label = f"{ASSET_REGISTRY}: asset entry {index + 1}"
        if not isinstance(entry, dict) or not required.issubset(entry) or set(entry) - required - optional:
            fail(f"{label}: required fields or allowed fields do not match the schema")
            continue

        asset_id = entry["id"]
        if (
            not isinstance(asset_id, str)
            or re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,63}", asset_id) is None
            or asset_id in seen_ids
        ):
            fail(f"{label}: id must be a unique lowercase identifier")
            continue
        seen_ids.add(asset_id)

        asset_path = entry["path"]
        if (
            not isinstance(asset_path, str)
            or not normalized_registry_path(asset_path)
            or not any(asset_path.startswith(prefix) for prefix in MEDIA_ASSET_ROOTS)
            or asset_path.endswith(".license")
        ):
            fail(f"{label}: path must be a normalized file path under an approved media asset root")
            continue
        if asset_path in seen_paths:
            fail(f"{label}: asset path is registered more than once: {asset_path}")
            continue
        seen_paths.add(asset_path)

        source_path = safe_path(root, asset_path)
        if asset_path not in known or source_path is None or not source_path.is_file():
            fail(f"{label}: asset must exist in Git inventory as a regular non-symlink file")
            continue

        kind = entry["kind"]
        if not isinstance(kind, str) or kind not in {"original", "third-party"}:
            fail(f"{label}: kind must be original or third-party")
            continue

        category = entry["category"]
        media_type = entry["media_type"]
        if not isinstance(category, str) or category not in MEDIA_CATEGORY_PATHS:
            fail(f"{label}: category must be one of {', '.join(sorted(MEDIA_CATEGORY_PATHS))}")
            continue
        if not isinstance(media_type, str) or media_type not in MEDIA_CATEGORY_TYPES[category]:
            allowed = ", ".join(sorted(MEDIA_CATEGORY_TYPES[category]))
            fail(f"{label}: media_type is incompatible with category {category!r}; expected {allowed}")
            continue
        allowed_directories = MEDIA_CATEGORY_PATHS[category]
        matches_standard_directory = any(asset_path.startswith(prefix) for prefix in allowed_directories)
        matches_repository_banner_allowlist = (
            category == "illustration" and asset_path in REPOSITORY_PAGE_BANNER_ASSETS
        )
        if not matches_standard_directory and not matches_repository_banner_allowlist:
            expected_directories = " or ".join(allowed_directories)
            if category == "illustration":
                expected_directories += " or an explicitly allowlisted repository-page banner asset"
            fail(f"{label}: asset path does not match category {category!r}; expected {expected_directories}")

        created_or_obtained = entry["created_or_obtained"]
        if not isinstance(created_or_obtained, str):
            fail(f"{label}: created_or_obtained must be an ISO date in YYYY-MM-DD format")
        else:
            try:
                parsed_date = date.fromisoformat(created_or_obtained)
            except ValueError:
                fail(f"{label}: created_or_obtained must be an ISO date in YYYY-MM-DD format")
            else:
                if parsed_date.isoformat() != created_or_obtained:
                    fail(f"{label}: created_or_obtained must use exact YYYY-MM-DD format")

        for field in ("creator", "rights_holder", "purpose"):
            value = entry[field]
            if not isinstance(value, str) or not value.strip():
                fail(f"{label}: {field} must be a non-empty string")

        copyright_notices = entry["copyright"]
        copyright_valid = (
            isinstance(copyright_notices, list)
            and bool(copyright_notices)
            and all(isinstance(item, str) and item.strip() for item in copyright_notices)
        )
        if not copyright_valid:
            fail(f"{label}: copyright must be a non-empty list of SPDX-FileCopyrightText notices")

        if entry["status"] != "approved":
            fail(f"{label}: only approved assets may be present in the public repository")

        for field in optional:
            value = entry.get(field)
            if value is not None and not isinstance(value, str):
                fail(f"{label}: optional field {field} must be a string")

        origin = entry["origin"]
        policy_entry = policy.get(asset_path)
        if kind == "original":
            if origin != "created-internally":
                fail(f"{label}: original assets must use origin = created-internally")
            if policy_entry and policy_entry.get("classification") == "third-party":
                fail(f"{label}: original asset conflicts with a third-party SPDX entry")
        else:
            parsed = urlsplit(origin) if isinstance(origin, str) else None
            if not parsed or parsed.scheme != "https" or not parsed.netloc:
                fail(f"{label}: third-party origin must be an HTTPS URL")
            if not policy_entry or policy_entry.get("classification") != "third-party":
                fail(f"{label}: third-party asset requires an exact third-party entry in {POLICY}")
            else:
                if policy_entry.get("source") != origin:
                    fail(f"{label}: origin does not match the HTTPS source in {POLICY}")
                if (
                    copyright_valid
                    and isinstance(policy_entry.get("copyright"), list)
                    and sorted(copyright_notices) != sorted(policy_entry["copyright"])
                ):
                    fail(f"{label}: copyright notices do not match {POLICY}")

    unregistered = sorted(
        path for path in known
        if any(path.startswith(prefix) for prefix in MEDIA_ASSET_ROOTS)
        and not path.endswith(".license") and path not in seen_paths
    )
    for path in unregistered:
        fail(f"{path}: asset is missing from {ASSET_REGISTRY}")



def check_spdx(paths: list[str], root: Path | None = None) -> None:
    root = ROOT if root is None else root
    known = set(paths)
    policy = load_policy(known, root)
    asset_copyrights: dict[str, list[str]] = {}
    manifest = read(ASSET_REGISTRY, root) if ASSET_REGISTRY in known else None
    if manifest is not None:
        try:
            manifest_data = tomllib.loads(manifest)
        except tomllib.TOMLDecodeError:
            manifest_data = {}
        records = manifest_data.get("assets", [])
        if isinstance(records, list):
            for record in records:
                if (
                    isinstance(record, dict)
                    and isinstance(record.get("path"), str)
                    and isinstance(record.get("copyright"), list)
                    and all(isinstance(item, str) for item in record["copyright"])
                ):
                    asset_copyrights[record["path"]] = record["copyright"]
    sidecars: dict[str, str] = {}

    for path in paths:
        if not path.endswith(".license"):
            continue
        target = path[:-8]
        if target.endswith(".license"):
            fail(f"{path}: nested .license sidecars are not supported")
        elif not target or target not in known:
            fail(f"{path}: orphan .license sidecar")
        else:
            sidecars[target] = path

    for path in paths:
        if path.endswith(".license"):
            source = safe_path(root, path)
            if source is not None and not source.is_file():
                fail(f"{path}: sidecar is not a regular file")
            continue

        source = safe_path(root, path)
        if source is None:
            continue
        if not source.is_file():
            fail(f"{path}: not a regular file")
            continue

        entry = policy.get(path)
        classification = entry.get("classification", "project") if entry else "project"
        if classification == "license-text":
            if path != "LICENSE" or path in sidecars:
                fail(f"{path}: invalid license-text exception")
            continue

        sidecar = sidecars.get(path)
        kind = style(path)
        tags = None

        if kind:
            try:
                content = source.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                content = None
            if content is not None:
                header = leading_header(content, kind)
                if header is not None:
                    if sidecar:
                        fail(f"{path}: both inline metadata and sidecar are present")
                    else:
                        tags = parse_tags(header, path)

        if tags is None:
            if not sidecar:
                message = (
                    f"unsupported format; add {path}.license"
                    if kind is None
                    else "missing leading SPDX header or sidecar"
                )
                fail(f"{path}: {message}")
                continue
            metadata_source = safe_path(root, sidecar)
            if metadata_source is None:
                continue
            if not metadata_source.is_file():
                fail(f"{sidecar}: sidecar must be a regular file")
                continue
            metadata = read(sidecar, root)
            if metadata is None:
                continue
            tags = parse_tags(metadata, sidecar)
            metadata_path = sidecar
        else:
            metadata_path = path

        if classification == "third-party":
            if not entry or not entry.get("source"):
                fail(f"{path}: incomplete third-party registry entry")
                continue
            check_tags(tags, metadata_path, entry)
        else:
            check_tags(
                tags,
                metadata_path,
                expected_copyright=asset_copyrights.get(path),
            )


def markdown_without_fences(content: str) -> str:
    content = re.sub(r"<!--.*?-->", "", content, flags=re.S)
    output: list[str] = []
    in_fence = False
    marker = ""
    length = 0
    fence_pattern = r"^\s{0,3}(" + chr(96) + r"{3,}|~{3,})"
    for line in content.splitlines():
        match = re.match(fence_pattern, line)
        if match:
            token = match.group(1)
            if not in_fence:
                in_fence, marker, length = True, token[0], len(token)
            elif token[0] == marker and len(token) >= length:
                in_fence = False
            continue
        if not in_fence:
            output.append(line)
    return "\n".join(output)


def heading_signature(content: str) -> list[tuple[int, str | None]]:
    result = []
    for line in markdown_without_fences(content).splitlines():
        match = re.match(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if match:
            number = re.match(r"(\d+)\.", match.group(2))
            result.append((len(match.group(1)), number.group(1) if number else None))
    return result


def discover_document_localization_pairs(
    paths: list[str],
    exceptions: dict[str, str] | None = None,
) -> list[tuple[str, str]]:
    known = set(paths)
    exceptions = LOCALIZATION_EXCEPTIONS if exceptions is None else exceptions
    valid_exceptions: set[str] = set()

    for exception_path, reason in exceptions.items():
        if (
            not isinstance(exception_path, str)
            or not exception_path.startswith("docs/")
            or exception_path.startswith("docs/en-US/")
            or PurePosixPath(exception_path).suffix.lower() != ".md"
            or PurePosixPath(exception_path).as_posix() != exception_path
        ):
            fail(f"invalid localization exception path: {exception_path}")
            continue
        if not isinstance(reason, str) or not reason.strip():
            fail(f"{exception_path}: localization exception must have a non-empty rationale")
            continue
        if exception_path not in known:
            fail(f"{exception_path}: stale localization exception refers to a missing document")
            continue
        valid_exceptions.add(exception_path)

    pairs: set[tuple[str, str]] = set()
    for path in sorted(known):
        if not path.startswith("docs/") or PurePosixPath(path).suffix.lower() != ".md":
            continue
        if path.startswith("docs/en-US/"):
            relative = path[len("docs/en-US/"):]
        else:
            relative = path[len("docs/"):]
        russian = f"docs/{relative}"
        english = f"docs/en-US/{relative}"

        if russian in valid_exceptions:
            if russian in known and english in known:
                pairs.add((russian, english))
            continue

        if russian not in known or english not in known:
            fail(f"{russian} and {english}: localization pair is incomplete")
            continue
        pairs.add((russian, english))

    return sorted(pairs)


def check_readme_language_routing(paths: list[str], root: Path) -> None:
    """Require landing pages to link only to their own documentation edition."""
    known = set(paths)
    root_resolved = root.resolve()
    landing_pages = (
        ("README.md", "README.en-US.md", "Russian"),
        ("README.en-US.md", "README.md", "English"),
    )
    for page, switch_target, locale in landing_pages:
        if page not in known:
            continue
        content = read(page, root)
        if content is None:
            continue

        visible = markdown_without_fences(content)
        raw_targets = re.findall(r"\]\(([^)]+)\)", visible)
        raw_targets.extend(re.findall(r'href="([^"]+)"', visible))
        targets: list[str] = []
        for raw_target in raw_targets:
            target = raw_target.strip().strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue

            candidate = (root / page).parent / unquote(parsed.path)
            try:
                normalized = candidate.resolve(strict=False).relative_to(root_resolved).as_posix()
            except (OSError, ValueError):
                # The general Markdown link checker reports paths outside the repository.
                continue
            targets.append(normalized)

        if switch_target not in targets:
            fail(f"{page}: missing language switch link to {switch_target}")

        for target in targets:
            if locale == "Russian" and target.startswith("docs/en-US/"):
                fail(f"{page}: Russian landing page must link to Russian documentation, not {target}")
            elif (
                locale == "English"
                and target.startswith("docs/")
                and not target.startswith("docs/en-US/")
            ):
                fail(f"{page}: English landing page must link to English documentation, not {target}")


def check_document_language_routing(paths: list[str], root: Path) -> None:
    """Keep document links in their own language edition, except the edition switch."""
    known = set(paths)
    root_resolved = root.resolve()

    for path in sorted(known):
        if not path.startswith("docs/") or PurePosixPath(path).suffix.lower() != ".md":
            continue

        is_english = path.startswith("docs/en-US/")
        relative = path[len("docs/en-US/"):] if is_english else path[len("docs/"):]
        paired_document = f"docs/{relative}" if is_english else f"docs/en-US/{relative}"
        content = read(path, root)
        if content is None:
            continue

        visible = markdown_without_fences(content)
        switch_labels = (
            ("russian edition", "русская версия", "русская редакция")
            if is_english
            else ("english edition", "английская версия", "английская редакция")
        )

        for line_number, line in enumerate(visible.splitlines(), start=1):
            for match in re.finditer(r"\]\(([^)]+)\)", line):
                raw_target = match.group(1).strip().strip("<>")
                parsed = urlsplit(raw_target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue

                candidate = (root / path).parent / unquote(parsed.path)
                try:
                    target_path = candidate.resolve(strict=False).relative_to(root_resolved).as_posix()
                except (OSError, ValueError):
                    # The general Markdown link checker reports escaping paths.
                    continue

                crosses_language = (
                    target_path.startswith("docs/en-US/")
                    if not is_english
                    else target_path.startswith("docs/") and not target_path.startswith("docs/en-US/")
                )
                if not crosses_language:
                    continue

                label_start = line.rfind("[", 0, match.start())
                line_prefix = line[:label_start if label_start >= 0 else match.start()].casefold()
                is_explicit_switch = (
                    target_path == paired_document
                    and any(label in line_prefix for label in switch_labels)
                )
                if not is_explicit_switch:
                    edition = "Russian" if is_english else "English"
                    fail(
                        f"{path}:{line_number}: document link crosses into the {edition} "
                        "documentation edition; use the labelled edition switch only"
                    )


def check_markdown(
    paths: list[str],
    root: Path | None = None,
    pairs: tuple[tuple[str, str], ...] = PAIRS,
) -> None:
    root = ROOT if root is None else root
    known = set(paths)
    root_resolved = root.resolve()

    for path in paths:
        if PurePosixPath(path).suffix.lower() != ".md":
            continue
        content = read(path, root)
        if content is None:
            continue
        visible = markdown_without_fences(content)
        lines = visible.splitlines()
        for index, line in enumerate(lines):
            if not re.match(r"^\s{0,3}#{1,6}\s+", line):
                continue
            if index and lines[index - 1].strip():
                fail(f"{path}:{index + 1}: blank line required before Markdown heading")

        for raw_target in re.findall(r"\]\(([^)]+)\)", visible):
            target = raw_target.strip().strip("<>")
            if not target or target.startswith("#"):
                continue
            parsed = urlsplit(target)
            if parsed.scheme in {"http", "https", "mailto"}:
                continue
            if parsed.scheme or parsed.netloc:
                fail(f"{path}: unsupported or protocol-relative link target: {target}")
                continue
            local_path = unquote(parsed.path)
            if not local_path:
                continue
            candidate = root / path
            candidate = candidate.parent / local_path
            try:
                resolved = candidate.resolve(strict=False)
                resolved.relative_to(root_resolved)
            except (OSError, ValueError):
                fail(f"{path}: local link escapes repository: {target}")
                continue
            if candidate.is_symlink():
                fail(f"{path}: local link resolves through a symbolic link: {target}")
            elif not candidate.is_file():
                fail(f"{path}: local link target does not exist as a file: {target}")

    all_pairs = list(pairs) + discover_document_localization_pairs(paths)
    check_readme_language_routing(paths, root)
    check_document_language_routing(paths, root)

    for russian, english in sorted(set(all_pairs)):
        if russian not in known or english not in known:
            fail(f"{russian} and {english}: localization pair is incomplete")
            continue
        left, right = read(russian, root), read(english, root)
        if left is not None and right is not None:
            if heading_signature(left) != heading_signature(right):
                fail(f"{russian} and {english}: heading structure does not match")


def check_license_text(root: Path | None = None) -> None:
    root = ROOT if root is None else root
    source = safe_path(root, "LICENSE")
    if source is None:
        return
    if not source.is_file():
        fail("LICENSE: must be a regular file")
        return
    try:
        content = source.read_bytes()
    except OSError as error:
        fail(f"LICENSE: cannot read file: {error}")
        return

    digest = hashlib.sha256(content).hexdigest()
    if digest != LICENSE_SHA256:
        fail(f"LICENSE: SHA-256 mismatch; expected {LICENSE_SHA256}, found {digest}")
        return

    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        fail("LICENSE: expected UTF-8 text")
        return
    markers = (
        "GNU GENERAL PUBLIC LICENSE",
        "Version 3, 29 June 2007",
        "END OF TERMS AND CONDITIONS",
        "How to Apply These Terms to Your New Programs",
    )
    for marker in markers:
        if marker not in text:
            fail(f"LICENSE: missing expected GPL v3 marker: {marker}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate Moonwell repository inventory, SPDX metadata, and Markdown."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="Git repository tree to validate (defaults to this checkout)",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    ERRORS.clear()

    if not root.is_dir():
        print(f"Project checks failed: repository path does not exist: {root}", file=sys.stderr)
        return 2
    if sys.version_info < (3, 11):
        print("Project checks require Python 3.11 or newer.", file=sys.stderr)
        return 2

    try:
        paths = inventory(root)
    except RuntimeError as error:
        print(f"Project checks failed: {error}", file=sys.stderr)
        return 2

    for missing in sorted(REQUIRED - set(paths)):
        fail(f"required file missing from Git inventory: {missing}")

    check_spdx(paths, root)
    check_asset_registry(paths, root)
    check_markdown(paths, root)
    check_license_text(root)

    if ERRORS:
        print("Project checks failed:")
        for error in ERRORS:
            print(f" - {error}")
        return 1

    print(f"Moonwell repository checks passed for {len(paths)} Git file(s).")
    print("SPDX metadata, localization structure, Markdown links, and root LICENSE are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
