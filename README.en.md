# writing-natural-korean

[한국어](README.md) | [English](README.en.md)

![Natural Korean Writing · 한국어다운 글쓰기](assets/social-preview.png)

A Codex Agent Skill for diagnosing and revising Korean nonfiction naturally while preserving facts and the author’s voice.

## What it is

`writing-natural-korean` works with existing Korean nonfiction, work cases, memoirs, and guides. It is an editing aid rather than a tool for inventing polished prose: it first protects the source facts, evidence level, actor and order of actions, uncertainty, and the author’s voice.

## Why it is different

- It does not add successes, emotions, motives, numbers, or causal claims that are absent from the source.
- It distinguishes what the author directly checked, learned through someone else, found in a record, and has not yet verified.
- It does not turn a beginner’s uncertainty or tentative judgment into an expert success story.
- A diagnosis request produces no revised passage; revision happens only when you ask to revise the supplied paragraph.

## 3-minute quick start

**Officially tested: OpenAI Codex only.** Other Agent Skills hosts have not yet been tested.

In a new Codex conversation, we recommend asking:

```text
$skill-installer

Install https://github.com/keiD5/writing-natural-korean-skill as writing-natural-korean.
```

For copy-and-paste commands for macOS Terminal and Windows PowerShell, an existing-install backup, and a manual fallback, read the [installation guide](docs/INSTALL.en.md).

## First use

Restart Codex completely after installation. In a new conversation, invoke the skill like this:

```text
$writing-natural-korean

Diagnose the Korean-expression problems in the paragraph below. Do not write a revised passage;
give only the core message, expression problems, and revision order.

[paragraph]
```

For a diagnosis request, a normal result contains only the three Korean sections `핵심 메시지 / 표현 문제 / 수정 순서` (“Core message / Expression problems / Revision order”). If the skill is missing or reports a `references` error, start with [troubleshooting](docs/INSTALL.en.md#troubleshooting).

## Real examples

[The examples](examples/README.en.md) contain three privacy-safe synthetic inputs and representative output shapes:

- diagnosis only;
- revision that preserves facts and the author’s voice; and
- a pre-publication boundary check for identifying clues.

Example outputs are not fixed-answer guarantees. Wording may vary with the model and the input.

## Supported scope

This skill supports diagnosis and revision of an existing paragraph that you provide. It is intended for Korean nonfiction where the boundary between facts, evidence, and voice matters, including essays, memoirs, work cases, and technical explanations.

It does not support:

- ghostwriting a new text, chapter, or entire book without source material;
- imitation of a living author’s style;
- fact-checking beyond the material you supply; or
- professional legal, medical, security, or privacy review.

## Limitations

Generative-model results vary by input and runtime. This skill is not a fact-checking service; a person who knows the source material must make the final review for an important public document. Do not put passwords, tokens, API keys, payment data, real internal paths, or private source text in prompts, issues, or examples.

## Validation

The [validation method](docs/VALIDATION.en.md) describes the evidence and its limits. Model-behavior evaluation uses a finite set of synthetic inputs, while repository checks separately verify file structure and installation restoration. This README does not claim that remote CI has run and shows no CI badge.

## Contributing and support

See [contributing](CONTRIBUTING.md) for small improvements and bug reports, [security](SECURITY.md) for rules that keep sensitive details out of public issues, [support](SUPPORT.md) for the support boundary, and the [changelog](CHANGELOG.md) for version-by-version changes.

If this helps, please star the repository to follow updates.

## License

[MIT License](LICENSE)
