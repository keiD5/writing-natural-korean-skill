# Validation and limits

[한국어](VALIDATION.md) · [English](VALIDATION.en.md) · [Installation](INSTALL.en.md)

## Which files are checked?

The six required files for `2.0.0-rc.4` are listed below. The checks compare each SHA-256 digest with the [manifest](../tests/core-hashes.sha256) and [separately pinned values](../scripts/repository_validation_models.py). They normalize CRLF to LF for Windows checkouts. Updating a file and only its manifest entry still fails validation.

- [SKILL.md](../SKILL.md)
- [agents/openai.yaml](../agents/openai.yaml)
- [references/meaning.md](../references/meaning.md)
- [references/privacy.md](../references/privacy.md)
- [references/reconstruction.md](../references/reconstruction.md)
- [references/voice.md](../references/voice.md)

## Reproduce the checks locally

Run these commands in the repository root with Python 3.11 or later and [uv](https://docs.astral.sh/uv/getting-started/installation/). They work in Mac Terminal and Windows PowerShell. Windows lifecycle tests use `pwsh`. These developer checks are optional for skill users.

```text
uv sync --locked --dev
uv run --frozen pytest
uv run --frozen ruff check scripts tests
uv run --frozen basedpyright scripts tests
uv run --frozen python scripts/validate_repository.py --simulate-install
```

The validator checks YAML syntax, paired heading levels, local links and linked headings, symlinks, image dimensions and selected sensitive string patterns. It exercises installation, backup, replacement, restore and removal in a temporary directory. The simulation does not run the GitHub installer or change your installed skill.

## Review the writing

Try different instructions on the [same passage](../examples/README.en.md). Check that proofreading stays within scope, line editing preserves the order and restructuring avoids unsupported links between people, events and causes.

Automated checks cannot establish naturalness or factual accuracy. Older evaluations do not measure this candidate. Select the relevant commit on [GitHub Actions](https://github.com/keiD5/writing-natural-korean-skill/actions/workflows/validate.yml) to see platform results.
