# UE5 Pipeline Health Agent

> 이 저장소는 대표 게임 프로젝트가 아니라, Unreal Engine 5 공식 샘플을 활용해 개발 환경 점검 도구를 만든 **보조 프로젝트**입니다. Unreal Engine 게임 제작 실무 경력을 의미하지 않습니다.

Unreal Engine 5 프로젝트의 설정, 로그와 콘텐츠 파일을 읽기 전용으로 확인하고 위험 신호를 JSON, Markdown, HTML 보고서로 정리하는 Python 도구입니다.

## 만든 이유

Unreal Engine 프로젝트에서는 실제 기능 개발에 들어가기 전에도 여러 항목을 확인해야 합니다.

- 긴 로그에서 BuildCookRun과 AutomationTool 실패 찾기
- DDC와 셰이더 안내 메시지 확인
- 누락된 참조와 파일 이름 규칙 확인
- 패키징, 플러그인, 화면 설정과 검증 항목 확인
- 원시 로그를 개발자, 아티스트, QA와 빌드 담당자의 작업으로 정리

이 도구는 첫 번째 점검을 자동화합니다. 프로젝트를 수정하거나 빌드를 자동 실행하지 않고, 근거를 읽고 분류해 다음 행동이 포함된 보고서를 만듭니다.

## 확인된 결과

| 항목 | 결과 |
|---|---|
| 공식 샘플 | Epic Stack O Bot 샘플 분석 |
| 실제 실패 신호 | `ExitCode=1`, `BUILD FAILED` 탐지 |
| AI 사용 방식 | 규칙 기반 결과만 요약하고 발견 항목 번호를 근거로 표시 |
| 보고서 | JSON, Markdown, 독립 실행 HTML |
| 자동화 대응 | 중요도에 따른 종료 코드와 GitHub Actions 예제 |
| 안전 원칙 | 읽기 전용, 자동 수정 없음, RunUAT 자동 실행 없음 |
| 테스트 | 11개 통과 |

## 샘플 분석 결과

| 대상 | 발견 항목 | 중요 | 경고 | 안내 | 점수 |
|---|---:|---:|---:|---:|---:|
| Stack O Bot 공식 샘플 | 20 | 1 | 0 | 19 | 51 |
| 문제 상황 예제 | 24 | 1 | 12 | 11 | 5 |
| 정상 비교 예제 | 1 | 0 | 0 | 1 | 99 |

공식 샘플에서 찾은 대표 신호입니다.

```text
LOG_COOK_001
AutomationTool exiting with ExitCode=1 (Error_Unknown)
BUILD FAILED
```

![Stack O Bot 보고서 화면](docs/assets/stackobot_report_overview.png)

## 동작 과정

```text
UE5 프로젝트 사본
  -> 프로젝트 구조 확인
  -> 설정 파일 확인
  -> 로그 확인
  -> 콘텐츠 파일 확인
  -> findings.json
  -> health_summary.json
  -> ai_summary.json
  -> health_report.md / health_report.html
```

핵심 원칙은 **근거가 먼저이고 AI는 그다음**이라는 것입니다.

규칙 기반 점검기가 먼저 근거가 포함된 발견 항목을 만듭니다. AI 계층은 이미 만들어진 발견 항목만 요약하며 존재하지 않는 문제를 추가할 수 없습니다. 포트폴리오에서는 실제 API 키 없이 실행할 수 있도록 가짜 응답 제공자를 사용합니다.

## 점검 항목

| 점검기 | 읽는 파일 | 확인 내용 |
|---|---|---|
| 프로젝트 | `.uproject` | 엔진 버전, 플러그인, 폴더 구조 |
| 설정 | `Config/*.ini` | DDC, 화면, 검증과 패키징 설정 |
| 로그 | `Saved/Logs/*.log` | BuildCookRun, AutomationTool, 셰이더, DDC, 누락 참조 |
| 콘텐츠 | `Content/**/*.uasset`, `Content/**/*.umap` | 파일 이름, 임시 이름, 경로 호환성과 큰 파일 |

## 실행 방법

### 설치

```powershell
python -m pip install -e .[dev]
```

### Stack O Bot 프로젝트 점검

```powershell
ue5-health scan --project "<StackOBotProject>\StackOBot.uproject" --out reports/stackobot --ai mock
```

### 저장소에 포함된 비교 예제 점검

```powershell
ue5-health scan --project samples/problem_project_snapshot/DemoGame.uproject --out reports/problem --ai mock
ue5-health scan --project samples/healthy_project_snapshot/DemoHealthy.uproject --out reports/healthy --ai mock
```

생성되는 파일입니다.

```text
reports/<target>/
  findings.json
  health_summary.json
  ai_summary.json
  health_report.md
  health_report.html
```

## 자동화 환경에서 사용

중요한 문제가 있을 때만 실패하도록 설정할 수 있습니다.

```powershell
ue5-health scan --project samples/healthy_project_snapshot/DemoHealthy.uproject --out reports/ci --ai mock --fail-on critical
```

- `--fail-on never`
- `--fail-on critical`
- `--fail-on warning`
- `--fail-on info`

GitHub Actions 예제: `.github/workflows/ue5-health-check.yml`

## 테스트

```powershell
$env:PYTHONPATH="src"
python -m pytest
```

예상 결과:

```text
11 passed
```

## 이 프로젝트가 보여주는 경험

- UE5 공식 샘플의 프로젝트 구조와 로그 분석
- Python을 활용한 게임 개발 과정 점검 자동화
- AI가 근거 없이 문제를 만들지 못하도록 제한하는 설계
- 개발자와 비개발자 모두 읽을 수 있는 보고서 생성
- 자동화 환경에 연결할 수 있는 사전 점검 방식

## 상세 문서

- `docs/portfolio_case_study.md`: 프로젝트 사례 설명
- `docs/stackobot_scan_report.md`: Stack O Bot 분석 결과
- `docs/architecture.md`: 구성 요소와 데이터 흐름
- `docs/quality_rules.md`: 점검, 보고서, AI와 테스트 규칙
- `docs/ci_usage.md`: 자동화 환경 사용 방법
- `docs/official_sample_log_strategy.md`: 공식 샘플 로그 활용 전략

[전체 포트폴리오 보기](https://aile1492.notion.site/AI-Game-Development-Portfolio-33413eca6587815c98e5da909b315272)
