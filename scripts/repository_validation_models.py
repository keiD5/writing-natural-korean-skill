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
        ): "33d8ef1841a3ff3ec50ff8e92afe0b8bbb65183f464e058cea74ee46315346cf",
        Path(
            "agents/openai.yaml"
        ): "777b22adb12936601174e062fdd795decbe4442320fe92e385b092a29509ebe3",
        Path(
            "references/korean-prose-guide.md"
        ): "f510f876b989f16b73da598edb17081a66997b5bd3a06ab185a39b6b17b28392",
        Path(
            "references/nonfiction-workflow.md"
        ): "de83f712acdf85a3c83f3400beea4fd6805a6d629370440b1916f68ab224ac74",
        Path(
            "references/evidence-and-voice.md"
        ): "0081caed2dcfba00796bb78d211a26d3882dd7bdd4bda945fa54d5553f270f90",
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
