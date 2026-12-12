from __future__ import annotations

from hashlib import sha256
from pathlib import Path
from struct import pack

import pytest
from scripts.repository_validation import validate_repository
from scripts.repository_validation_install import (
    check_native_install_lifecycle,
    powershell_lifecycle_command,
)
from scripts.repository_validation_models import (
    CORE_FILES,
    CORE_HASHES,
    EXPECTED_DOCUMENTS,
    ValidationResult,
)


def write_valid_repository(root: Path) -> None:
    """Create a complete, synthetic repository that satisfies the validator."""
    for relative_path in EXPECTED_DOCUMENTS:
        target = root / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.suffix == ".png":
            target.write_bytes(
                b"\x89PNG\r\n\x1a\n"
                + pack(">I", 13)
                + b"IHDR"
                + pack(">II", 1280, 640)
                + b"\x08\x02\x00\x00\x00"
            )
        else:
            target.write_text("# Guide\n\n## Check\n", encoding="utf-8")

    (root / "LICENSE").write_text("MIT", encoding="utf-8")
    (root / "README.md").write_text(
        "# Guide\n\n[License](LICENSE)\n\n## Check\n", encoding="utf-8"
    )
    source_root = Path(__file__).resolve().parents[1]
    for relative_path in CORE_FILES:
        target = root / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((source_root / relative_path).read_bytes())

    manifest_lines = [f"{CORE_HASHES[path]}  {path}" for path in CORE_FILES]
    (root / "tests").mkdir(exist_ok=True)
    (root / "tests/core-hashes.sha256").write_text(
        "\n".join(manifest_lines) + "\n", encoding="utf-8"
    )


def assert_valid(result: ValidationResult) -> None:
    """Show each issue when a test expects validation to pass."""
    assert result.ok, "\n".join(issue.message for issue in result.issues)


def test_validation_passes_when_repository_has_safe_complete_structure(
    tmp_path: Path,
) -> None:
    # Given: a complete repository using only safe, synthetic content.
    write_valid_repository(tmp_path)

    # When: the full validator checks the repository and installation simulation.
    result = validate_repository(tmp_path, simulate_install=True)

    # Then: every machine-consumed repository contract passes.
    assert_valid(result)


def test_validation_accepts_sealed_core_files_with_windows_line_endings(
    tmp_path: Path,
) -> None:
    # Given: a valid repository checked out with Windows CRLF line endings.
    write_valid_repository(tmp_path)
    source_root = Path(__file__).resolve().parents[1]
    for relative_path in CORE_FILES:
        canonical = (source_root / relative_path).read_bytes().replace(b"\r\n", b"\n")
        (tmp_path / relative_path).write_bytes(canonical.replace(b"\n", b"\r\n"))

    # When: the full validator checks the line-ending-translated checkout.
    result = validate_repository(tmp_path)

    # Then: checkout line endings do not alter the sealed skill.
    assert_valid(result)


def test_powershell_lifecycle_command_passes_paths_in_file_mode(
    tmp_path: Path,
) -> None:
    # Given: PowerShell lifecycle paths that can contain Windows-special characters.
    script_path = tmp_path / "lifecycle.ps1"
    temporary_root = tmp_path / "temporary root"
    initial_source = temporary_root / "initial source"
    updated_source = temporary_root / "updated source"

    # When: the Windows lifecycle command is constructed.
    command = powershell_lifecycle_command(
        script_path, temporary_root, initial_source, updated_source
    )

    # Then: PowerShell receives the script and each lifecycle path as file arguments.
    assert command == [
        "pwsh",
        "-NoProfile",
        "-NonInteractive",
        "-File",
        str(script_path),
        str(temporary_root),
        str(initial_source),
        str(updated_source),
    ]


def test_native_install_lifecycle_restores_backup_then_removes_temporary_skill(
    tmp_path: Path,
) -> None:
    # Given: a complete repository and an isolated temporary HOME-like directory.
    write_valid_repository(tmp_path)
    # When: native commands install, back up, update, roll back, and remove the skill.
    issues = check_native_install_lifecycle(tmp_path)

    # Then: the lifecycle succeeds and removes the temporary installation.
    assert not issues


def test_validation_reports_missing_expected_document_when_document_is_absent(
    tmp_path: Path,
) -> None:
    # Given: an otherwise valid repository with one scheduled document removed.
    write_valid_repository(tmp_path)
    (tmp_path / "docs/INSTALL.md").unlink()

    # When: the validator checks the repository.
    result = validate_repository(tmp_path)

    # Then: the missing document is reported by its path.
    assert any(issue.path == Path("docs/INSTALL.md") for issue in result.issues)


@pytest.mark.parametrize(
    "filename", ["meaning.md", "privacy.md", "reconstruction.md", "voice.md"]
)
def test_missing_reference_blocks_installation_validation(
    tmp_path: Path, filename: str
) -> None:
    # Given: the installed skill would be missing a required editing guide.
    write_valid_repository(tmp_path)
    reference = Path("references") / filename
    (tmp_path / reference).unlink(missing_ok=True)

    # When: the validator checks the package.
    result = validate_repository(tmp_path)

    # Then: the absent guide is identified by its own path.
    assert any(issue.path == reference for issue in result.issues)


def test_validation_reports_core_hash_mismatch_when_core_file_changes(
    tmp_path: Path,
) -> None:
    # Given: a repository whose sealed skill file changes after hash generation.
    write_valid_repository(tmp_path)
    (tmp_path / "SKILL.md").write_text("changed", encoding="utf-8")

    # When: the validator checks the core hashes.
    result = validate_repository(tmp_path)

    # Then: the sealed file is identified as mismatched.
    assert any(issue.path == Path("SKILL.md") for issue in result.issues)


def test_validation_rejects_rewritten_manifest_when_sealed_core_file_changes(
    tmp_path: Path,
) -> None:
    # Given: a sealed core file and its local manifest are changed together.
    write_valid_repository(tmp_path)
    (tmp_path / "SKILL.md").write_text("rewritten core", encoding="utf-8")
    manifest_lines = [
        f"{sha256((tmp_path / path).read_bytes()).hexdigest()}  {path}"
        for path in CORE_FILES
    ]
    (tmp_path / "tests/core-hashes.sha256").write_text(
        "\n".join(manifest_lines) + "\n", encoding="utf-8"
    )

    # When: the validator checks the core baseline.
    result = validate_repository(tmp_path)

    # Then: the changed sealed file still fails against the independent baseline.
    assert any(issue.path == Path("SKILL.md") for issue in result.issues)


def test_validation_reports_invalid_yaml_when_yaml_cannot_parse(tmp_path: Path) -> None:
    # Given: a repository with malformed Agent Skill metadata.
    write_valid_repository(tmp_path)
    (tmp_path / "agents/openai.yaml").write_text("interface: [", encoding="utf-8")

    # When: the validator parses repository YAML files.
    result = validate_repository(tmp_path)

    # Then: the malformed metadata file is identified.
    assert any(issue.path == Path("agents/openai.yaml") for issue in result.issues)


def test_validation_reports_missing_local_link_when_target_does_not_exist(
    tmp_path: Path,
) -> None:
    # Given: a repository with a local Markdown link whose target is missing.
    write_valid_repository(tmp_path)
    (tmp_path / "README.md").write_text("[Missing](docs/none.md)", encoding="utf-8")

    # When: the validator resolves local Markdown links.
    result = validate_repository(tmp_path)

    # Then: the source Markdown file is identified.
    assert any(issue.path == Path("README.md") for issue in result.issues)


def test_validation_reports_missing_markdown_fragment_when_heading_does_not_exist(
    tmp_path: Path,
) -> None:
    # Given: a local Markdown link whose file exists but whose heading does not.
    write_valid_repository(tmp_path)
    (tmp_path / "README.md").write_text(
        "# Guide\n\n[Broken section](docs/INSTALL.md#missing-section)\n\n## Check\n",
        encoding="utf-8",
    )

    # When: the validator resolves the file and its GitHub-style heading anchor.
    result = validate_repository(tmp_path)

    # Then: the source document reports the broken fragment.
    assert any(
        issue.path == Path("README.md") and "anchor" in issue.message
        for issue in result.issues
    )


def test_validation_reports_bilingual_structure_mismatch_when_heading_levels_differ(
    tmp_path: Path,
) -> None:
    # Given: a repository whose paired guides no longer have matching sections.
    write_valid_repository(tmp_path)
    (tmp_path / "docs/INSTALL.en.md").write_text("# Guide\n", encoding="utf-8")

    # When: the validator compares machine-readable heading structures.
    result = validate_repository(tmp_path)

    # Then: the English guide is identified as structurally unmatched.
    assert any(issue.path == Path("docs/INSTALL.en.md") for issue in result.issues)


def test_validation_reports_symbolic_link_when_repository_contains_one(
    tmp_path: Path,
) -> None:
    # Given: a repository with a symbolic link in its public tree.
    write_valid_repository(tmp_path)
    target = tmp_path / "LICENSE"
    link = tmp_path / "linked-license"
    try:
        link.symlink_to(target)
    except OSError as error:
        pytest.skip(f"symbolic links unavailable: {error}")

    # When: the validator checks for symbolic links.
    result = validate_repository(tmp_path)

    # Then: the symbolic link is identified.
    assert any(issue.path == Path("linked-license") for issue in result.issues)


def test_validation_reports_credential_shape_when_binary_asset_contains_ascii_leak(
    tmp_path: Path,
) -> None:
    # Given: a valid social preview with an appended credential-shaped ASCII value.
    write_valid_repository(tmp_path)
    preview = tmp_path / "assets/social-preview.png"
    preview.write_bytes(preview.read_bytes() + b"ghp_" + b"a" * 36)

    # When: the validator scans public binary assets.
    result = validate_repository(tmp_path)

    # Then: the asset is reported without exposing the value.
    assert any(
        issue.path == Path("assets/social-preview.png")
        and "credential" in issue.message
        for issue in result.issues
    )


@pytest.mark.parametrize(
    ("filename", "leak"),
    [
        ("email.md", "contact" + "@example.com"),
        ("path.md", "/" + "Users/alex/private-note"),
        ("credential.md", "token: ghp_" + "abcdefghijklmnopqrstuvwxyz1234567890"),
        ("network.md", "example endpoint: 198.51." + "100.42"),
    ],
)
def test_validation_reports_public_content_leak_when_sensitive_shape_exists(
    tmp_path: Path, filename: str, leak: str
) -> None:
    # Given: a complete repository with one public content leak shape.
    write_valid_repository(tmp_path)
    (tmp_path / filename).write_text(leak, encoding="utf-8")

    # When: the validator scans public text content.
    result = validate_repository(tmp_path)

    # Then: the file containing the leak is identified.
    assert any(issue.path == Path(filename) for issue in result.issues)


def test_validation_reports_social_preview_with_wrong_dimensions(
    tmp_path: Path,
) -> None:
    # Given: a complete repository whose social preview is not 1280 by 640 pixels.
    write_valid_repository(tmp_path)
    (tmp_path / "assets/social-preview.png").write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + pack(">I", 13)
        + b"IHDR"
        + pack(">II", 640, 320)
        + b"\x08\x02\x00\x00\x00"
    )

    # When: the validator checks public release assets.
    result = validate_repository(tmp_path)

    # Then: the social preview is identified as invalid.
    assert any(
        issue.path == Path("assets/social-preview.png") for issue in result.issues
    )
