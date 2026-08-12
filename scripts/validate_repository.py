# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML==6.0.2"]
# ///
# ─── How to run ───
# uv run scripts/validate_repository.py
# uv run scripts/validate_repository.py --simulate-install
"""Run the repository validator from the documented command line."""

from __future__ import annotations

from pathlib import Path
from sys import argv
from sys import path as sys_path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys_path:
    sys_path.insert(0, str(ROOT))

from scripts.repository_validation import validate_repository


def main(*, simulate_install: bool) -> None:
    """Print simple PASS or FAIL output with stable process exit codes."""
    result = validate_repository(ROOT, simulate_install=simulate_install)
    if result.ok:
        print("PASS: repository validation completed without issues.")
        return
    print(f"FAIL: repository validation found {len(result.issues)} issue(s).")
    for issue in result.issues:
        print(f"- {issue.path}: {issue.message}")
    raise SystemExit(1)


if __name__ == "__main__":
    unsupported_arguments = set(argv[1:]) - {"--simulate-install"}
    if unsupported_arguments:
        print("FAIL: only --simulate-install is supported.")
        raise SystemExit(2)
    main(simulate_install="--simulate-install" in argv[1:])
