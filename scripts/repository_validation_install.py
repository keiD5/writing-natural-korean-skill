"""Exercise the documented native install lifecycle inside a temporary directory."""

from __future__ import annotations

from pathlib import Path
from shutil import copy2
from subprocess import CalledProcessError, run
from sys import platform
from tempfile import TemporaryDirectory

from scripts.repository_validation_models import CORE_FILES, SKILL_NAME, Issue


def copy_install_source(repository: Path, destination: Path, marker: str) -> None:
    """Build a temporary local source package without network or Git operations."""
    for relative_path in CORE_FILES:
        target = destination / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        copy2(repository / relative_path, target)
    (destination / "release-marker.txt").write_text(marker, encoding="utf-8")


def is_safe_temporary_target(temporary_root: Path, target: Path) -> bool:
    """Confirm a destructive lifecycle target remains below the owned temporary root."""
    return target.resolve().is_relative_to(temporary_root.resolve())


def posix_lifecycle_script() -> str:
    """Return the shell operation shape used by the macOS/Linux install guide."""
    return """
set -eu
temporary_root="$1"
initial_source="$2"
updated_source="$3"
skills="$temporary_root/.codex/skills"
skill="$skills/writing-natural-korean"
backup="$skills/writing-natural-korean.backup"
mkdir -p "$skill"
printf 'previous-install' > "$skill/release-marker.txt"
cp -R "$skill" "$backup"
rm -rf "$skill"
cp -R "$initial_source" "$skill"
test -f "$skill/SKILL.md"
rm -rf "$skill"
cp -R "$updated_source" "$skill"
test "$(cat "$skill/release-marker.txt")" = 'updated-install'
rm -rf "$skill"
mv "$backup" "$skill"
test "$(cat "$skill/release-marker.txt")" = 'previous-install'
rm -rf "$skill"
test ! -e "$skill"
"""


def powershell_lifecycle_script() -> str:
    """Return the PowerShell operation shape used by the Windows install guide."""
    return """
$ErrorActionPreference = 'Stop'
$temporaryRoot = $args[0]
$initialSource = $args[1]
$updatedSource = $args[2]
$skills = Join-Path $temporaryRoot '.codex\\skills'
$skill = Join-Path $skills 'writing-natural-korean'
$backup = Join-Path $skills 'writing-natural-korean.backup'
New-Item -ItemType Directory -Path $skill -Force | Out-Null
Set-Content -Path (Join-Path $skill 'release-marker.txt') `
    -Value 'previous-install' -NoNewline
Copy-Item $skill -Destination $backup -Recurse
Remove-Item $skill -Recurse -Force
Copy-Item $initialSource -Destination $skill -Recurse
if (-not (Test-Path (Join-Path $skill 'SKILL.md'))) { exit 1 }
Remove-Item $skill -Recurse -Force
Copy-Item $updatedSource -Destination $skill -Recurse
if ((Get-Content (Join-Path $skill 'release-marker.txt') -Raw) `
    -ne 'updated-install') { exit 1 }
Remove-Item $skill -Recurse -Force
Rename-Item $backup 'writing-natural-korean'
if ((Get-Content (Join-Path $skill 'release-marker.txt') -Raw) `
    -ne 'previous-install') { exit 1 }
Remove-Item $skill -Recurse -Force
if (Test-Path $skill) { exit 1 }
"""


def powershell_lifecycle_command(
    script_path: Path,
    temporary_root: Path,
    initial_source: Path,
    updated_source: Path,
) -> list[str]:
    """Build a file-mode PowerShell invocation that preserves path arguments."""
    return [
        "pwsh",
        "-NoProfile",
        "-NonInteractive",
        "-File",
        str(script_path),
        str(temporary_root),
        str(initial_source),
        str(updated_source),
    ]


def run_native_lifecycle(
    temporary_root: Path, initial_source: Path, updated_source: Path
) -> None:
    """Execute the platform-native documented install shape against safe targets."""
    if platform.startswith("win"):
        script_path = temporary_root / "install-lifecycle.ps1"
        script_path.write_text(powershell_lifecycle_script(), encoding="utf-8")
        command = powershell_lifecycle_command(
            script_path, temporary_root, initial_source, updated_source
        )
    else:
        command = [
            "sh",
            "-c",
            posix_lifecycle_script(),
            "sh",
            str(temporary_root),
            str(initial_source),
            str(updated_source),
        ]
    run(command, check=True, capture_output=True, text=True)


def check_native_install_lifecycle(repository: Path) -> list[Issue]:
    """Run install, backup, update, rollback, and removal under an owned temp root."""
    try:
        with TemporaryDirectory(prefix=f"{SKILL_NAME}-") as directory:
            temporary_root = Path(directory)
            initial_source = temporary_root / "initial-source"
            updated_source = temporary_root / "updated-source"
            copy_install_source(repository, initial_source, "initial-install")
            copy_install_source(repository, updated_source, "updated-install")
            install_target = temporary_root / ".codex/skills" / SKILL_NAME
            if not is_safe_temporary_target(temporary_root, install_target):
                return [
                    Issue(Path("CODEX_HOME"), "Temporary install target is unsafe.")
                ]
            run_native_lifecycle(temporary_root, initial_source, updated_source)
    except (CalledProcessError, OSError) as error:
        return [
            Issue(Path("CODEX_HOME"), f"Native temporary installation failed: {error}")
        ]
    return []
