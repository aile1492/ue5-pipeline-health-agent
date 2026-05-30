# Stack O Bot Scan Report

작성일: 2026-05-31

## 확인한 프로젝트

Epic 공식 샘플 Stack O Bot 프로젝트를 로컬에서 확인했다.

프로젝트 경로:

```text
<StackOBotProject>\StackOBot.uproject
```

확인된 엔진 버전:

```text
EngineAssociation: 5.7
```

확인된 로그:

```text
<StackOBotProject>\Saved\Logs\StackOBot.log
<StackOBotProject>\Saved\Logs\cef3.log
```

## 스캔 명령

```powershell
$env:PYTHONPATH='src'
$env:PYTHONDONTWRITEBYTECODE='1'
python -m ue5_health scan --project '<StackOBotProject>\StackOBot.uproject' --out reports/stackobot --ai mock
```

## 스캔 결과

```text
Findings: 20
Health score: 51
critical: 1
warning: 0
info: 19
```

생성 산출물:

- `reports/stackobot/findings.json`
- `reports/stackobot/health_summary.json`
- `reports/stackobot/ai_summary.json`
- `reports/stackobot/health_report.md`
- `reports/stackobot/health_report.html`

## 중요한 발견

Stack O Bot은 공식 샘플이지만 현재 로컬 로그에서 실제 AutomationTool 실패가 발견되었다.

관련 로그:

```text
System.IO.FileNotFoundException: Could not find file '<StackOBotProject>\Intermediate\TurnkeyReport_0.log'.
AutomationTool exiting with ExitCode=1 (Error_Unknown)
BUILD FAILED
```

따라서 `LOG_COOK_001` critical finding은 false positive가 아니라 실제 로컬 실행 로그 기반 finding이다.

## 규칙 보정 내용

공식 샘플을 실제로 스캔하면서 false positive가 발견되어 rule을 보정했다.

보정 전 문제:

- `Running AutomationTool...` 같은 정상 시작 라인을 critical로 볼 수 있었다.
- `LogDerivedDataCache: Display` 계열 일반 로그를 warning으로 볼 수 있었다.
- `LogShaderCompilers: Display` 계열 일반 로그를 warning으로 볼 수 있었다.
- `aqProf.dll` 같은 profiler DLL load 실패를 missing asset reference로 볼 수 있었다.
- `__ExternalActors__` 아래 자동 생성 asset을 naming violation으로 볼 수 있었다.

보정 후:

- cook/build finding은 실제 실패 신호가 있을 때만 critical로 처리한다.
- shader/DDC finding은 warning/error 로그 레벨 중심으로 처리한다.
- DLL load failure는 asset reference finding에서 제외한다.
- `__ExternalActors__`, `__ExternalObjects__`는 asset naming scan에서 제외한다.
- unrecognized naming prefix는 warning이 아니라 info로 처리한다.

## 의미

이 스캔은 포트폴리오에 매우 유용하다.

이유:

- 임의 샘플이 아니라 Epic 공식 샘플 프로젝트를 대상으로 했다.
- 실제 editor log에서 AutomationTool 실패를 잡았다.
- 공식 샘플 적용 과정에서 false positive를 찾아 scanner rule을 개선했다.
- 이 과정 자체가 "AI Tooling을 실무형 도구로 보정하는 과정"으로 설명 가능하다.

## 다음 작업

다음 단계는 실제 packaging/cook을 한 번 더 실행해서 AutomationTool 로그를 별도 수집하는 것이다.

수집 후보:

```text
<AutomationToolLogDir>/Log.txt
```

이 로그를 sanitized fixture로 저장하면 BuildCookRun 분석 신뢰도가 더 올라간다.

