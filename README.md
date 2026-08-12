# writing-natural-korean

사실과 저자 목소리를 보존하면서 한국어 논픽션을 자연스럽게 진단하고 퇴고하는 Codex Agent Skill입니다.

이 스킬은 문장을 그럴듯하게 새로 쓰는 도구보다 **원문을 훼손하지 않는 편집자**에 가깝습니다. 사실, 근거 수준, 행동의 주체와 순서, 미확인 상태, 저자의 서툼과 잠정성을 먼저 고정한 뒤 표현을 다듬습니다.

## 주요 기능

- 한국어 논픽션의 논리, 번역투, 명사화, 피동 표현과 문장 호흡을 진단합니다.
- 원문에 없는 사실, 성과, 감정, 동기와 인과관계를 만들지 않습니다.
- 직접 확인, 간접 전달, 기록상 사실과 미확인 상태를 구분합니다.
- 행동의 주체, 대상, 조건, 횟수, 범위, 시간과 순서를 보존합니다.
- 초보자 경험이나 저자의 불안·서툼을 전문가의 성공담으로 바꾸지 않습니다.
- 공개용 원고에서는 개인정보와 내부 식별 단서를 기능형 가명으로 바꾸도록 돕습니다.
- 진단 요청과 실제 퇴고 요청의 출력 범위를 분리합니다.

## 이런 때 사용하세요

- 에세이, 회고, 실무 사례, 기술 설명을 자연스러운 한국어로 다듬을 때
- AI가 원문에 없던 성공, 숙련, 확인 사실을 덧붙이는 문제를 막고 싶을 때
- 업무 절차의 관문과 순서를 유지하면서 번역투를 줄이고 싶을 때
- 확인된 사실과 아직 확인하지 못한 내용을 분리해야 할 때
- 외부 공개 전에 식별 정보와 내부 경로 노출을 점검할 때

## 설치

### Codex에 요청하기

Codex에서 다음처럼 요청할 수 있습니다.

```text
keiD5/writing-natural-korean-skill 저장소의 스킬을
writing-natural-korean 이름으로 설치해 줘.
```

### Mac 또는 Linux에서 직접 설치하기

```bash
git clone https://github.com/keiD5/writing-natural-korean-skill.git
mkdir -p ~/.codex/skills/writing-natural-korean
cp writing-natural-korean-skill/SKILL.md ~/.codex/skills/writing-natural-korean/
cp -R writing-natural-korean-skill/agents ~/.codex/skills/writing-natural-korean/
cp -R writing-natural-korean-skill/references ~/.codex/skills/writing-natural-korean/
```

이미 같은 이름의 스킬이 있다면 먼저 내용을 확인하고 별도로 백업한 뒤 교체하세요. 설치 후 새 Codex 작업에서 사용하는 것이 안전합니다.

## 사용 예시

### 1. 진단만 요청

```text
$writing-natural-korean

아래 문단의 한국어 표현 문제를 진단해 주세요.
수정 원고는 쓰지 말고 핵심 메시지, 표현 문제, 수정 순서만 알려 주세요.

[문단]
```

### 2. 사실과 목소리를 보존해 퇴고

```text
$writing-natural-korean

아래 회고 문단을 출판용 존댓말로 다듬어 주세요.
새 사실이나 성과를 추가하지 말고, 초보자였던 당시 관점과
아직 확인하지 못한 내용은 그대로 보존해 주세요.

[문단]
```

### 3. 공개 경계 진단

```text
$writing-natural-korean

아래 실무 사례를 외부에 공개하기 전,
공개하면 안 되는 정보 유형과 익명화 순서만 진단해 주세요.
실제 식별값은 답변에 반복하지 마세요.

[문단]
```

## 출력 방식

요청에 따라 다음 모드 중 하나로 동작합니다.

- **진단:** `핵심 메시지 / 표현 문제 / 수정 순서`
- **퇴고:** 수정 원고, 그리고 실제로 보류할 사실이 있을 때만 `사실 보류`
- **공개 경계 진단:** `핵심 문제 / 공개 금지 정보 유형 / 익명화 순서`

자세한 계약은 [SKILL.md](SKILL.md)를 참고하세요.

## 한계

- 사실 확인 서비스가 아닙니다. 제공된 자료 밖의 사실은 검증하지 못합니다.
- 새 책이나 새 장 전체를 대신 쓰기 위한 스킬이 아닙니다.
- 특정 생존 작가의 문체를 복제하지 않습니다.
- 법률, 의료, 보안 또는 개인정보 전문 검토를 대신하지 않습니다.
- 생성형 모델의 결과는 입력과 실행 환경에 따라 달라질 수 있으므로 중요한 공개물은 사람이 최종 검토해야 합니다.

## 개인정보와 공개 주의

비밀번호, 토큰, 인증키, 결제정보, 고객·직원 식별값, 실제 내부 경로와 비공개 원문은 프롬프트나 공개 이슈에 넣지 마세요. 필요한 경우 실제 값을 제거하고 역할 중심의 가명으로 바꾼 사본을 사용하세요.

## v1.0.0 검증

공개 전 합성 데이터만 사용한 블라인드 테스트를 수행했습니다.

- 표적 진단 게이트: **10/10**
- 공식 기능·압박 회귀: **21/21**
- 봉인 실전 POC: **3/3**
- Codex 공식 스킬 구조 validator: **PASS**
- 로컬 경로, 인증정보, 이메일, 심볼릭 링크 검사: **0건**

이 수치는 고정 시험 묶음의 결과이며 모든 입력에 대한 무오류 보증은 아닙니다.

## 파일 구성

```text
.
├── README.md
├── LICENSE
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    ├── evidence-and-voice.md
    ├── korean-prose-guide.md
    └── nonfiction-workflow.md
```

## License

[MIT License](LICENSE)

---

## English summary

A Codex Agent Skill for diagnosing and editing Korean nonfiction while preserving facts, evidence attribution, action relationships, uncertainty, and the author's original voice. It is designed for careful revision—not fact-checking, ghostwriting, or author-style imitation.
