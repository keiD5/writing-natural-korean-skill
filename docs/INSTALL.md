# 설치와 업데이트

[한국어](INSTALL.md) · [English](INSTALL.en.md) · [처음으로](../README.md)

대상은 Codex용 `writing-natural-korean`입니다. `main`의 스킬 버전은 `2.0.0-rc.4`입니다. 이미 쓰고 있다면 [업데이트](#업데이트)부터 읽으세요. 처음 설치할 때는 아래 세 방법 중 하나만 선택하세요.

## 1. Codex 대화창에서 설치

아래 요청을 Codex 대화창에 붙여 넣으세요. 설치 도우미가 같은 이름의 폴더를 발견하면 기존 위치를 확인하세요.

```text
$skill-installer
Install https://github.com/keiD5/writing-natural-korean-skill from main.
Use path . and name writing-natural-korean. If already installed, stop and show its location.
```

이 저장소는 최상위에 `SKILL.md`가 있습니다. 도우미로 `--path .`을 선택하면 문서·테스트 등도 복사될 수 있습니다. 실행에 필요한 파일만 원하면 3번 방법을 쓰세요.

## 2. 설치 도우미를 직접 실행

Codex에 설치 도우미가 있고 Python 3을 사용할 수 있을 때 선택하세요. 아래 명령은 도우미의 기본 위치를 사용합니다. 사용자 지정 `CODEX_HOME`이 있으면 그 아래에서 찾습니다.

### MacBook 터미널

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

위치가 다르거나 `py`를 찾을 수 없으면 1번이나 3번을 사용하세요. 회사에서 GitHub나 스크립트 실행을 제한하면 사내 IT 정책을 따르세요.

특정 버전을 고정하려면 `--ref main`에서 `main`을 검토한 전체 커밋 SHA로 바꾸세요. 후보판 이름 자체가 Git 태그라는 뜻은 아닙니다. `v1.0.0`은 이전 버전입니다.

## 3. 핵심 파일만 직접 설치

1. [저장소](https://github.com/keiD5/writing-natural-korean-skill)에서 **Code → Download ZIP**을 누른 뒤 압축을 풉니다.
2. Finder의 **이동 → 폴더로 이동**에서 `~/.agents/skills`을 열거나 Windows 파일 탐색기 주소창에 `%USERPROFILE%\.agents\skills`를 입력합니다. 없는 폴더는 만듭니다.
3. 그 안에 빈 `writing-natural-korean` 폴더를 만들고 아래 구조로 파일을 복사합니다. 폴더를 한 겹 더 만들지 마세요.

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

[공식 스킬 문서](https://developers.openai.com/codex/skills/)의 사용자 설치 경로와 일부 설치 도우미의 기본 경로가 다를 수 있습니다. 기존 설치가 있으면 그 경로 하나만 관리하세요.

## 설치 확인

다음 대화에서 아래 요청을 시도하세요. 목록에 나타나지 않으면 Codex를 다시 시작합니다.

```text
$writing-natural-korean
띄어쓰기만 고쳐 줘. 본문만 보내 줘.

책을 한권 샀다. 한권만 사려고 했다.
```

기대하는 본문은 “책을 한 권 샀다. 한 권만 사려고 했다.”입니다. 같은 문장이 반복돼도 교정 범위를 넘어서 줄이지 않는지 보세요. 실제 로드 여부는 스킬 선택 표시와 아래 파일 위치도 함께 확인하세요.

### MacBook에서 파일 찾기

```bash
for skill_root in "${CODEX_HOME:-$HOME/.codex}/skills" "$HOME/.agents/skills"; do
  skill_dir="$skill_root/writing-natural-korean"
  if [ -f "$skill_dir/SKILL.md" ]; then
    printf '%s\n' "$skill_dir"
    grep '^  version:' "$skill_dir/SKILL.md"
  fi
done
```

### Windows에서 파일 찾기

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

설치 폴더 위치와 버전을 확인합니다. v1은 버전 줄이 없을 수 있습니다. 결과가 두 개라면 사용할 한 곳을 정하고 나머지는 검색 경로 밖에 보관하세요.

## 업데이트

1. 위 방법으로 현재 폴더를 찾습니다. 새 파일은 먼저 별도 위치에 준비하세요.
2. Finder 또는 파일 탐색기에서 기존 `writing-natural-korean` 폴더만 문서 폴더 안의 새 날짜별 백업 폴더로 옮깁니다. 백업 안에서 `SKILL.md`와 하위 폴더가 열리는지 확인하세요.
3. 기존 설치 방식으로 빈 자리에 새 버전을 설치합니다. v1의 참고자료와 새 파일을 섞지 마세요. 설치 확인 예제를 다시 실행하세요.

## 복원과 제거

문제가 생기면 새 폴더를 별도 위치로 옮긴 다음, 백업한 `writing-natural-korean` 폴더를 원래 자리에 되돌립니다. 제거만 원하면 해당 스킬 폴더를 검색 경로 밖으로 옮겨 보관하세요. 다른 스킬과 상위 폴더는 그대로 둡니다. Codex를 다시 열어 선택 목록과 파일 위치를 확인하세요.

## 문제 해결

스킬이 보이지 않으면 폴더 이름과 바로 아래의 `SKILL.md`를 확인하세요. 참고자료 오류가 나면 네 개 파일을 모두 같은 버전에서 가져왔는지 확인하세요. 회사 Windows에서 접근이 막히면 차단된 단계만 기록하고 [지원 안내](../SUPPORT.md)를 참고하세요.
