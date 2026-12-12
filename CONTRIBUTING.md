# Contributing / 기여하기

작은 문제부터 함께 고쳐 주세요. 핵심 스킬의 사실·근거·저자 목소리 보호 계약은
의도 없이 바꾸지 않습니다.

Please start small. Do not change the skill's fact, evidence, or author-voice
protection contract unintentionally.

## Flow / 순서

1. **작은 이슈 / Small issue** — 기존 이슈를 확인하거나, 버그·개선 요청 양식으로
   범위와 기대 결과를 적습니다. 실제 원고, 비공개 자료, 비밀값은 올리지 말고 합성
   예시만 사용합니다.
2. **브랜치 / Branch** — 설명적인 이름의 개인 브랜치를 만듭니다.
3. **테스트 / Test** — 관련 검사를 실행합니다. 전체 검증 환경에서는 아래 명령을
   사용합니다.

   ```bash
   uv sync --locked --dev
   uv run --frozen pytest
   uv run --frozen ruff check scripts tests
   uv run --frozen basedpyright scripts tests
   uv run --frozen python scripts/validate_repository.py --simulate-install
   ```

   검사 환경을 실행할 수 없으면 이유와 실행하지 못한 범위를 PR에 적습니다.
4. **PR** — 변경 목적, 영향 파일, 검증 결과, 개인정보·비밀정보 제거 여부를 PR
   템플릿에 따라 적습니다.

For documentation-only changes, run the applicable checks and state what you
checked. For behavior changes, add or update an automated check where practical.

## Review boundaries / 검토 경계

- 실제 원고, 고객·직원 식별 정보, 내부 경로, 비밀번호·토큰·키는 이슈·PR·로그에
  넣지 않습니다. 역할 중심의 합성 예시로 바꿉니다.
- `SKILL.md`, `agents/openai.yaml`, `references/*.md` 변경은 핵심 동작 변경입니다.
  해시 기준과 검증을 함께 검토할 수 있도록 PR에 명확히 설명합니다.
- 유지보수자는 자원봉사 기준으로 검토합니다. 모든 제안의 병합이나 응답을 보장하지
  않습니다.

For a core change, review the six required files in [Validation](docs/VALIDATION.en.md).
Update the manifest and independent baseline only after reviewing the behavior.
Include a synthetic example explaining the intended scope of the edit.

## Good first contribution / 처음 기여하기 좋은 범위

오탈자, 깨진 링크, 합성 예시의 명확성, 설치 안내의 재현성처럼 독립적으로 검증할 수
있는 작은 개선을 권합니다. 큰 정책 또는 핵심 동작 변경은 먼저 이슈에서 논의해 주세요.
