# Architecture

작성일: 2026-05-31

## 목적

UE5 Pipeline Health Agent는 UE5 프로젝트의 반복적인 preflight 점검을 자동화하는 읽기 전용 도구다.

핵심 구조는 다음과 같다.

```mermaid
flowchart LR
  A["UE5 Project Snapshot"] --> B["Project Scanner"]
  A --> C["Config Scanner"]
  A --> D["Log Scanner"]
  A --> E["Asset Scanner"]
  B --> F["findings.json"]
  C --> F
  D --> F
  E --> F
  F --> G["health_summary.json"]
  F --> H["health_report.md"]
  F --> I["health_report.html"]
  F --> J["AI Summary Provider"]
  G --> J
  J --> K["ai_summary.json"]
  K --> H
  K --> I
```

## 핵심 원칙

### Evidence First

스캐너가 먼저 evidence가 있는 finding을 만든다.

각 finding은 최소한 다음 정보를 가진다.

- id
- severity
- category
- source scanner
- evidence path
- why it matters
- recommended action

### AI Second

AI는 원본 프로젝트를 직접 판단하지 않는다.

AI 입력:

- `findings.json`
- `health_summary.json`

AI 출력:

- `ai_summary.json`
- role-based action items
- cited finding ids

### Read-only

MVP와 제출용 버전 모두 기본 동작은 읽기 전용이다.

금지:

- UE 프로젝트 파일 수정
- 자동 redirector fix
- 자동 RunUAT 실행
- 자동 asset rename
- 자동 config rewrite

## 컴포넌트

### CLI

파일:

- `src/ue5_health/cli.py`

역할:

- 입력 `.uproject` 수신
- scanner 실행
- report writer 실행
- AI mock summary 실행
- CI용 fail-on 정책 처리

### Scanners

파일:

- `src/ue5_health/scanners/project_scanner.py`
- `src/ue5_health/scanners/config_scanner.py`
- `src/ue5_health/scanners/log_scanner.py`
- `src/ue5_health/scanners/asset_scanner.py`

역할:

- UE project metadata
- config setting signals
- editor/package log signals
- asset naming/path/size signals

### Reports

파일:

- `src/ue5_health/reports/json_report.py`
- `src/ue5_health/reports/markdown_report.py`
- `src/ue5_health/reports/html_report.py`

역할:

- machine-readable JSON
- review-friendly Markdown
- portfolio-friendly HTML

### AI Summary

파일:

- `src/ue5_health/ai/summarizer.py`
- `src/ue5_health/ai/prompt_templates.py`

현재는 mock provider다.

향후 실제 provider를 붙이더라도 같은 contract를 유지한다.

## Exit Code Policy

CLI는 CI에서 사용할 수 있도록 `--fail-on` 옵션을 제공한다.

- `--fail-on never`: 항상 0
- `--fail-on critical`: critical finding이 있으면 2
- `--fail-on warning`: critical 또는 warning finding이 있으면 2
- `--fail-on info`: finding이 하나라도 있으면 2

이 정책은 GitHub Actions나 nightly preflight check에 연결할 수 있다.

