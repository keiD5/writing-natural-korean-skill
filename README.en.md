# Natural Korean Writing

[한국어](README.md) · **English** · [Install and update](docs/INSTALL.en.md) · [Compare examples](examples/README.en.md)

![Natural Korean Writing · 한국어다운 글쓰기](assets/social-preview.png)

**Turn scattered notes into a Korean story, or give a finished draft a light edit.** This Codex skill works with Korean essays, interviews, notices and reports.

`2.0.0-rc.4` · Release candidate · [Changelog](CHANGELOG.md)

## Start with three notes

After installation, paste this into Codex. It asks for a short essay in the writer’s voice, with no commentary.

```text
$writing-natural-korean
아래 메모를 짧은 수필로 엮어 줘. 내 말투로, 본문만.

- 이사 온 날 아버지가 벽에 못을 하나 박았다.
- 시계는 두 번 바꿨다.
- 못은 아직 그 못이다.
```

One possible result:

> 시계는 두 번 바꿨다. 못은 아직 그 못이다.
>
> 이사 온 날 아버지가 벽에 박은 못.

The writer has changed the clock twice. The nail is still the one their father put in the wall on moving day. The piece closes on that image without inventing a motive or a date.

## Choose the scope of the edit

| Ask for | What the skill does |
|---|---|
| “Turn these notes into a short Korean essay.” | **Restructure · 재구성** — choose a scene and shape the opening, development and ending. |
| “Keep the order and smooth out the writing.” | **Line edit · 퇴고** — trim repetition and improve flow. |
| “Fix Korean spacing only.” | **Proofread · 교정** — correct only what you asked for. |

You can also ask for a diagnosis without a rewrite, or review identifying details across text and images before sharing. [See three edits of the same passage](examples/README.en.md).

## Install

Paste this into **Codex chat** for a first install. If you already have the skill, [back up your copy before updating](docs/INSTALL.en.md#update).

```text
$skill-installer
Install https://github.com/keiD5/writing-natural-korean-skill from main.
Use path . and name writing-natural-korean. If already installed, stop and show its location.
```

On your next turn, type `$writing-natural-korean` and try the example above. Restart Codex if the skill does not appear. [Mac and Windows instructions and troubleshooting](docs/INSTALL.en.md)

## How it handles evidence and voice

- The skill checks whether two notes really refer to the same person or object. It distinguishes sequence from cause.
- It separates what the author saw, what others reported and what the author can put on record.
- It preserves pauses and repetition that give a joke its timing. A request for diagnosis alone gets no replacement draft.

If you depend on the old v1 diagnostic format, name the sections and their order in your request. Output varies with the input and model. Check important claims against your sources. Keep private drafts and personal data out of public issues.

## Verification and community

[What is tested](docs/VALIDATION.en.md) · [Checks](https://github.com/keiD5/writing-natural-korean-skill/actions/workflows/validate.yml) · [Support](SUPPORT.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT license](LICENSE)

If the skill helps you, consider giving it a **Star**. When suggesting improvements, use a short fictional example.
