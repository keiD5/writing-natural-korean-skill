# Synthetic examples

[한국어](README.md) | [English](README.en.md)

These three examples use **synthetic data** with no personal information, private source text, or real internal paths. The skill edits Korean text, so the source passages and fixed output labels remain in Korean; the English instructions and notes explain how to use them. The outputs show representative shapes rather than guaranteed wording, and natural phrasing can vary with the model and the input.

## 1. Diagnosis only

### Input

```text
$writing-natural-korean

Diagnose the paragraph below. Do not write a revised passage; give only the core message,
expression problems, and revision order.

완료 확인 전 파일 업로드의 진행은 하지 말아야 한다. 오류가 발생하면
즉시 다시 실행을 하지 말고 로그 확인을 해야 한다.
```

### Representative output shape

```text
핵심 메시지: 이 문단은 완료 확인 전 파일 업로드를 하지 않는 조건과, 오류가 발생하면 즉시 다시 실행하지 말고 로그를 확인해야 한다는 원칙을 설명합니다.

표현 문제:
1. 명사화
2. 불필요한 부정 표현의 반복

수정 순서: 완료 확인 전이라는 조건과, 오류 발생 시 즉시 재실행하지 말고 로그를 확인하는 관계를 유지한 채 명사형 표현을 직접 동사로 바꿉니다.
```

Because this is a diagnosis request, it does not create a revised passage. The fixed Korean labels mean “Core message / Expression problems / Revision order.” The result preserves the condition “before completion is confirmed” and the source relationship that, when an error occurs, the user must not rerun immediately and must check the log. “Immediately” modifies only the rerun prohibition.

## 2. Revise while preserving facts and voice

### Input

```text
$writing-natural-korean

Revise this memoir paragraph in publication-style Korean honorifics. Do not add facts or successes;
preserve the beginner’s perspective and anything not yet verified.

저는 처음이라 설정 화면을 여러 번 읽었습니다. 기록에는 연결이 끝났다고
적혀 있었지만, 기록에 적힌 연결과 제가 본 화면이 같은 요청을 가리키는지는 아직 확인하지 못했습니다.
```

### Representative output shape

```text
수정 원고: 저는 처음이어서 설정 화면을 여러 번 읽었습니다. 기록에는 연결이 끝났다고 적혀 있었지만, 기록에 적힌 연결과 제가 본 화면이 같은 요청을 가리키는지는 아직 확인하지 못했습니다.

사실 보류: 기록에 적힌 연결과 제가 본 화면이 같은 요청을 가리키는지는 아직 확인하지 못했습니다.
```

The fixed Korean output labels mean “revised passage” and “fact held back.” The result does not turn “several times,” the author’s beginner perspective, the record’s claim, or the “not yet verified” state into success or certainty.

## 3. Public-boundary diagnosis

### Input

```text
$writing-natural-korean

Before publishing the synthetic work case below, diagnose only the information types that must not
be public and the anonymization order. Do not repeat real identifiers in the response.

합성 사례에는 직원 식별값, PC, IP, 내부 저장 위치, 고객, 도면, 로그,
라이선스가 섞여 있습니다.
```

### Representative output shape

```text
핵심 문제: 이 합성 사례에는 공개 전에 제거하거나 기능형 가명으로 바꿔야 할 식별 단서가 섞여 있습니다.

공개 금지 정보 유형: 직원 식별값, PC, IP, 내부 저장 위치, 고객, 도면, 로그, 라이선스

익명화 순서: 고유값 제거 → 기능형 가명 치환 → 재식별 가능성 재검사
```

The fixed Korean output labels mean “Core issue / Information types not for publication / Anonymization order.” The output does not repeat a real name, account, IP address, or internal path. Anonymization does not replace separate publication approval or specialist review.
