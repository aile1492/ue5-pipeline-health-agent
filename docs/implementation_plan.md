# UE5 Pipeline Health Agent 제작 상세 플랜

작성일: 2026-05-31

## 1. 프로젝트 정의

### 프로젝트명

`UE5 Pipeline Health Agent`

### 한 줄 설명

UE5 프로젝트 폴더와 로그를 읽기 전용으로 분석해, 셰이더/DDC/쿡/패키징/에셋 규칙/프로젝트 구조의 위험 신호를 자동 탐지하고 AI가 직군별 액션 아이템 리포트를 생성하는 개발 생산성 도구.

### 목표 포지셔닝

이 프로젝트는 "AI로 게임을 만든 사례"가 아니라 "게임 개발팀의 반복 점검 업무를 AI Tooling과 자동화로 줄이는 사례"다. 크로노스튜디오 개발 자동화 엔지니어 공고의 핵심 키워드인 AI 도구 설계, 반복 작업 자동화, AI Agent 워크플로우, 내부 개발 생산성 향상에 직접 대응한다.

## 2. 만들려는 문제 해결

UE5 개발에서 자주 반복되는 병목은 다음과 같다.

- 셰이더 컴파일, DDC 문제로 인한 반복 대기
- cook/package/BuildCookRun 실패 로그 확인
- Content 폴더의 에셋 네이밍, 대형 파일, 임시 파일 방치
- Config 설정과 plugin 활성화 상태 확인
- 아티스트, 프로그래머, TA, QA, Build/DevOps가 같은 로그를 각자 해석해야 하는 비효율

이 프로젝트는 위 문제를 "자동 스캔 -> 구조화된 findings -> 사람이 읽는 report -> AI 요약" 흐름으로 줄인다.

## 3. 핵심 설계 원칙

### Evidence First, AI Second

AI가 먼저 판단하지 않는다. deterministic scanner가 먼저 파일과 로그에서 근거를 수집하고, AI는 그 결과만 요약한다.

### Read-only by Default

MVP에서는 UE 프로젝트 파일을 수정하지 않는다. 자동 수정, 빌드 실행, RunUAT 실행은 하지 않고 진단과 제안만 제공한다.

### Unreal 설치 없이 검증 가능

포트폴리오 심사자가 UE5를 설치하지 않아도 샘플 프로젝트 스냅샷으로 CLI, 리포트, 테스트를 확인할 수 있어야 한다.

### Agent-readable Output

모든 핵심 결과는 JSON으로 먼저 저장한다. Markdown report와 AI summary는 JSON findings에서 파생된다.

## 4. 최종 산출물

### MVP 산출물

- Python CLI 도구
- `.uproject` / `Config` / `Saved/Logs` / `Content` scanner
- `findings.json`
- `health_summary.json`
- `health_report.md`
- `--ai mock` 기반 AI 요약 데모
- 샘플 UE5 프로젝트 스냅샷
- pytest 기반 회귀 테스트
- README 데모 문서

### 포트폴리오 산출물

- GitHub README
- 샘플 실행 명령
- 샘플 리포트
- findings JSON 예시
- "하네스 엔지니어링 적용 사례" 섹션
- 크로노스튜디오 직무 대응 설명

## 5. MVP 기능 범위

### 5.1 Project Scanner

입력:

- `.uproject`
- 프로젝트 루트 폴더

검사:

- `.uproject` JSON 파싱 가능 여부
- 프로젝트명, EngineAssociation, Plugins 요약
- `Config`, `Content`, `Source`, `Saved/Logs` 존재 여부
- Python/Editor Scripting/Data Validation 관련 plugin 활성화 여부

출력 예:

- `PROJECT_STRUCTURE_001`: 필수 폴더 누락
- `PROJECT_PLUGIN_001`: Python Editor Script Plugin 비활성화
- `PROJECT_PARSE_001`: `.uproject` 파싱 실패

### 5.2 Config Scanner

입력:

- `Config/DefaultEngine.ini`
- `Config/DefaultGame.ini`
- `Config/DefaultEditor.ini`

검사:

- DDC 관련 설정 후보
- Lumen/Nanite/Virtual Shadow Maps 키워드
- Asset Manager/Data Validation 관련 키워드
- 플랫폼/패키징 관련 설정 후보

출력 예:

- `CONFIG_DDC_001`: Shared DDC 설정 근거 없음
- `CONFIG_RENDER_001`: 고비용 렌더링 기능 사용 흔적
- `CONFIG_VALIDATION_001`: validation 관련 설정 근거 없음

### 5.3 Log Scanner

입력:

- `Saved/Logs/*.log`
- 옵션: AutomationTool 로그 폴더

검사:

- Error/Warning 라인 추출
- ShaderCompileWorker, Shader, PSO 키워드
- DDC, DerivedDataCache 키워드
- Cook, Package, BuildCookRun, UAT 키워드
- missing reference, redirector, failed to load 키워드
- WorldPartition, HLOD, Streaming 키워드

출력 예:

- `LOG_ERROR_001`: Error 라인 발견
- `LOG_SHADER_001`: Shader compile 관련 warning 발견
- `LOG_DDC_001`: DDC 관련 문제 신호 발견
- `LOG_COOK_001`: cook/package 실패 신호 발견
- `LOG_ASSET_REF_001`: missing reference 또는 load 실패 발견

### 5.4 Asset Scanner

입력:

- `Content/**/*.uasset`
- `Content/**/*.umap`
- 기타 파일명

검사:

- Epic recommended asset naming convention 기반 prefix 검사
- 임시/나쁜 이름 패턴
- 공백/특수문자/한글 파일명 옵션 경고
- 대형 `.uasset`, `.umap` Top N
- `NewBlueprint`, `Untitled`, `Backup`, `Final_Final`, `Test` 등 패턴

출력 예:

- `ASSET_NAMING_001`: 권장 prefix 없는 에셋
- `ASSET_TEMP_001`: 임시/백업성 이름 발견
- `ASSET_SIZE_001`: 대형 에셋 Top N
- `ASSET_PATH_001`: 경로/파일명 호환성 위험 후보

## 6. 데이터 흐름

```text
UE5 Project Snapshot
  -> project_scanner
  -> config_scanner
  -> log_scanner
  -> asset_scanner
  -> findings.json
  -> health_summary.json
  -> health_report.md
  -> AI role-based action items
```

### 핵심 규칙

- scanner는 target project를 수정하지 않는다.
- scanner는 findings list만 만든다.
- report generator는 findings를 읽어 Markdown을 만든다.
- AI summarizer는 findings와 summary JSON만 읽는다.
- AI가 생성한 action item은 반드시 finding id를 인용한다.

## 7. 추천 구현 구조

```text
ue5-pipeline-health-agent/
  AGENTS.md
  README.md
  pyproject.toml
  docs/
    implementation_plan.md
    architecture.md
    quality_rules.md
    ue5_bottleneck_research.md
    mini_portfolio_scope_report.md
    harness_engineering_plan.md
  src/
    ue5_health/
      __init__.py
      cli.py
      models.py
      scanners/
        __init__.py
        project_scanner.py
        config_scanner.py
        log_scanner.py
        asset_scanner.py
      rules/
        __init__.py
        severity.py
        references.py
        naming_rules.py
      reports/
        __init__.py
        json_report.py
        markdown_report.py
      ai/
        __init__.py
        summarizer.py
        prompt_templates.py
  samples/
    problem_project_snapshot/
      DemoGame.uproject
      Config/
      Content/
      Saved/Logs/
    healthy_project_snapshot/
  reports/
    sample/
      findings.json
      health_summary.json
      health_report.md
  tests/
    fixtures/
    test_project_scanner.py
    test_config_scanner.py
    test_log_scanner.py
    test_asset_scanner.py
    test_report_consistency.py
```

## 8. Finding Schema

모든 finding은 같은 형태를 사용한다.

```json
{
  "id": "LOG_SHADER_001",
  "title": "Shader compile warning detected",
  "severity": "warning",
  "category": "shader",
  "source": "log_scanner",
  "evidence": {
    "path": "Saved/Logs/DemoGame.log",
    "line": 128,
    "snippet": "ShaderCompileWorker warning..."
  },
  "why_it_matters": "Repeated shader compile issues can slow iteration and may indicate DDC or shader cache problems.",
  "recommended_action": "Check DDC settings and review shader compile logs before the next cook/package run.",
  "roles": ["Programmer", "Technical Artist", "Build/DevOps"],
  "references": [
    "https://dev.epicgames.com/documentation/en-us/unreal-engine/derived-data-cache"
  ]
}
```

필수 필드:

- `id`
- `title`
- `severity`
- `category`
- `source`
- `evidence`
- `why_it_matters`
- `recommended_action`

## 9. CLI 설계

### 기본 스캔

```powershell
python -m ue5_health scan --project "C:\Path\DemoGame\DemoGame.uproject" --out reports/latest
```

### 샘플 프로젝트 스캔

```powershell
python -m ue5_health scan --project samples/problem_project_snapshot/DemoGame.uproject --out reports/sample
```

### AI mock 요약 포함

```powershell
python -m ue5_health scan --project samples/problem_project_snapshot/DemoGame.uproject --out reports/sample --ai mock
```

### JSON만 출력

```powershell
python -m ue5_health scan --project samples/problem_project_snapshot/DemoGame.uproject --format json
```

### 테스트

```powershell
python -m pytest
```

## 10. Report 구성

`health_report.md`는 다음 구조로 만든다.

```text
# UE5 Pipeline Health Report

## Executive Summary
## Health Score
## Findings by Severity
## Findings by Category
## Role-based Action Items
  - Programmer
  - Technical Artist
  - Artist
  - QA
  - Build/DevOps
## Evidence Table
## Suggested Follow-up Prompts
## References
```

### Health Score

MVP에서는 단순 규칙으로 계산한다.

- 시작 점수: 100
- critical: -30
- warning: -8
- info: -1
- 최저 점수: 0

점수는 절대 성능 점수가 아니라 "점검 우선순위 지표"로 설명한다.

## 11. AI Summary 설계

### MVP 모드

AI는 2단계로 구현한다.

1. `--ai off`: 기본값. deterministic report만 생성.
2. `--ai mock`: 실제 API 없이 고정된 템플릿으로 AI 요약 형태를 보여줌.

추후 확장:

- `--ai openai`
- `--ai anthropic`
- `--ai local`

### AI 입력 제한

AI는 다음 파일만 읽는다.

- `findings.json`
- `health_summary.json`

AI가 직접 UE 프로젝트 파일, 로그 원문 전체, Config 전체를 읽지 않게 한다. 이렇게 해야 hallucination과 과도한 추측을 줄일 수 있다.

### AI 출력 규칙

- 모든 action item은 finding id를 포함한다.
- 증거가 없는 문제는 만들지 않는다.
- 자동 수정 command를 생성하지 않는다.
- 위험한 command는 `manual review required`로 표시한다.
- 직군별로 해야 할 일을 분리한다.

## 12. 테스트 전략

### Unit Tests

- `.uproject` 파싱 성공/실패
- Config 키워드 감지
- Log 패턴 감지
- Asset naming rule 감지
- Finding schema validation

### Golden Fixture Tests

샘플 프로젝트에 의도적으로 문제를 넣고, 기대 finding이 반드시 나오는지 검증한다.

예:

- 로그에 `ShaderCompileWorker` warning 1개 삽입
- 기대 finding: `LOG_SHADER_001`
- 테스트 실패 조건: 해당 finding이 없거나 evidence path가 없음

### Report Consistency Tests

- Markdown report의 finding id가 `findings.json`에 존재해야 한다.
- AI action item이 모르는 finding id를 인용하면 실패한다.
- 모든 critical/warning finding은 recommended_action을 가져야 한다.

### Safety Tests

- scanner 실행 전후 target project 파일 hash 또는 timestamp가 바뀌지 않아야 한다.
- `RunUAT`, `UnrealEditor-Cmd`, delete/move 명령을 자동 실행하지 않아야 한다.
- output은 지정된 `--out` 폴더에만 생성되어야 한다.

## 13. 단계별 제작 일정

### Phase 0: Harness Setup

목표:

- 에이전트와 사람이 같은 방향을 보도록 프로젝트 기본 구조를 만든다.

작업:

- `README.md` 초안 작성
- `pyproject.toml` 생성
- `src/`, `samples/`, `reports/`, `tests/` 폴더 생성
- `docs/architecture.md` 작성
- `docs/quality_rules.md` 작성

완료 기준:

- 새로 들어온 사람이 `README.md`와 `AGENTS.md`만 보고 프로젝트 의도를 이해할 수 있다.

### Phase 1: Domain Model & Schema

목표:

- 모든 scanner와 report가 공유할 데이터 구조를 먼저 고정한다.

작업:

- `Finding` 모델 작성
- `Evidence` 모델 작성
- `HealthSummary` 모델 작성
- severity/category enum 정의
- JSON 직렬화 함수 작성

완료 기준:

- 샘플 finding을 JSON으로 저장하고 다시 읽을 수 있다.

### Phase 2: Deterministic Scanners

목표:

- AI 없이도 의미 있는 findings를 생성한다.

작업:

- `project_scanner.py`
- `config_scanner.py`
- `log_scanner.py`
- `asset_scanner.py`
- scanner 통합 실행기

완료 기준:

- 샘플 프로젝트 스냅샷에서 최소 8개 이상의 의도된 finding이 생성된다.

### Phase 3: Report Generator

목표:

- findings를 포트폴리오에 보여줄 수 있는 형태로 만든다.

작업:

- `findings.json`
- `health_summary.json`
- `health_report.md`
- health score 계산
- 직군별 action item 생성

완료 기준:

- `reports/sample/health_report.md`만 읽어도 문제, 근거, 다음 행동이 이해된다.

### Phase 4: AI Summary Harness

목표:

- AI Agent가 evidence를 기반으로 요약하는 구조를 보여준다.

작업:

- `--ai off`
- `--ai mock`
- prompt template 작성
- AI output consistency test

완료 기준:

- AI summary의 모든 action item이 finding id를 인용한다.

### Phase 5: Portfolio Polish

목표:

- 채용 담당자와 면접관이 3분 안에 가치를 이해하게 만든다.

작업:

- README 완성
- sample report 첨부
- 실행 GIF 또는 스크린샷 준비
- Chrono Studio 직무 대응 문장 작성
- Notion 포트폴리오용 case study 초안 작성

완료 기준:

- "문제 -> 자동화 -> 근거 -> AI 요약 -> 안전장치 -> 확장 가능성"이 README 첫 화면에서 보인다.

## 14. 3일 MVP 플랜

### Day 1

- 프로젝트 scaffold
- 모델/schema
- 샘플 UE5 snapshot
- project/config scanner
- 기본 CLI

완료 결과:

- `.uproject`와 Config를 읽어 `findings.json` 생성

### Day 2

- log scanner
- asset scanner
- severity/rules
- Markdown report
- pytest fixture

완료 결과:

- 샘플 프로젝트에서 `health_report.md` 생성

### Day 3

- AI mock summary
- report consistency tests
- README
- 포트폴리오 설명 문구

완료 결과:

- GitHub에 올릴 수 있는 MVP 상태

## 15. 5일 완성도 강화 플랜

### Day 4

- OpenAI/Anthropic provider adapter 중 하나 추가
- reference table 정리
- UE 공식 문서 링크 연결
- 더 현실적인 sample log 추가

### Day 5

- HTML report 또는 간단 dashboard 후보 검토
- 실행 화면 캡처
- Notion case study 작성
- 자기소개서/경력기술서용 bullet 작성

## 16. 리스크와 범위 통제

### 리스크: UE5 실제 실행까지 욕심낼 가능성

대응:

- MVP는 snapshot scanner로 제한한다.
- UE integration은 문서와 command 예시만 제공한다.

### 리스크: AI가 근거 없는 내용을 만들 가능성

대응:

- findings JSON만 입력한다.
- action item은 finding id 인용을 필수로 한다.
- consistency test를 만든다.

### 리스크: 단순 로그 파서처럼 보일 가능성

대응:

- 직군별 action item과 health score를 제공한다.
- UE5 병목 리서치 문서와 연결한다.
- 하네스 엔지니어링 설계를 README에 명시한다.

### 리스크: 너무 많은 규칙을 넣다 완성도가 떨어질 가능성

대응:

- MVP rule은 10~15개로 제한한다.
- 확장 rule은 backlog로 분리한다.

## 17. MVP 완료 기준

MVP는 아래 조건을 만족하면 완료로 본다.

- Unreal 설치 없이 샘플 프로젝트 스캔 가능
- `findings.json`, `health_summary.json`, `health_report.md` 생성
- 모든 warning/critical finding에 evidence와 recommended_action 존재
- AI mock summary가 finding id를 인용
- pytest 통과
- README에 설치/실행/샘플 결과/설계 의도가 포함
- 포트폴리오에서 "AI 게임 개발 자동화 도구"로 설명 가능

## 18. 면접용 설명 방향

면접에서는 다음 흐름으로 설명한다.

> UE5 대형 프로젝트에서는 셰이더 컴파일, DDC, cook/package 실패, 에셋 네이밍, 로그 분석이 반복적인 병목이 됩니다. 저는 이 문제를 게임 콘텐츠 제작이 아니라 개발 파이프라인 자동화 관점에서 접근했습니다. UE5 Pipeline Health Agent는 프로젝트와 로그를 읽기 전용으로 스캔해 rule-based findings를 만들고, AI는 그 근거를 바탕으로 직군별 액션 아이템을 정리합니다. 핵심은 AI가 임의로 판단하지 않도록 evidence-first 하네스를 만들었다는 점입니다.

## 19. 다음 작업 목록

즉시 진행할 순서는 다음과 같다.

1. `README.md` 초안 작성
2. `pyproject.toml` 작성
3. `src/ue5_health` 패키지 생성
4. `models.py`에서 Finding schema 구현
5. `samples/problem_project_snapshot` 생성
6. project/config scanner부터 구현
7. 첫 `findings.json` 생성
