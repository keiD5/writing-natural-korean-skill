# Validation method and limitations

[한국어](VALIDATION.md) | [English](VALIDATION.en.md)

## Validation baseline

The figures below present the v1.0.0 validation record in a readable form. The baseline date is **2026-08-12** and the source is Git tag `v1.0.0` at commit [`b12c648fec13fcda119377563be4e465de00bd84`](https://github.com/keiD5/writing-natural-korean-skill/commit/b12c648fec13fcda119377563be4e465de00bd84). Because the original private evaluation source text and evaluator discussion are not published, the model-behavior figures are recorded baseline results, not evidence that can be re-executed from this repository.

| Set | Result | Blocking rule | Data and scope |
| --- | ---: | --- | --- |
| Targeted diagnosis gates | 10/10 | Fail if a core condition, prohibited action, time range, or order is dropped or broadened | 10 synthetic diagnosis inputs |
| Official capability and pressure regression | 21/21 | Fail if facts, evidence attribution, voice, or output contract change, or a new fact is added | 21 synthetic capability-and-pressure inputs |
| Sealed practical POC | 3/3 | Fail if a pre-defined protection condition breaks or the result leaves scope | 3 synthetic, separately handled inputs |
| Required installed-skill artifacts | 5/5 | Fail if any of `SKILL.md`, `agents/openai.yaml`, or the three references is absent | 5 required artifacts in a temporary installation; reproducible with the command below |

`10/10`, `21/21`, `3/3`, and `5/5` are counts of passed items in those finite sets. They are not an error-free rate or quality score for all Korean source text, models, or prompts. The first three model-behavior figures are historical baseline records; the `5/5` installed-artifact check can be verified again by the current structural check.

## What is evaluated, and how

Model-behavior evaluation and repository-structure checks answer different questions.

| Category | What it checks | What it does not claim |
| --- | --- | --- |
| Model-behavior evaluation | Whether the skill contract preserves facts, voice, uncertainty, and public boundaries for synthetic inputs | That every input produces the same wording or that all writing quality is guaranteed |
| Structure checks and installation restoration | Core-file hashes, YAML, internal links, absence of symbolic links, absence of sensitive strings, Korean/English document pairs, and temporary-folder installation restoration | That it measures literary quality, decides facts, or replaces human final review |

Model-behavior evaluation uses synthetic data only. Private source text, internal evaluator discussion, personal computer paths, and credentials are not published. Even when the same evaluation is run again, results and wording can differ with the model version, system configuration, and input context.

## How to reproduce the current checks

Repository structure and installation restoration are designed to run in a temporary directory without changing a real home folder.

MacBook Terminal:

```bash
uv run scripts/validate_repository.py --simulate-install
```

In a development environment, run the complete set as well:

```bash
uv sync --locked --dev
uv run --frozen pytest
uv run --frozen ruff check scripts tests
uv run --frozen basedpyright scripts tests
uv run --frozen python scripts/validate_repository.py
```

On company Windows, open the same repository in PowerShell, check `uv --version`, and run the same `uv` commands above. If `uv` is unavailable, follow the [official uv installation guide](https://docs.astral.sh/uv/getting-started/installation/) within your company IT policy. If company policy blocks dependency or GitHub access, do not bypass it; record only the blocked command, error, and time.

## Finite-test rules and limitations

- Each set counts only the pre-defined finite number of inputs. Passed cases are not added later and failed cases are not removed.
- A case does not pass if it violates even one blocking rule. Smooth prose still fails if it changes facts, scope, or evidence attribution.
- Synthetic data improves reproducibility and privacy, but does not represent every real work context.
- Structure checks are machine-checkable guardrails. A human must separately review naturalness, reader fit, and the correctness of source interpretation.
- This document is not evidence that remote CI has run. Do not show a CI badge or claim a remote pass until the workflow has actually run and is green.

## Minimum public evidence

The minimum public evidence for reproduction is the baseline date, commit SHA, item counts, blocking rules, synthetic-data use, and commands. Private source text, internal evaluation discussion, and personal paths are not published. [Synthetic examples](../examples/README.en.md) show representative shapes rather than exact model-evaluation answer text.
