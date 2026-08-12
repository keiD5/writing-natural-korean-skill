# Installation, update, and removal guide

[한국어](INSTALL.md) | [English](INSTALL.en.md)

This guide is **officially tested only with OpenAI Codex.** Installation and behavior on other Agent Skills hosts have not been tested.

## 1. Before you start

The installed folder is `~/.codex/skills/writing-natural-korean` on a MacBook and `$env:USERPROFILE\.codex\skills\writing-natural-korean` in company Windows PowerShell. The installer stops instead of overwriting an existing folder of the same name. Check first; if it exists, make a dated backup.

The commands below apply to the **current local computer**. On a company Windows workstation, open PowerShell. If company policy or a proxy blocks GitHub, do not bypass it; follow [troubleshooting](#9-removal-and-troubleshooting).

## 2. Recommended: install from Codex

In a new Codex conversation, start with this request:

```text
$skill-installer

Install https://github.com/keiD5/writing-natural-korean-skill as writing-natural-korean.
```

This gives Codex’s installer the GitHub repository URL and the installation name. The installer uses the equivalent form below internally; you normally do not type this line yourself.

```text
install-skill-from-github.py --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean
```

Close Codex completely, reopen it, and perform [5. First-use check](#5-first-use-check).

## 3. MacBook: install from Terminal

### 3-1. Check and back up an existing folder

```bash
skill_dir="$HOME/.codex/skills/writing-natural-korean"
test -e "$skill_dir" && printf 'Existing skill: %s\n' "$skill_dir"
```

If that command prints an existing path, back it up before an installation, update, or rollback.

```bash
backup_dir="$HOME/.codex/skills/writing-natural-korean.backup-$(date +%Y%m%d-%H%M%S)"
test ! -e "$backup_dir" || { printf 'Backup already exists: %s\n' "$backup_dir"; exit 1; }
cp -R "$HOME/.codex/skills/writing-natural-korean" "$backup_dir"
printf 'Backup created: %s\n' "$backup_dir"
```

### 3-2. Official installer command

If an existing folder is present, verify the backup above and remove only that **exact** `writing-natural-korean` folder before rerunning the installer.

```bash
skill_dir="$HOME/.codex/skills/writing-natural-korean"
test -e "$skill_dir" && rm -rf "$skill_dir"
python3 "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean
```

Installation is complete when you see `Installed writing-natural-korean to ...`.

### 3-3. Manual fallback

Use this only if the installer is unavailable but GitHub and `git` are accessible. Complete the check and backup in 3-1 first.

```bash
manual_dir="$(mktemp -d)"
git clone --depth 1 https://github.com/keiD5/writing-natural-korean-skill.git "$manual_dir/source"
mkdir -p "$HOME/.codex/skills"
cp -R "$manual_dir/source" "$HOME/.codex/skills/writing-natural-korean"
```

After copying, [5. First-use check](#5-first-use-check) verifies that `SKILL.md`, `agents/`, and `references/` are all present. Leave the temporary folder in place until the check succeeds so it is easier to inspect a failure.

## 4. Company Windows: install from PowerShell

### 4-1. Check and back up an existing folder

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
if (Test-Path $skillDir) { Write-Host "Existing skill: $skillDir" }
```

If that command prints an existing path, back it up before an installation, update, or rollback.

```powershell
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$backupDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean.backup-$stamp"
if (Test-Path $backupDir) { throw "Backup already exists: $backupDir" }
Copy-Item $skillDir -Destination $backupDir -Recurse
Write-Host "Backup created: $backupDir"
```

### 4-2. Official installer command

If an existing folder is present, verify the backup above and remove only that **exact** `writing-natural-korean` folder before rerunning the installer.

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
if (Test-Path $skillDir) { Remove-Item $skillDir -Recurse -Force }
py "$env:USERPROFILE\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" `
  --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean
```

Installation is complete when you see `Installed writing-natural-korean to ...`.

### 4-3. Manual fallback

Use this only if the installer is unavailable but GitHub and `git` are accessible. Complete the check and backup in 4-1 first.

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
$manualDir = Join-Path $env:TEMP ("writing-natural-korean-" + (Get-Date -Format "yyyyMMdd-HHmmss"))
git clone --depth 1 https://github.com/keiD5/writing-natural-korean-skill.git "$manualDir\source"
New-Item -ItemType Directory -Force (Join-Path $env:USERPROFILE ".codex\skills") | Out-Null
Copy-Item "$manualDir\source" $skillDir -Recurse
```

After copying, [5. First-use check](#5-first-use-check) verifies that `SKILL.md`, `agents/`, and `references/` are all present. Leave the temporary folder in place until the check succeeds so it is easier to inspect a failure.

## 5. First-use check

1. Close Codex completely and reopen it.
2. In a new conversation, enter:

   ```text
   $writing-natural-korean

   Diagnose the paragraph below. Do not write a revised passage; give only
   the core message, expression problems, and revision order.

   [synthetic paragraph]
   ```

3. Basic behavior is confirmed when you see the Korean labels `핵심 메시지`, `표현 문제`, and `수정 순서` (“Core message,” “Expression problems,” and “Revision order”), with no revised passage.
4. Check the files as well.

   MacBook Terminal:

   ```bash
   test -f "$HOME/.codex/skills/writing-natural-korean/SKILL.md" \
     && test -d "$HOME/.codex/skills/writing-natural-korean/agents" \
     && test -d "$HOME/.codex/skills/writing-natural-korean/references" \
     && echo "Required skill files are present."
   ```

   Company Windows PowerShell:

   ```powershell
   Test-Path "$env:USERPROFILE\.codex\skills\writing-natural-korean\SKILL.md"
   Test-Path "$env:USERPROFILE\.codex\skills\writing-natural-korean\agents"
   Test-Path "$env:USERPROFILE\.codex\skills\writing-natural-korean\references"
   ```

Repository developers test installation restoration in a temporary directory rather than a real home folder:

```bash
uv run scripts/validate_repository.py --simulate-install
```

## 6. Update

An update is not a blind overwrite: retain the current installation before adding the new one.

1. Back up with [3-1](#3-1-check-and-back-up-an-existing-folder) on a MacBook or [4-1](#4-1-check-and-back-up-an-existing-folder) on company Windows.
2. Remove only the exact existing `writing-natural-korean` folder.
3. Rerun [3-2](#3-2-official-installer-command) or [4-2](#4-2-official-installer-command).
4. Restart Codex and repeat [5. First-use check](#5-first-use-check).

The installer stops when the destination folder already exists, so never remove it without a backup.

## 7. Version pin

A default installation follows the repository’s default branch. For a reproducible installation, put a verified GitHub release tag or full commit SHA after `--ref`. `v1.0.0` below is the existing-tag example verified when this guide was written. Do not assume a newer release exists; replace it only after checking GitHub’s Release or commit page.

MacBook Terminal:

```bash
python3 "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean --ref v1.0.0
```

Company Windows PowerShell:

```powershell
py "$env:USERPROFILE\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" `
  --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean --ref v1.0.0
```

If an existing installation is present, first use the backup-and-removal sequence in [6. Update](#6-update).

## 8. Roll back

If a problem occurs, restore a dated backup to the original name before using the new installation. Check the backup folder name and contents first.

MacBook Terminal:

```bash
skill_dir="$HOME/.codex/skills/writing-natural-korean"
backup_dir="$HOME/.codex/skills/writing-natural-korean.backup-YYYYMMDD-HHMMSS"
test -d "$backup_dir" || { printf 'Backup not found: %s\n' "$backup_dir"; exit 1; }
test -e "$skill_dir" && rm -rf "$skill_dir"
mv "$backup_dir" "$skill_dir"
```

Company Windows PowerShell:

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
$backupDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean.backup-YYYYMMDD-HHMMSS"
if (-not (Test-Path $backupDir -PathType Container)) { throw "Backup not found: $backupDir" }
if (Test-Path $skillDir) { Remove-Item $skillDir -Recurse -Force }
Move-Item $backupDir $skillDir
```

Replace `YYYYMMDD-HHMMSS` with the actual backup name created in 3-1 or 4-1. Restart Codex and run [5. First-use check](#5-first-use-check) after rollback.

## 9. Removal and troubleshooting

### Removal

When you no longer need the skill, remove only its exact folder. Do not remove your source text, other skills, or all of `~/.codex`.

MacBook Terminal:

```bash
skill_dir="$HOME/.codex/skills/writing-natural-korean"
test -e "$skill_dir" && rm -rf "$skill_dir"
test ! -e "$skill_dir" && echo "Skill folder removed."
```

Company Windows PowerShell:

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
if (Test-Path $skillDir) { Remove-Item $skillDir -Recurse -Force }
if (-not (Test-Path $skillDir)) { Write-Host "Skill folder removed." }
```

Restart Codex completely after removal and confirm in a new conversation that the skill is no longer listed or invocable.

### Troubleshooting

| Symptom | Check in this order |
| --- | --- |
| `command not found` or `py` is missing | 1) Start with Codex’s `$skill-installer` method. 2) Check the Python launcher with `python3 --version` on a MacBook or `py --version` on Windows. 3) If the installer path is absent, use the manual fallback. |
| The skill is not listed | 1) Check that the folder is exactly named `writing-natural-korean`. 2) Check that `SKILL.md` is immediately inside that folder. 3) Restart Codex completely and invoke it in a new conversation. |
| A `references` error appears | 1) Check for `references/` below the installed folder. 2) If it is missing, back up and remove the incomplete installation. 3) Recopy the whole repository through the official installer or manual fallback, then repeat the first-use check. |
| Company policy blocks GitHub | 1) Record only the error message and access time. 2) Do not bypass proxy, certificate, or security policy. 3) Ask company IT for approved GitHub access or an approved internal delivery copy. 4) Verify `SKILL.md`, `agents/`, and `references/` before installing that copy. |

This guide does not recommend an unverified third-party `npx` installation command.
