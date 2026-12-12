# Installation and updates

[한국어](INSTALL.md) · [English](INSTALL.en.md) · [Overview](../README.en.md)

This guide covers `writing-natural-korean` for Codex. The skill on `main` is `2.0.0-rc.4`. Already using it? Read [Update](#update) first. For a new installation pick just one of the three methods.

## 1. Install from Codex chat

Paste this request into Codex chat. If the installer finds a folder with the same name, check its location first.

```text
$skill-installer
Install https://github.com/keiD5/writing-natural-korean-skill from main.
Use path . and name writing-natural-korean. If already installed, stop and show its location.
```

The skill lives at the repository root. Selecting `--path .` can also copy documentation and tests. To install just the required files, use method 3.

## 2. Run the installer yourself

Use this method if you have the Codex installer script and Python 3. The commands use the helper’s default location and respect a custom `CODEX_HOME`.

### Mac Terminal

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean --ref main
```

### Windows PowerShell

```powershell
$codexDir = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE '.codex' }
$installer = Join-Path $codexDir 'skills\.system\skill-installer\scripts\install-skill-from-github.py'
py -3 $installer --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean --ref main
```

If the script is elsewhere or `py` is unavailable, use method 1 or 3. Follow your organization’s policy if it restricts GitHub or scripts.

To pin a version, replace `main` in `--ref main` with a reviewed full commit SHA. A candidate version string does not imply a Git tag. `v1.0.0` selects the older version.

## 3. Install only the core files

1. On the [repository page](https://github.com/keiD5/writing-natural-korean-skill), select **Code → Download ZIP** and extract the archive.
2. In Finder use **Go → Go to Folder** with `~/.agents/skills`. In Windows File Explorer enter `%USERPROFILE%\.agents\skills` in the address bar. Create any missing folders.
3. Create an empty `writing-natural-korean` folder there. Copy the files as shown, with no extra folder level.

```text
writing-natural-korean/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    ├── meaning.md
    ├── privacy.md
    ├── reconstruction.md
    └── voice.md
```

The [documented user skill directory](https://developers.openai.com/codex/skills/) can differ from the default used by some installer versions. Maintain just one active copy.

## Check the installation

Try this on your next turn. Restart Codex if the skill does not appear.

```text
$writing-natural-korean
띄어쓰기만 고쳐 줘. 본문만 보내 줘.

책을 한권 샀다. 한권만 사려고 했다.
```

Expect “책을 한 권 샀다. 한 권만 사려고 했다.” The task is to fix spacing and keep the repetition. Also check the skill selector and the file location below to confirm which copy is available.

### Find files on a Mac

```bash
for skill_root in "${CODEX_HOME:-$HOME/.codex}/skills" "$HOME/.agents/skills"; do
  skill_dir="$skill_root/writing-natural-korean"
  if [ -f "$skill_dir/SKILL.md" ]; then
    printf '%s\n' "$skill_dir"
    grep '^  version:' "$skill_dir/SKILL.md"
  fi
done
```

### Find files on Windows

```powershell
$codexDir = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE '.codex' }
$roots = @((Join-Path $codexDir 'skills'), (Join-Path $env:USERPROFILE '.agents\skills'))
foreach ($root in $roots) {
    $folder = Join-Path $root 'writing-natural-korean'
    $entry = Join-Path $folder 'SKILL.md'
    if (Test-Path -LiteralPath $entry -PathType Leaf) {
        Write-Output $folder
        Select-String -LiteralPath $entry -Pattern '^  version:'
    }
}
```

Check the folder and version. A v1 copy may have no version line. If both paths appear, keep one active and move the other outside the discovery paths.

## Update

1. Locate the current folder as shown above. Prepare the new files separately.
2. Use Finder or File Explorer to move only the existing `writing-natural-korean` folder into a new dated backup folder in Documents. Check that its `SKILL.md` and subfolders are accessible.
3. Install a fresh copy using the same method. Avoid mixing old and new references. Run the check above again.

## Restore or remove

If the update fails, move the new folder aside and return the backed-up `writing-natural-korean` folder to its original location. To uninstall, move only that skill folder outside the discovery paths. Leave sibling skills and parent folders intact. Reopen Codex and check the selector and file locations.

## Troubleshooting

If the skill is missing, check the folder name and make sure `SKILL.md` is directly inside it. For missing references, check that all four files came from the same version. If a workplace policy blocks installation, note the step that failed and see [Support](../SUPPORT.md).
