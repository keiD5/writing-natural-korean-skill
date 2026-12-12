"""Independent, machine-consumed repository validation checks."""

from __future__ import annotations

from hashlib import sha256
from pathlib import Path
from re import compile as re_compile
from typing import TYPE_CHECKING

import yaml

from scripts.repository_validation_models import (
    BILINGUAL_PAIRS,
    CORE_FILES,
    CORE_HASHES,
    EXPECTED_DOCUMENTS,
    HASH_MANIFEST,
    IGNORED_DIRECTORIES,
    Issue,
)

if TYPE_CHECKING:
    from collections.abc import Iterator

SHA256_LENGTH = 64
MARKDOWN_LINK = re_compile(r"!?\[[^\]]*\]\((?P<target>[^)]+)\)")
HEADING = re_compile(r"^(?P<level>#{1,6})\s+")
HEADING_TEXT = re_compile(r"^#{1,6}\s+(?P<text>.+?)\s*#*\s*$")
NON_ANCHOR_CHARACTER = re_compile(r"[^\w\-\uAC00-\uD7A3 ]")


def relative_path(root: Path, path: Path) -> Path:
    """Return a stable path relative to the validated repository root."""
    return path.relative_to(root)


def repository_paths(root: Path) -> Iterator[Path]:
    """Yield public repository paths while skipping local coordination artifacts."""
    for path in root.rglob("*"):
        if not set(path.relative_to(root).parts).intersection(IGNORED_DIRECTORIES):
            yield path


def check_expected_documents(root: Path) -> list[Issue]:
    """Require each planned, published release file."""
    return [
        Issue(path, "Expected public-release file is missing.")
        for path in EXPECTED_DOCUMENTS
        if not (root / path).is_file()
    ]


def manifest_hashes(root: Path) -> tuple[dict[Path, str], list[Issue]]:
    """Parse the local manifest without letting it define the trusted baseline."""
    manifest_path = root / HASH_MANIFEST
    if not manifest_path.is_file():
        return {}, [Issue(HASH_MANIFEST, "Core-hash manifest is missing.")]
    entries: dict[Path, str] = {}
    issues: list[Issue] = []
    for line_number, line in enumerate(
        manifest_path.read_text(encoding="utf-8").splitlines(), 1
    ):
        if not line:
            continue
        digest, separator, raw_path = line.partition("  ")
        candidate = Path(raw_path)
        valid = (
            separator
            and len(digest) == SHA256_LENGTH
            and all(character in "0123456789abcdef" for character in digest)
            and not candidate.is_absolute()
            and ".." not in candidate.parts
        )
        if valid:
            entries[candidate] = digest
        else:
            issues.append(
                Issue(HASH_MANIFEST, f"Line {line_number} is not a safe SHA-256 entry.")
            )
    if set(entries) != set(CORE_FILES):
        issues.append(
            Issue(HASH_MANIFEST, "Manifest must list exactly the required core files.")
        )
    return entries, issues


def core_file_hash(path: Path) -> str:
    """Hash a sealed text file after normalizing Git's CRLF checkout conversion."""
    return sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def check_core_hashes(root: Path) -> list[Issue]:
    """Check the manifest and actual files against the pinned skill hashes."""
    manifest, issues = manifest_hashes(root)
    for path, baseline_hash in CORE_HASHES.items():
        if manifest.get(path) != baseline_hash:
            issues.append(
                Issue(HASH_MANIFEST, f"Baseline SHA-256 is wrong for {path}.")
            )
        target = root / path
        if not target.is_file():
            issues.append(Issue(path, "Sealed core file is missing."))
        elif core_file_hash(target) != baseline_hash:
            issues.append(Issue(path, "SHA-256 differs from the pinned skill hash."))
    return issues


def check_yaml(root: Path) -> list[Issue]:
    """Parse every published YAML file."""
    issues: list[Issue] = []
    for path in repository_paths(root):
        if path.is_file() and path.suffix in {".yaml", ".yml"}:
            try:
                yaml.safe_load(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, yaml.YAMLError) as error:
                issues.append(
                    Issue(relative_path(root, path), f"Invalid YAML: {error}")
                )
    return issues


def local_markdown_targets(markdown: str) -> Iterator[tuple[str, str]]:
    """Yield local link destinations and optional fragments."""
    for match in MARKDOWN_LINK.finditer(markdown):
        target = match.group("target").strip().removeprefix("<").removesuffix(">")
        address = target.split(maxsplit=1)[0]
        destination, separator, fragment = address.partition("#")
        if destination and not destination.startswith(
            ("http://", "https://", "mailto:", "tel:")
        ):
            yield destination, fragment if separator else ""


def github_heading_anchors(markdown: str) -> set[str]:
    """Return GitHub-style anchors for headings, including duplicate suffixes."""
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for line in markdown.splitlines():
        match = HEADING_TEXT.match(line)
        if not match:
            continue
        base = NON_ANCHOR_CHARACTER.sub("", match.group("text").lower()).replace(
            " ", "-"
        )
        duplicate_index = counts.get(base, 0)
        counts[base] = duplicate_index + 1
        anchors.add(base if duplicate_index == 0 else f"{base}-{duplicate_index}")
    return anchors


def missing_anchor_issue(
    root: Path, source: Path, target: Path, fragment: str
) -> Issue | None:
    """Return an issue when a linked Markdown heading cannot be resolved."""
    if not (fragment and target.suffix == ".md"):
        return None
    try:
        target_markdown = target.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        return Issue(
            relative_path(root, source), f"Cannot read linked Markdown: {error}"
        )
    if fragment not in github_heading_anchors(target_markdown):
        return Issue(
            relative_path(root, source),
            f"Local link anchor is missing: #{fragment}",
        )
    return None


def check_markdown_links(root: Path) -> list[Issue]:
    """Require local Markdown destinations to resolve inside the repository."""
    issues: list[Issue] = []
    resolved_root = root.resolve()
    for path in repository_paths(root):
        if not (path.is_file() and path.suffix == ".md"):
            continue
        try:
            markdown = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            issues.append(
                Issue(relative_path(root, path), f"Cannot read Markdown: {error}")
            )
            continue
        for destination, fragment in local_markdown_targets(markdown):
            resolved = (path.parent / destination).resolve()
            if not resolved.is_relative_to(resolved_root):
                issues.append(
                    Issue(
                        relative_path(root, path),
                        f"Local link escapes repository: {destination}",
                    )
                )
            elif not resolved.exists():
                issues.append(
                    Issue(
                        relative_path(root, path),
                        f"Local link target is missing: {destination}",
                    )
                )
            elif issue := missing_anchor_issue(root, path, resolved, fragment):
                issues.append(issue)
    return issues


def check_symlinks(root: Path) -> list[Issue]:
    """Reject symbolic links so published content is self-contained."""
    return [
        Issue(relative_path(root, path), "Symbolic links are not allowed.")
        for path in repository_paths(root)
        if path.is_symlink()
    ]


def heading_levels(path: Path) -> tuple[int, ...]:
    """Read heading structure without pinning human wording."""
    return tuple(
        len(match.group("level"))
        for line in path.read_text(encoding="utf-8").splitlines()
        if (match := HEADING.match(line))
    )


def check_bilingual_structure(root: Path) -> list[Issue]:
    """Require paired Korean and English documents to retain matching headings."""
    return [
        Issue(english, "Korean and English heading structures do not match.")
        for korean, english in BILINGUAL_PAIRS
        if (root / korean).is_file()
        and (root / english).is_file()
        and heading_levels(root / korean) != heading_levels(root / english)
    ]
