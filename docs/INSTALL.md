# 설치·업데이트·제거 안내

[한국어](INSTALL.md) | [English](INSTALL.en.md)

이 안내는 **OpenAI Codex에서만 공식적으로 시험했습니다.** 다른 Agent Skills 호스트에서는 설치·동작을 확인하지 않았습니다.

## 1. 시작 전 확인

현재 설치 폴더는 MacBook에서는 `~/.codex/skills/writing-natural-korean`, 회사 Windows PowerShell에서는 `$env:USERPROFILE\.codex\skills\writing-natural-korean`입니다. 같은 이름의 폴더가 있으면 설치 도우미가 덮어쓰지 않고 멈춥니다. 먼저 폴더 존재를 확인하고, 있다면 날짜가 붙은 백업을 만드세요.

아래 명령은 **현재 로컬 컴퓨터** 기준입니다. 회사 Windows에서는 PowerShell을 열어 실행하세요. 회사 보안 정책이나 프록시가 GitHub 접근을 막으면 정책을 우회하지 말고 [문제 해결](#문제-해결)의 절차를 따르세요.

## 2. 권장 방법: Codex에서 설치

Codex의 새 대화에서 아래 요청을 먼저 사용하세요.

```text
$skill-installer

Install https://github.com/keiD5/writing-natural-korean-skill as writing-natural-korean.
```

이는 Codex의 설치 도우미에 GitHub 저장소 URL과 설치 이름을 주는 방법입니다. 설치 도우미가 내부에서 실행하는 명령은 아래 형식과 같습니다. 보통 사용자가 이 줄을 직접 입력할 필요는 없습니다.

```text
install-skill-from-github.py --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean
```

설치 뒤 Codex를 완전히 종료한 뒤 다시 열고, [5. 첫 실행 확인](#5-첫-실행-확인)을 수행하세요.

## 3. MacBook: Terminal에서 설치

### 3-1. 기존 폴더 확인과 백업

```bash
skill_dir="$HOME/.codex/skills/writing-natural-korean"
test -e "$skill_dir" && printf 'Existing skill: %s\n' "$skill_dir"
```

위 명령이 기존 경로를 출력하면, 설치·업데이트·롤백 전에 다음처럼 백업합니다.

```bash
backup_dir="$HOME/.codex/skills/writing-natural-korean.backup-$(date +%Y%m%d-%H%M%S)"
test ! -e "$backup_dir" || { printf 'Backup already exists: %s\n' "$backup_dir"; exit 1; }
cp -R "$HOME/.codex/skills/writing-natural-korean" "$backup_dir"
printf 'Backup created: %s\n' "$backup_dir"
```

### 3-2. 공식 도우미 명령

기존 설치 폴더가 있으면 위 백업을 확인한 뒤 해당 **정확한** `writing-natural-korean` 폴더만 제거해야 설치 도우미를 다시 실행할 수 있습니다.

```bash
skill_dir="$HOME/.codex/skills/writing-natural-korean"
test -e "$skill_dir" && rm -rf "$skill_dir"
python3 "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean
```

`Installed writing-natural-korean to ...`가 보이면 설치가 끝난 것입니다.

### 3-3. 수동 설치 대안

설치 도우미를 사용할 수 없지만 GitHub와 `git`에는 접근할 수 있을 때만 사용하세요. 위 3-1의 확인과 백업을 먼저 마쳐야 합니다.

```bash
manual_dir="$(mktemp -d)"
git clone --depth 1 https://github.com/keiD5/writing-natural-korean-skill.git "$manual_dir/source"
mkdir -p "$HOME/.codex/skills"
cp -R "$manual_dir/source" "$HOME/.codex/skills/writing-natural-korean"
```

복사 뒤에는 `SKILL.md`, `agents/`, `references/`가 모두 있는지 [5. 첫 실행 확인](#5-첫-실행-확인)에서 확인합니다. 임시 폴더는 확인이 끝날 때까지 남겨 두면 원인을 살피기 쉽습니다.

## 4. 회사 Windows: PowerShell에서 설치

### 4-1. 기존 폴더 확인과 백업

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
if (Test-Path $skillDir) { Write-Host "Existing skill: $skillDir" }
```

위 명령이 기존 경로를 출력하면, 설치·업데이트·롤백 전에 다음처럼 백업합니다.

```powershell
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$backupDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean.backup-$stamp"
if (Test-Path $backupDir) { throw "Backup already exists: $backupDir" }
Copy-Item $skillDir -Destination $backupDir -Recurse
Write-Host "Backup created: $backupDir"
```

### 4-2. 공식 도우미 명령

기존 설치 폴더가 있으면 위 백업을 확인한 뒤 해당 **정확한** `writing-natural-korean` 폴더만 제거해야 설치 도우미를 다시 실행할 수 있습니다.

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
if (Test-Path $skillDir) { Remove-Item $skillDir -Recurse -Force }
py "$env:USERPROFILE\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" `
  --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean
```

`Installed writing-natural-korean to ...`가 보이면 설치가 끝난 것입니다.

### 4-3. 수동 설치 대안

설치 도우미를 사용할 수 없지만 GitHub와 `git`에는 접근할 수 있을 때만 사용하세요. 위 4-1의 확인과 백업을 먼저 마쳐야 합니다.

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
$manualDir = Join-Path $env:TEMP ("writing-natural-korean-" + (Get-Date -Format "yyyyMMdd-HHmmss"))
git clone --depth 1 https://github.com/keiD5/writing-natural-korean-skill.git "$manualDir\source"
New-Item -ItemType Directory -Force (Join-Path $env:USERPROFILE ".codex\skills") | Out-Null
Copy-Item "$manualDir\source" $skillDir -Recurse
```

복사 뒤에는 `SKILL.md`, `agents/`, `references/`가 모두 있는지 [5. 첫 실행 확인](#5-첫-실행-확인)에서 확인합니다. 임시 폴더는 확인이 끝날 때까지 남겨 두면 원인을 살피기 쉽습니다.

## 5. 첫 실행 확인

1. Codex를 완전히 종료한 뒤 다시 엽니다.
2. 새 대화에서 아래를 입력합니다.

   ```text
   $writing-natural-korean

   아래 문단을 진단해 주세요. 수정 원고는 쓰지 말고 핵심 메시지,
   표현 문제, 수정 순서만 알려 주세요.

   [합성 문단]
   ```

3. 한국어 라벨 `핵심 메시지`, `표현 문제`, `수정 순서`가 보이고 수정 원고가 나오지 않으면 기본 동작이 확인된 것입니다.
4. 파일도 확인합니다.

   MacBook Terminal:

   ```bash
   test -f "$HOME/.codex/skills/writing-natural-korean/SKILL.md" \
     && test -d "$HOME/.codex/skills/writing-natural-korean/agents" \
     && test -d "$HOME/.codex/skills/writing-natural-korean/references" \
     && echo "Required skill files are present."
   ```

   회사 Windows PowerShell:

   ```powershell
   Test-Path "$env:USERPROFILE\.codex\skills\writing-natural-korean\SKILL.md"
   Test-Path "$env:USERPROFILE\.codex\skills\writing-natural-korean\agents"
   Test-Path "$env:USERPROFILE\.codex\skills\writing-natural-korean\references"
   ```

저장소 개발자는 실제 홈 폴더 대신 임시 폴더에서 설치 복원을 검사합니다.

```bash
uv run scripts/validate_repository.py --simulate-install
```

## 6. 업데이트

업데이트는 새 버전을 덮어쓰는 공사가 아니라, 기존 설치를 보관한 뒤 새 설치를 넣는 작업입니다.

1. MacBook은 [3-1](#3-1-기존-폴더-확인과-백업), 회사 Windows는 [4-1](#4-1-기존-폴더-확인과-백업)로 백업합니다.
2. 정확한 기존 `writing-natural-korean` 폴더만 제거합니다.
3. [3-2](#3-2-공식-도우미-명령) 또는 [4-2](#4-2-공식-도우미-명령) 명령을 다시 실행합니다.
4. Codex를 다시 시작하고 [5. 첫 실행 확인](#5-첫-실행-확인)을 다시 합니다.

설치 도우미는 같은 대상 폴더가 있으면 멈추므로, 백업 없이 제거하지 마세요.

## 7. 버전 고정

기본 설치는 저장소의 기본 브랜치를 사용합니다. 재현이 중요하면 검증한 GitHub release tag 또는 전체 commit SHA를 `--ref`에 넣어 설치 버전을 고정하세요. 아래의 `v1.0.0`은 이 문서 작성 시점에 확인한 기존 태그 예시입니다. 새 릴리스를 가정하지 말고 GitHub의 Release 또는 commit 페이지에서 값을 확인한 뒤 바꾸세요.

MacBook Terminal:

```bash
python3 "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean --ref v1.0.0
```

회사 Windows PowerShell:

```powershell
py "$env:USERPROFILE\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" `
  --repo keiD5/writing-natural-korean-skill --path . --name writing-natural-korean --ref v1.0.0
```

기존 설치가 있으면 먼저 [6. 업데이트](#6-업데이트)의 백업·제거 순서를 적용해야 합니다.

## 8. 롤백

문제가 생기면 최신 설치를 사용하기 전에, 날짜가 붙은 백업 폴더를 원래 이름으로 되돌립니다. 백업 폴더 이름과 내용이 맞는지 먼저 확인하세요.

MacBook Terminal:

```bash
skill_dir="$HOME/.codex/skills/writing-natural-korean"
backup_dir="$HOME/.codex/skills/writing-natural-korean.backup-YYYYMMDD-HHMMSS"
test -d "$backup_dir" || { printf 'Backup not found: %s\n' "$backup_dir"; exit 1; }
test -e "$skill_dir" && rm -rf "$skill_dir"
mv "$backup_dir" "$skill_dir"
```

회사 Windows PowerShell:

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
$backupDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean.backup-YYYYMMDD-HHMMSS"
if (-not (Test-Path $backupDir -PathType Container)) { throw "Backup not found: $backupDir" }
if (Test-Path $skillDir) { Remove-Item $skillDir -Recurse -Force }
Move-Item $backupDir $skillDir
```

`YYYYMMDD-HHMMSS`는 3-1 또는 4-1에서 실제로 만든 백업 이름으로 바꿉니다. 롤백 뒤에도 Codex를 다시 시작하고 [5. 첫 실행 확인](#5-첫-실행-확인)을 실행하세요.

## 9. 제거와 문제 해결

### 제거

더 이상 필요하지 않으면 정확한 스킬 폴더만 제거합니다. 원문·다른 스킬·`~/.codex` 전체를 지우지 마세요.

MacBook Terminal:

```bash
skill_dir="$HOME/.codex/skills/writing-natural-korean"
test -e "$skill_dir" && rm -rf "$skill_dir"
test ! -e "$skill_dir" && echo "Skill folder removed."
```

회사 Windows PowerShell:

```powershell
$skillDir = Join-Path $env:USERPROFILE ".codex\skills\writing-natural-korean"
if (Test-Path $skillDir) { Remove-Item $skillDir -Recurse -Force }
if (-not (Test-Path $skillDir)) { Write-Host "Skill folder removed." }
```

제거 뒤 Codex를 완전히 다시 시작하고 새 대화에서 스킬이 더 이상 목록에 없거나 호출되지 않는지 확인하세요.

### 문제 해결

| 증상 | 확인 순서 |
| --- | --- |
| `command not found` 또는 `py`를 찾을 수 없음 | 1) Codex 안의 `$skill-installer` 방식부터 시도합니다. 2) MacBook은 `python3 --version`, Windows는 `py --version`으로 Python 실행기를 확인합니다. 3) 설치 도우미 경로가 없으면 수동 설치 대안을 사용합니다. |
| 스킬이 목록에 없음 | 1) 설치 폴더 이름이 정확히 `writing-natural-korean`인지 확인합니다. 2) `SKILL.md`가 그 폴더 바로 아래 있는지 확인합니다. 3) Codex를 완전히 다시 시작하고 새 대화에서 호출합니다. |
| `references`가 누락되었다는 오류 | 1) 설치 폴더 아래에 `references/`가 있는지 확인합니다. 2) 없다면 불완전한 설치이므로 폴더를 백업한 뒤 제거합니다. 3) 공식 도우미 또는 수동 설치로 저장소 전체를 다시 복사하고 첫 실행 확인을 반복합니다. |
| 회사 보안 정책 때문에 GitHub에 접근할 수 없음 | 1) 오류 메시지와 접속 시각만 기록합니다. 2) 프록시·인증서·보안 정책을 우회하지 않습니다. 3) 회사 IT가 승인한 GitHub 접근 또는 승인된 내부 전달본을 요청합니다. 4) 전달본도 `SKILL.md`, `agents/`, `references/`를 확인한 뒤 설치합니다. |

이 문서는 검증되지 않은 서드파티 `npx` 설치 명령을 권장 방법으로 싣지 않습니다.
