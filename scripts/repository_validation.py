"""Compose repository checks into the validator's public Python API."""

from __future__ import annotations

from typing import TYPE_CHECKING

from scripts.repository_validation_checks import (
    check_bilingual_structure,
    check_core_hashes,
    check_expected_documents,
    check_markdown_links,
    check_symlinks,
    check_yaml,
)
from scripts.repository_validation_content import (
    check_public_content,
    check_social_preview,
)
from scripts.repository_validation_install import check_native_install_lifecycle
from scripts.repository_validation_models import Issue, ValidationResult

if TYPE_CHECKING:
    from collections.abc import Iterable
    from pathlib import Path


def validate_repository(
    root: Path, *, simulate_install: bool = False
) -> ValidationResult:
    """Run every public repository check and optional temporary-install simulation."""
    checks: tuple[Iterable[Issue], ...] = (
        check_expected_documents(root),
        check_core_hashes(root),
        check_yaml(root),
        check_markdown_links(root),
        check_symlinks(root),
        check_public_content(root),
        check_social_preview(root),
        check_bilingual_structure(root),
    )
    issues = [issue for check in checks for issue in check]
    if simulate_install:
        issues.extend(check_native_install_lifecycle(root))
    return ValidationResult(tuple(issues))
