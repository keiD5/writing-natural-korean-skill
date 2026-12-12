# 한국어다운 글쓰기

**한국어** · [English](README.en.md) · [설치와 업데이트](docs/INSTALL.md) · [예문 비교](examples/README.md)

![한국어다운 글쓰기 · Natural Korean Writing](assets/social-preview.png)

**메모를 한 편의 글로 엮고, 이미 쓴 글은 원하는 만큼만 고치세요.** 한국어 수필, 인터뷰, 안내문과 보고서를 다루는 Codex 스킬입니다.

`2.0.0-rc.4` · 정식 출시 전 후보판 · [변경 기록](CHANGELOG.md)

## 메모 세 줄로 시작하기

설치한 뒤 아래 내용을 Codex에 붙여 넣어 보세요.

```text
$writing-natural-korean
아래 메모를 짧은 수필로 엮어 줘. 내 말투로, 본문만.

- 이사 온 날 아버지가 벽에 못을 하나 박았다.
- 시계는 두 번 바꿨다.
- 못은 아직 그 못이다.
```

이런 글이 나올 수 있습니다.

> 시계는 두 번 바꿨다. 못은 아직 그 못이다.
>
> 이사 온 날 아버지가 벽에 박은 못.

마지막 문장은 메모에 담긴 장면에서 멈춥니다. 아버지가 왜 그 자리에 못을 박았는지, 이사한 뒤 몇 년이 흘렀는지는 덧붙이지 않았습니다.

## 어디까지 고칠까요?

| 이렇게 부탁하면 | 스킬이 하는 일 |
|---|---|
| “이 메모를 한 편으로 엮어 줘.” | **재구성** · 장면을 골라 도입과 전개, 결말을 다시 짭니다. |
| “순서는 그대로 두고 읽기 좋게 다듬어 줘.” | **퇴고** · 중복을 덜고 문장과 호흡을 다듬습니다. |
| “띄어쓰기만 봐 줘.” | **교정** · 요청한 오류만 고칩니다. |

글을 수정하지 않고 헷갈리는 대목만 짚거나, 공개 전에 사진과 본문에 함께 남은 식별 단서를 검토할 수도 있습니다. [같은 글을 세 방식으로 고친 예시](examples/README.md)를 비교해 보세요.

## 설치

처음이라면 아래 요청을 **Codex 대화창**에 붙여 넣으세요. 기존판을 쓰고 있다면 먼저 [백업과 업데이트 방법](docs/INSTALL.md#업데이트)을 확인하세요.

```text
$skill-installer
Install https://github.com/keiD5/writing-natural-korean-skill from main.
Use path . and name writing-natural-korean. If already installed, stop and show its location.
```

다음 대화에서 `$writing-natural-korean`을 입력해 위 예문을 실행해 보세요. 목록에 보이지 않으면 Codex를 다시 시작하세요. [MacBook·Windows 설치법과 문제 해결](docs/INSTALL.md)

## 사실과 말투를 지키는 방법

- 메모에 같은 물건이나 직책이 두 번 나와도 같은 대상인지 근거를 확인합니다. 사건의 순서와 원인도 구별합니다.
- 직접 본 일, 전해 들은 일, 보고서에 쓸 수 있는 범위를 나눕니다.
- 대화의 뜸과 농담을 만드는 반복을 살립니다. 진단만 요청하면 수정 원고를 쓰지 않습니다.

v1의 고정된 진단 양식이 필요하면 원하는 항목과 순서를 요청에 적어 주세요. 결과는 입력과 모델에 따라 달라집니다. 중요한 글은 원자료와 대조하세요. 비공개 원고와 개인정보는 공개 이슈에 올리지 마세요.

## 검증과 참여

[검증 범위](docs/VALIDATION.md) · [자동 검사](https://github.com/keiD5/writing-natural-korean-skill/actions/workflows/validate.yml) · [도움받기](SUPPORT.md) · [기여하기](CONTRIBUTING.md) · [보안](SECURITY.md) · [MIT 라이선스](LICENSE)

도움이 됐다면 GitHub에서 **Star**로 표시해 주세요. 개선할 부분은 실제 인물과 무관한 짧은 예문과 함께 알려 주세요.
