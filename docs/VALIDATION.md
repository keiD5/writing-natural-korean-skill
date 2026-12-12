# 검증 방법과 한계

[한국어](VALIDATION.md) · [English](VALIDATION.en.md) · [설치 안내](INSTALL.md)

## 어떤 파일을 확인하나요?

`2.0.0-rc.4`의 필수 파일은 다음 여섯 개입니다. 각 파일의 SHA-256을 [검사표](../tests/core-hashes.sha256)와 [검증기 안의 기준값](../scripts/repository_validation_models.py)에 대조합니다. Windows의 CRLF 줄바꿈은 LF로 바꿔 계산합니다. 파일을 고치면서 검사표만 바꿔도 검증은 실패합니다.

- [SKILL.md](../SKILL.md)
- [agents/openai.yaml](../agents/openai.yaml)
- [references/meaning.md](../references/meaning.md)
- [references/privacy.md](../references/privacy.md)
- [references/reconstruction.md](../references/reconstruction.md)
- [references/voice.md](../references/voice.md)

## 로컬에서 다시 확인하기

저장소 최상위 폴더에서 실행하세요. 개발 검증에는 Python 3.11 이상과 [uv](https://docs.astral.sh/uv/getting-started/installation/)가 필요합니다. Mac 터미널과 Windows PowerShell에서 같은 명령을 사용합니다. Windows의 임시 설치 시험에는 `pwsh`가 필요합니다. 일반 스킬 사용자는 이 과정을 건너뛰어도 됩니다.

```text
uv sync --locked --dev
uv run --frozen pytest
uv run --frozen ruff check scripts tests
uv run --frozen basedpyright scripts tests
uv run --frozen python scripts/validate_repository.py --simulate-install
```

검증기는 YAML 구문, 문서 짝의 제목 단계, 로컬 링크와 연결된 제목, 심볼릭 링크, 이미지 크기, 일부 민감 문자열 패턴을 검사합니다. 임시 폴더에서는 설치·백업·교체·복원·제거를 시험합니다. 실제 사용자 폴더나 GitHub 설치 도우미를 실행 대상으로 삼지 않습니다.

## 실제 문장의 품질 확인

[예문](../examples/README.md)에 서로 다른 요청을 붙이고 결과를 비교하세요. 교정이 원문을 과하게 손보지는 않는지, 퇴고가 전개를 지키는지, 재구성이 다른 메모의 인물·사건·원인을 근거 없이 하나로 합치지는 않는지 살펴보세요.

기계 검사는 글의 자연스러움이나 사실관계를 보증하지 않습니다. 이전 버전의 평가 수치는 이번 후보의 성능을 나타내지 않습니다. 운영체제별 결과는 [GitHub Actions](https://github.com/keiD5/writing-natural-korean-skill/actions/workflows/validate.yml)에서 해당 커밋을 선택해 확인하세요.
