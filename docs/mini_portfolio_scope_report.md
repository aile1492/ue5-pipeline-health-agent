# Mini Portfolio Scope Report

작성일: 2026-05-31

## 목적

크로노스튜디오 개발 자동화 엔지니어 공고에 맞춰, 너무 큰 프로젝트가 되지 않으면서도 "UE5 개발 환경을 이해하고 AI Tooling으로 생산성 병목을 줄일 수 있다"는 것을 보여주는 미니 포트폴리오 범위를 정의한다.

## 결론

만들 것은 `UE5 Pipeline Health Agent`다.

한 줄 설명:

> UE5 프로젝트 폴더를 스캔해 Config, 로그, 에셋 이름, 대형 파일, DDC/빌드/쿡/셰이더 위험 신호를 자동 점검하고, AI가 직군별 액션 아이템 리포트를 생성하는 개발 생산성 도구.

이 프로젝트는 게임 하나를 새로 만드는 것이 아니라, 게임 제작팀이 매일 겪는 반복 점검 업무를 줄이는 도구다. 크로노스튜디오 공고의 "게임 개발 전반에 활용되는 AI 도구", "반복 작업 자동화", "AI Agent 워크플로우", "내부 개발 생산성 극대화"와 직접 연결된다.

## 왜 이걸 만들어야 하는가

### 1. 공식 UE 문서가 이미 검증/자동화 필요성을 말한다

Epic의 Data Validation 문서는 이름 규칙, 성능 budget, 순환 의존성 검사를 대표적인 validation use case로 제시한다. 또한 command line에서 `UnrealEditor-Cmd.exe <PROJECT_NAME>.uproject -run=DataValidation`로 CI에 붙일 수 있다고 설명한다.

즉 "에셋 검증 자동화"는 임의로 만든 아이디어가 아니라 UE가 공식으로 지원하는 워크플로우다.

### 2. UE5는 Python으로 Editor/Asset production pipeline 자동화가 가능하다

Epic 문서는 Python Editor Script Plugin을 통해 Unreal Editor, Project Asset, Level content에 접근할 수 있다고 설명한다. 또한 command line에서 Python script를 실행하거나 headless commandlet 방식으로 실행할 수 있다.

따라서 미니 프로젝트는 처음부터 C++ 플러그인까지 가지 않아도, Python 기반 자동화로 충분히 실무적 가치를 보여줄 수 있다.

### 3. 빌드/쿡/패키징은 공식적으로 UAT/BuildCookRun 기반이다

Epic 문서에 따르면 UE의 cook/package/build 흐름은 Automation Tool과 `BuildCookRun`으로 처리된다. command line을 직접 구성하는 것은 실수 가능성이 커서 Project Launcher가 생성한 command line을 참고하는 것도 권장된다.

따라서 로그를 분석하고 다음 command suggestion을 만드는 도구는 실제 생산성 병목과 연결된다.

### 4. 대형 프로젝트에서는 에셋 이름/구조 문제가 커진다

Epic의 recommended asset naming convention 문서는 대형 프로젝트에서 공통 naming convention을 초기에 정하면 검색, 충돌 방지, 모호성 제거에 도움이 된다고 설명한다.

TA팀/개발 자동화 포지션에서는 이런 규칙을 자동 점검하고 리포트화하는 능력이 중요하다.

### 5. 시장에도 비슷한 방향의 검증 도구가 있다

FabReady는 Unreal/Fab 제출용 automated preflight QA를 표방하며, editor 또는 commandlet에서 실행되고 HTML/JSON report와 CI-ready exit code를 제공한다고 설명한다. 이 사례는 "Unreal asset validation + deterministic report + CI"가 실제로 가치 있는 툴 범주라는 것을 보여준다.

우리 프로젝트는 Marketplace 제출 검사가 아니라, 내부 개발팀의 프로젝트 health check와 AI 요약에 초점을 둔다.

## 만들지 말아야 할 것

미니 포트폴리오 범위에서는 아래를 하지 않는다.

- UE5 게임 자체 제작
- 복잡한 UE C++ 플러그인
- Editor UI/Slate/UMG 툴
- 자동 수정 기능
- Perforce 서버 연동
- Unreal Insights trace parser 전체 구현
- World Partition/HLOD 실제 빌드 자동화
- LLM이 프로젝트 파일을 직접 수정하는 기능

이유:

- 범위가 커지면 완성도가 낮아진다.
- 크로노스튜디오 공고는 게임 콘텐츠 제작보다 AI Tooling/자동화 역량을 요구한다.
- 포트폴리오에서는 "작지만 실제 병목을 정확히 찌른 도구"가 더 설득력 있다.

## MVP 범위

### 이름

UE5 Pipeline Health Agent

### 입력

```text
python -m ue5_health scan --project "C:\Path\MyGame\MyGame.uproject"
```

### 출력

```text
reports/
  health_report.md
  health_summary.json
  findings.json
```

### MVP 기능

#### 1. 프로젝트 구조 스캔

- `.uproject` 읽기
- 프로젝트 이름, engine association, plugins 요약
- `Config/`, `Content/`, `Source/`, `Saved/Logs/` 존재 여부 확인

#### 2. Config 검사

- `Config/DefaultEngine.ini`
- `Config/DefaultGame.ini`
- `Config/DefaultEditor.ini`
- Shared DDC 설정 후보 탐지
- Data Validation, Python, Editor Scripting 관련 플러그인 활성화 여부 탐지
- Lumen/Nanite/Virtual Shadow Maps 같은 고비용 기능 키워드 요약

#### 3. 로그 검사

- `Saved/Logs/*.log`
- `AutomationTool/Logs` 경로를 옵션으로 추가 입력 가능
- error/warning 추출
- 다음 카테고리로 분류
  - Shader / ShaderCompileWorker
  - DerivedDataCache / DDC
  - Cook / Package / BuildCookRun / UAT
  - Asset / redirector / missing reference
  - WorldPartition / HLOD / Streaming
  - Plugin / module load

#### 4. 에셋 규칙 검사

- `Content/` 아래 파일 목록 수집
- `.uasset`, `.umap` 대형 파일 Top N
- Epic recommended asset naming convention 기반 prefix 검사
- 금지 패턴 검사
  - `NewBlueprint`
  - `Untitled`
  - `Test`
  - `Backup`
  - `Final_Final`
  - 한글/공백/특수문자 옵션 경고

#### 5. 리포트 생성

- severity: critical / warning / info
- 직군별 action item
  - Programmer
  - Technical Artist
  - Artist
  - QA
  - Build/DevOps
- 관련 UE 문서 링크
- Claude Code/Cursor에 넘길 follow-up prompt

#### 6. AI 요약

MVP에서는 rule-based findings를 먼저 만들고, AI는 그 결과만 요약한다.

AI 역할:

- 긴 로그 요약
- 우선순위 정리
- 원인 후보 설명
- 직군별 action item 작성
- 다음에 실행할 command suggestion 작성

AI가 하지 않는 일:

- 프로젝트 파일 직접 수정
- 확실하지 않은 원인 단정
- 렌더링/성능 수치 조작
- 빌드 command 자동 실행

## 추천 기술 스택

### 1차 MVP

- Python 3.11+
- 표준 라이브러리 중심
  - `pathlib`
  - `json`
  - `configparser`
  - `re`
  - `argparse`
  - `datetime`
- Markdown report writer
- JSON output

### 2차 확장

- FastAPI
- Next.js dashboard
- Rich CLI output
- OpenAI/Anthropic/Groq provider adapter
- HuggingFace sentence-transformers 기반 docs retrieval

## 구현 구조

```text
ue5-pipeline-health-agent/
  README.md
  docs/
    ue5_bottleneck_research.md
    mini_portfolio_scope_report.md
  src/
    ue5_health/
      __init__.py
      cli.py
      scanners/
        project_scanner.py
        config_scanner.py
        log_scanner.py
        asset_scanner.py
      rules/
        naming_rules.py
        ddc_rules.py
        build_rules.py
        severity.py
      reports/
        markdown_report.py
        json_report.py
      ai/
        summarizer.py
        prompts.py
  samples/
    sample_project_snapshot/
    sample_logs/
  reports/
    sample_health_report.md
    sample_health_summary.json
```

## 구현 순서

### Step 1: Offline Scanner

목표:

- Unreal 설치 없이도 샘플 폴더로 동작하게 만든다.

구현:

- `.uproject` parser
- Config parser
- Log parser
- Asset filename scanner
- JSON findings 생성

완료 기준:

- `samples/sample_project_snapshot`을 스캔해 findings가 나온다.

### Step 2: Report Generator

목표:

- 포트폴리오에서 읽기 좋은 Markdown 리포트를 만든다.

구현:

- Executive summary
- Findings by severity
- Category summary
- Role-based action items
- Reference links
- Follow-up prompts

완료 기준:

- `reports/sample_health_report.md`가 생성된다.

### Step 3: AI Summary

목표:

- AI Tooling 포지션에 맞게 "Agent가 리포트를 정리한다"는 그림을 만든다.

구현:

- `--ai off` 기본값
- `--ai mock` 샘플 리포트 생성
- `--ai provider`는 env key가 있으면 사용
- AI prompt는 rule-based findings JSON만 입력으로 받는다.

완료 기준:

- AI 없이도 동작하고, AI가 있으면 action item 품질이 좋아진다.

### Step 4: Unreal Integration Guide

목표:

- 실제 UE 프로젝트에 붙일 수 있는 방향을 보여준다.

구현:

- DataValidation commandlet 실행 예시
- Python script commandlet 실행 예시
- RunUAT BuildCookRun 로그 수집 예시

완료 기준:

- README에 "실제 UE 프로젝트에서 어떻게 쓰는지"가 보인다.

## 포트폴리오에서 보여줄 것

### README 첫 화면

- 문제: UE5 프로젝트는 셰이더/DDC/쿡/에셋 규칙/로그 분석이 반복 병목이다.
- 해결: 프로젝트 폴더를 스캔해 health report를 자동 생성한다.
- AI: rule-based findings를 기반으로 직군별 액션 아이템을 작성한다.
- 안전성: 자동 수정은 하지 않고, 검증 가능한 근거와 제안만 제공한다.

### 스크린샷/샘플

- CLI 실행 화면
- Markdown report 일부
- JSON findings
- AI action item 섹션

### 면접용 설명

> UE5 대형 프로젝트에서 개발자가 겪는 병목을 직접 조사한 뒤, 셰이더/DDC, cook/package, 에셋 네이밍, 로그 경고처럼 반복적으로 확인해야 하는 항목을 자동화 대상으로 선정했습니다. 이 도구는 프로젝트 파일을 직접 수정하지 않고, 먼저 rule-based scanner로 근거를 수집한 뒤 AI가 직군별 액션 아이템을 정리하도록 설계했습니다. 내부 개발팀에 도입할 때 hallucination과 자동 수정 리스크를 낮추기 위해 AI는 판단 보조와 리포트 작성에만 사용했습니다.

## 왜 이 범위가 적절한가

### 너무 작지 않다

- UE5 프로젝트 구조를 실제로 이해해야 한다.
- 공고의 AI Tooling / Agent / 자동화 요구사항과 맞는다.
- Python/TypeScript/AI API 확장 가능성을 보여준다.

### 너무 크지 않다

- Unreal C++ 플러그인을 만들지 않는다.
- 복잡한 Editor UI를 만들지 않는다.
- 자동 수정이나 빌드 실행을 하지 않는다.
- 샘플 프로젝트 없이도 snapshot 기반으로 검증할 수 있다.

### 포트폴리오 설명이 쉽다

- 문제: UE5 개발 병목
- 해결: 자동 스캔 + 리포트
- AI: 로그/검사 결과 요약과 액션 아이템
- 안전성: rule-based evidence first
- 확장성: CI, DataValidation, RunUAT, Dashboard

## 3일 MVP 일정

### Day 1

- 프로젝트 scaffold
- `.uproject`, Config, Content, Logs scanner
- findings JSON 출력

### Day 2

- rule system
- severity 분류
- Markdown report 생성
- sample project snapshot 작성

### Day 3

- AI mock/provider adapter
- README 작성
- sample report 생성
- 포트폴리오용 이미지/요약 문장 작성

## 5일 확장 일정

### Day 4

- HuggingFace sentence-transformers 또는 간단 docs retrieval 추가
- 관련 UE 문서 추천 기능

### Day 5

- FastAPI 또는 HTML report viewer
- Notion 포트폴리오용 case study 작성

## 참고 자료

- Epic Python Editor Scripting: https://dev.epicgames.com/documentation/en-us/unreal-engine/scripting-the-unreal-editor-using-python
- Epic Data Validation: https://dev.epicgames.com/documentation/unreal-engine/data-validation-in-unreal-engine
- Epic Build Operations / UAT / BuildCookRun: https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine
- Epic Recommended Asset Naming: https://dev.epicgames.com/documentation/en-us/unreal-engine/recommended-asset-naming-conventions-in-unreal-engine-projects
- FabReady automated Unreal QA reference: https://www.fabready.dev/
- AutoUE multi-agent UE research: https://arxiv.org/abs/2603.07106

