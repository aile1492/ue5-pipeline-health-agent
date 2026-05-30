# Portfolio Case Study: UE5 Pipeline Health Agent

작성일: 2026-05-31

## 1. 프로젝트 요약

`UE5 Pipeline Health Agent`는 Unreal Engine 5 프로젝트의 반복적인 preflight 점검을 자동화하는 개발 생산성 도구다.

이 도구는 `.uproject`, `Config/*.ini`, `Saved/Logs/*.log`, `Content` 에셋 스냅샷을 읽기 전용으로 분석하고, 빌드/셰이더/DDC/에셋/설정 관련 위험 신호를 `findings.json`, `health_summary.json`, `health_report.html`로 정리한다.

핵심 포지셔닝:

> UE5 게임을 만드는 프로젝트가 아니라, UE5 개발팀의 반복적인 로그/설정/에셋 점검을 줄이는 AI Tooling 포트폴리오.

## 2. 문제 정의

UE5 개발에서는 실제 기능 구현 외에도 반복적인 점검 비용이 발생한다.

대표적인 병목:

- ShaderCompileWorker 또는 shader compile warning 확인
- Derived Data Cache 설정 및 cache miss 확인
- BuildCookRun / AutomationTool 실패 로그 분석
- missing reference, failed load, redirector 의심 로그 확인
- Content 폴더의 asset naming, 임시 파일, 대형 파일 확인
- packaging, validation, plugin, rendering setting 확인

이 작업은 한 직군만의 문제가 아니다.

- Programmer: build, cook, module, config 문제를 확인한다.
- Technical Artist: shader, DDC, validation, asset pipeline 문제를 확인한다.
- Artist: naming, temporary asset, large asset, reference 문제를 확인한다.
- QA: packaging failure, missing reference, smoke test blocker를 확인한다.
- Build/DevOps: CI, UAT, report artifact, fail policy를 관리한다.

문제는 이들이 같은 로그를 각자 다시 읽고, 같은 원인을 다른 표현으로 다시 정리한다는 점이다.

## 3. 목표

목표는 단순 로그 파서가 아니라, 내부 개발 도구로 확장 가능한 preflight health check pipeline을 만드는 것이다.

설계 목표:

- UE 프로젝트 파일을 수정하지 않는다.
- scanner가 먼저 근거를 수집한다.
- AI는 근거 기반 action item만 생성한다.
- 모든 action item은 finding id를 인용한다.
- JSON, Markdown, HTML report를 생성한다.
- CI에서 fail-on policy로 사용할 수 있다.
- Unreal 설치가 없는 환경에서도 샘플 snapshot으로 테스트할 수 있다.
- 공식 UE sample project에도 적용해 rule을 보정한다.

## 4. 구현 구조

```text
UE5 project snapshot
  -> project scanner
  -> config scanner
  -> log scanner
  -> asset scanner
  -> findings.json
  -> health_summary.json
  -> ai_summary.json
  -> health_report.md
  -> health_report.html
```

구현한 scanner:

- Project scanner: `.uproject`, engine association, plugin readiness, folder structure
- Config scanner: Shared DDC, rendering feature, validation, packaging settings
- Log scanner: AutomationTool, BuildCookRun, shader, DDC, asset reference, World Partition signals
- Asset scanner: naming prefix, temporary names, path compatibility, largest assets

구현한 output:

- `findings.json`: machine-readable finding list
- `health_summary.json`: severity/category/score summary
- `ai_summary.json`: role-based mock AI action items
- `health_report.md`: review-friendly Markdown
- `health_report.html`: portfolio-friendly standalone report

## 5. Evidence First, AI Second

이 프로젝트의 핵심은 AI를 먼저 쓰지 않는 것이다.

AI가 raw log를 직접 읽고 자유롭게 답하면 다음 문제가 생긴다.

- 없는 문제를 만들 수 있다.
- 실제 evidence 위치를 추적하기 어렵다.
- 내부 도구로 배포했을 때 신뢰하기 어렵다.
- 자동 수정과 연결될 경우 위험해질 수 있다.

그래서 AI는 scanner가 생성한 `findings.json`과 `health_summary.json`에서만 요약한다.

현재 포트폴리오 버전은 실제 API key 없이 동작하도록 `--ai mock`을 사용한다. 실제 OpenAI provider는 같은 contract 뒤에 붙일 수 있지만, 제출용 포트폴리오에서는 API key 없이도 구조와 guardrail을 검증할 수 있게 했다.

AI guardrail:

- known finding id만 인용한다.
- project file을 수정하지 않는다.
- action item은 role별로 나눈다.
- evidence 없는 문제를 만들지 않는다.
- 테스트에서 unknown finding id 인용을 실패 처리한다.

## 6. 공식 샘플 적용: Stack O Bot

포트폴리오 신뢰도를 높이기 위해 Epic 공식 sample project인 Stack O Bot을 생성하고 실제 editor log를 스캔했다.

대상:

```text
<StackOBotProject>\StackOBot.uproject
```

확인된 로그:

```text
<StackOBotProject>\Saved\Logs\StackOBot.log
```

스캔 결과:

```text
Findings: 20
Health score: 51
critical: 1
warning: 0
info: 19
```

핵심 finding:

```text
LOG_COOK_001
AutomationTool exiting with ExitCode=1 (Error_Unknown)
BUILD FAILED
```

중요한 점은 Stack O Bot이 공식 샘플이라는 것이다. 그럼에도 로컬 로그에는 실제 AutomationTool 실패가 남아 있었고, scanner는 이를 critical finding으로 잡았다.

## 7. Rule Calibration

공식 샘플을 실제로 스캔하면서 false positive도 발견했다.

처음에는 다음 신호를 과하게 문제로 잡았다.

- `Running AutomationTool...` 같은 정상 시작 라인
- `LogDerivedDataCache: Display` 일반 로그
- `LogShaderCompilers: Display` 일반 로그
- `aqProf.dll` profiler DLL load 실패
- `__ExternalActors__` 아래 UE 자동 생성 파일
- 프로젝트별 custom naming prefix

이를 바탕으로 rule을 보정했다.

보정 후:

- cook/build는 실제 실패 신호가 있을 때만 critical로 처리한다.
- shader/DDC는 warning/error 로그 레벨 중심으로 처리한다.
- DLL load failure는 asset reference 문제에서 제외한다.
- `__ExternalActors__`, `__ExternalObjects__`는 naming scan에서 제외한다.
- unrecognized naming prefix는 warning이 아니라 info로 처리한다.

이 과정은 포트폴리오에서 중요한 의미를 가진다.

> 도구를 만든 뒤 공식 샘플에 적용하고, 실제 결과를 보고 false positive를 줄이도록 rule을 보정했다.

즉 단순 구현이 아니라, 실무형 내부 도구를 다듬는 과정을 보여준다.

## 8. 결과 비교

| Target | Findings | Critical | Warning | Info | Health Score |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stack O Bot official sample | 20 | 1 | 0 | 19 | 51 |
| Synthetic problem snapshot | 24 | 1 | 12 | 11 | 5 |
| Healthy comparison snapshot | 1 | 0 | 0 | 1 | 99 |

이 비교는 scanner가 문제 많은 snapshot, 정상에 가까운 snapshot, 공식 sample project를 구분할 수 있음을 보여준다.

포트폴리오용 시각 자료:

- `docs/assets/stackobot_report_overview.png`
- `docs/assets/problem_report_overview.png`

## 9. CI / Workflow Integration

CLI는 CI에서 사용할 수 있도록 `--fail-on` 옵션을 제공한다.

```powershell
ue5-health scan --project samples/healthy_project_snapshot/DemoHealthy.uproject --out reports/ci --ai mock --fail-on critical
```

정책:

- `--fail-on never`: 탐색/리포트용
- `--fail-on critical`: PR preflight 추천
- `--fail-on warning`: nightly strict check 후보
- `--fail-on info`: rule tuning용

GitHub Actions 예시도 포함했다.

```text
.github/workflows/ue5-health-check.yml
```

## 10. 테스트

현재 테스트 결과:

```text
11 passed
```

검증하는 것:

- problem snapshot에서 기대 finding 생성
- healthy snapshot high score 유지
- JSON/Markdown/HTML/AI summary 생성
- AI summary가 unknown finding id를 인용하지 않음
- scanner가 sample project files를 수정하지 않음
- `--fail-on critical` exit code 정책 동작

## 11. 지원 직무 연결

크로노스튜디오 개발 자동화 엔지니어 공고와 연결되는 지점:

- 게임 개발 전반에 활용되는 AI 도구 설계 및 개발
- 반복 작업 자동화 및 생산성 향상 시스템 구축
- AI Agent를 활용한 개발 워크플로우 최적화
- 내부 개발 생산성 극대화를 위한 AI Tooling 제작
- Python 기반 자동화
- Unreal 개발 환경 이해
- Agent / Tool-use 구조에 대한 관심과 실험

면접에서 설명할 수 있는 핵심 문장:

> UE5 Pipeline Health Agent는 UE5 프로젝트의 로그, 설정, 에셋 상태를 읽기 전용으로 분석해 BuildCookRun, DDC, shader, validation, asset hygiene 신호를 자동 정리하는 도구입니다. 특히 Epic 공식 Stack O Bot 샘플을 실제로 스캔해 AutomationTool 실패를 잡았고, false positive를 줄이도록 scanner rule을 보정했습니다. AI는 raw log를 자유롭게 추측하지 않고, scanner가 만든 finding id를 인용해 직군별 action item을 생성하도록 제한했습니다.

## 12. 한계와 다음 확장

현재 한계:

- 실제 OpenAI provider는 연결하지 않았다.
- UAT/BuildCookRun을 자동 실행하지 않는다.
- UE Editor plugin UI는 없다.
- Unreal Insights trace parsing은 범위 밖이다.

다음 확장:

- OpenAI provider adapter 추가
- AutomationTool log sanitizer 추가
- Data Validation commandlet 결과 import
- HTML report screenshot 자동 생성
- Notion 포트폴리오 페이지로 정리
- GitHub 공개 repo 정리
