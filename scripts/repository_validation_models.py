"""Stable validation contracts and release-policy constants."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from types import MappingProxyType
from typing import TYPE_CHECKING, Final

if TYPE_CHECKING:
    from collections.abc import Mapping

HASH_MANIFEST: Final = Path("tests/core-hashes.sha256")
SKILL_NAME: Final = "writing-natural-korean"
CORE_HASHES: Final[Mapping[Path, str]] = MappingProxyType(
    {
        Path(
            "SKILL.md"
        ): "2bb0789cedad43c18c83df7e4e999f3909bde3e38f5da80187afe728844b35cb",
        Path(
            "agents/openai.yaml"
        ): "e7d45b57d3cf5a8861924947985e8c94dbb3763ac55ac9383983adf2721c000f",
        Path(
            "references/meaning.md"
        ): "4ef1cb58901343d63a7e1714a8d40b4eed38dd6c14dc570c5e7c631eb664acf5",
        Path(
            "references/privacy.md"
        ): "e840ce051d36f05bc3cb0ebd45e8a29347a1b27511df34dbc87a0f0680b8f662",
        Path(
            "references/reconstruction.md"
        ): "67a72d31551e9ab589e0a15430dc25a7980a7d9cbc8285301e7d2eeac6546933",
        Path(
            "references/voice.md"
        ): "64c96aefb7f17544dcfaf5766e40b82081e596e1f410bc6bd19a4ce47c42d1ec",
    }
)
CORE_FILES: Final = tuple(CORE_HASHES)
EXPECTED_DOCUMENTS: Final = (
    Path(".gitignore"),
    Path("LICENSE"),
    Path("README.md"),
    Path("README.en.md"),
    Path("CHANGELOG.md"),
    Path("CONTRIBUTING.md"),
    Path("SECURITY.md"),
    Path("SUPPORT.md"),
    Path("docs/INSTALL.md"),
    Path("docs/INSTALL.en.md"),
    Path("docs/VALIDATION.md"),
    Path("docs/VALIDATION.en.md"),
    Path("examples/README.md"),
    Path("examples/README.en.md"),
    Path("assets/social-preview.png"),
    Path(".github/ISSUE_TEMPLATE/bug_report.yml"),
    Path(".github/ISSUE_TEMPLATE/feature_request.yml"),
    Path(".github/ISSUE_TEMPLATE/config.yml"),
    Path(".github/PULL_REQUEST_TEMPLATE.md"),
    Path(".github/workflows/validate.yml"),
    Path("pyproject.toml"),
    Path("uv.lock"),
    Path("scripts/repository_validation.py"),
    Path("scripts/repository_validation_checks.py"),
    Path("scripts/repository_validation_content.py"),
    Path("scripts/repository_validation_install.py"),
    Path("scripts/repository_validation_models.py"),
    Path("scripts/__init__.py"),
    Path("scripts/validate_repository.py"),
    Path("tests/test_repository.py"),
)
BILINGUAL_PAIRS: Final = (
    (Path("README.md"), Path("README.en.md")),
    (Path("docs/INSTALL.md"), Path("docs/INSTALL.en.md")),
    (Path("docs/VALIDATION.md"), Path("docs/VALIDATION.en.md")),
    (Path("examples/README.md"), Path("examples/README.en.md")),
)
IGNORED_DIRECTORIES: Final = frozenset(
    {".git", ".omo", ".pytest_cache", ".superpowers", ".venv", "__pycache__"}
)
PUBLIC_TEXT_SUFFIXES: Final = frozenset(
    {".lock", ".md", ".py", ".toml", ".txt", ".yaml", ".yml"}
)
PUBLIC_TEXT_NAMES: Final = frozenset({".gitignore", "LICENSE"})


@dataclass(frozen=True, slots=True)
class Issue:
    """One failed public repository contract."""

    path: Path
    message: str


@dataclass(frozen=True, slots=True)
class ValidationResult:
    """The complete outcome of a repository validation run."""

    issues: tuple[Issue, ...]

    @property
    def ok(self) -> bool:
        """Return whether every validation check passed."""
        return not self.issues
