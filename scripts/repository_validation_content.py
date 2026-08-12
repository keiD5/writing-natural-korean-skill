"""Scan public content and validate the social-preview binary asset."""

from __future__ import annotations

from re import ASCII, IGNORECASE, Pattern
from re import compile as re_compile
from typing import TYPE_CHECKING

from scripts.repository_validation_checks import relative_path, repository_paths
from scripts.repository_validation_models import (
    PUBLIC_TEXT_NAMES,
    PUBLIC_TEXT_SUFFIXES,
    Issue,
)

if TYPE_CHECKING:
    from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_HEADER_LENGTH = 24
SOCIAL_PREVIEW_SIZE = (1280, 640)
TEXT_LEAK_PATTERNS: tuple[tuple[str, Pattern[str]], ...] = (
    (
        "email address",
        re_compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    ),
    (
        "local absolute path",
        re_compile(r"(?<![A-Za-z0-9])/(?:Users|home|private|var|tmp)/[^\s`]+"),
    ),
    (
        "Windows local path",
        re_compile(r"\b[A-Za-z]:\\(?:Users|home)\\[^\s`]+", IGNORECASE),
    ),
    (
        "credential-shaped value",
        re_compile(
            r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b"
        ),
    ),
    (
        "IP-shaped value",
        re_compile(
            r"(?<![\d.])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)(?![\d.])"
        ),
    ),
)
BINARY_LEAK_PATTERNS: tuple[tuple[str, Pattern[bytes]], ...] = (
    (
        "email address",
        re_compile(rb"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", ASCII),
    ),
    (
        "local absolute path",
        re_compile(rb"(?<![A-Za-z0-9])/(?:Users|home|private|var|tmp)/[^\s`]+", ASCII),
    ),
    (
        "Windows local path",
        re_compile(rb"\b[A-Za-z]:\\(?:Users|home)\\[^\s`]+", IGNORECASE | ASCII),
    ),
    (
        "credential-shaped value",
        re_compile(
            rb"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b",
            ASCII,
        ),
    ),
    (
        "IP-shaped value",
        re_compile(
            rb"(?<![\d.])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)(?![\d.])",
            ASCII,
        ),
    ),
)


def public_text_path(path: Path) -> bool:
    """Return whether a published file is expected to decode as UTF-8 text."""
    return path.suffix in PUBLIC_TEXT_SUFFIXES or path.name in PUBLIC_TEXT_NAMES


def text_matches(path: Path) -> list[str]:
    """Return match categories without exposing potentially sensitive values."""
    content = path.read_text(encoding="utf-8")
    return [name for name, pattern in TEXT_LEAK_PATTERNS if pattern.search(content)]


def binary_matches(path: Path) -> list[str]:
    """Return binary ASCII leak categories without exposing matched values."""
    content = path.read_bytes()
    return [name for name, pattern in BINARY_LEAK_PATTERNS if pattern.search(content)]


def check_public_content(root: Path) -> list[Issue]:
    """Scan every public text or binary file for leak shapes."""
    issues: list[Issue] = []
    for path in repository_paths(root):
        if not path.is_file():
            continue
        try:
            matches = (
                text_matches(path) if public_text_path(path) else binary_matches(path)
            )
        except (OSError, UnicodeDecodeError) as error:
            issues.append(
                Issue(relative_path(root, path), f"Cannot scan content: {error}")
            )
            continue
        issues.extend(
            Issue(relative_path(root, path), f"Contains {name}.") for name in matches
        )
    return issues


def check_social_preview(root: Path) -> list[Issue]:
    """Require a readable 1280 by 640 PNG social preview."""
    path = root / "assets/social-preview.png"
    if not path.is_file():
        return []
    try:
        header = path.read_bytes()[:PNG_HEADER_LENGTH]
    except OSError as error:
        return [Issue(path.relative_to(root), f"Cannot read social preview: {error}")]
    valid_header = (
        len(header) == PNG_HEADER_LENGTH
        and header[:8] == PNG_SIGNATURE
        and header[12:16] == b"IHDR"
    )
    if not valid_header:
        return [
            Issue(
                path.relative_to(root), "Social preview is not a readable PNG header."
            )
        ]
    dimensions = (
        int.from_bytes(header[16:20], "big"),
        int.from_bytes(header[20:24], "big"),
    )
    if dimensions != SOCIAL_PREVIEW_SIZE:
        return [
            Issue(
                path.relative_to(root),
                "Social preview must be exactly 1280 by 640 pixels.",
            )
        ]
    return []
