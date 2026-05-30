# UE5 Pipeline Health Agent 포트폴리오 제출용 제작 플랜

작성일: 2026-05-31

## 1. 현재 상태 진단

현재 구현된 MVP는 "작동하는 도구"로서는 의미가 있다.

이미 완료된 것:

- `.uproject` scanner
- `Config/*.ini` scanner
- `Saved/Logs/*.log` scanner
- `Content/**/*.uasset`, `Content/**/*.umap` asset scanner
- `findings.json`
- `health_summary.json`
- `ai_summary.json`
- `health_report.md`
- `--ai mock`
- pytest 회귀 테스트
- sample problem snapshot

하지만 제출용 포트폴리오로는 아직 약하다.

약한 이유:

- 샘플 로그가 너무 작고 인위적이다.
- `--ai mock`은 실제 AI Tooling 경험으로 보기 어렵다.
- Markdown report는 기능적이지만 시각적 설득력이 부족하다.
- CI/자동화 연결이 아직 없다.
- 실제 UE5 개발 워크플로우에 어떻게 붙는지 명확히 보여주지 못한다.
- "내가 왜 이 병목을 골랐고 어떻게 개선했는지"를 설명하는 case study가 없다.

따라서 다음 목표는 "로그 파서 MVP"가 아니라 "제출 가능한 AI 기반 UE5 개발 생산성 도구"로 제품화하는 것이다.

## 2. 새 목표

### 프로젝트 포지셔닝

`UE5 Pipeline Health Agent`는 UE5 프로젝트의 반복적인 preflight 점검을 자동화하는 AI 기반 개발 생산성 도구다.

한 줄 소개:

> UE5 프로젝트의 설정, 로그, 에셋 상태를 읽기 전용으로 분석해 빌드/셰이더/DDC/에셋 병목 신호를 찾고, AI가 근거 기반 직군별 액션 플랜을 생성하는 Pipeline Health Check Tool.

### 지원 직무 연결

크로노스튜디오 개발 자동화 엔지니어 공고와 다음처럼 연결한다.

- 게임 개발 전반에 활용되는 AI 도구 설계 및 개발
- 반복 작업 자동화 및 생산성 향상 시스템 구축
- AI Agent를 활용한 개발 워크플로우 최적화
- 내부 개발 생산성을 극대화하기 위한 AI Tooling
- Python 기반 자동화
- Agent / Tool-use / MCP 구조에 대한 이해
- Unity / Unreal 개발 환경 이해

## 3. 제출용 포트폴리오의 최소 기준

이 프로젝트가 포트폴리오로 제출되려면 아래 기준을 만족해야 한다.

### 3.1 실제성

도구가 현실적인 UE5 문제를 다뤄야 한다.

필수:

- 현실적인 BuildCookRun 실패 로그 fixture
- ShaderCompileWorker 또는 shader compile 관련 로그 fixture
- DDC cache miss/path 문제 로그 fixture
- missing reference / failed to load 로그 fixture
- Content naming issue fixture
- Packaging settings / Data Validation / Python scripting 설정 점검

가능하면 추가:

- 실제 UE5 blank project에서 생성한 editor log
- 실제 UE5 packaging 시도에서 나온 AutomationTool log
- 문제 없는 healthy snapshot
- 문제 많은 problem snapshot

### 3.2 결과물 가독성

채용 담당자가 코드를 보지 않아도 결과를 이해해야 한다.

필수:

- `health_report.md`
- `health_report.html`
- sample screenshot
- findings summary table
- role-based action items
- risk priority
- evidence table

### 3.3 AI Tooling 차별점

AI가 단순히 문장을 예쁘게 바꾸는 수준이면 약하다.

필수:

- OpenAI provider adapter
- mock provider와 real provider 분리
- AI 입력은 `findings.json`, `health_summary.json`으로 제한
- AI 출력 schema 고정
- AI action item은 finding id를 반드시 인용
- finding id 없는 AI 출력은 실패 처리
- hallucination guardrail test

### 3.4 자동화 연결

내부 개발 생산성 도구처럼 보이려면 CLI만으로는 부족하다.

필수:

- GitHub Actions 예시
- `--fail-on critical` 옵션
- CI에서 scanner 실행 예시
- report artifact 저장 예시
- command line usage 문서

가능하면 추가:

- UE Data Validation commandlet 연동 가이드
- RunUAT BuildCookRun log 수집 가이드
- pre-commit 또는 nightly check 예시

### 3.5 케이스 스터디

포트폴리오는 기능 나열이 아니라 문제 해결 이야기여야 한다.

필수:

- 문제 정의
- 병목 기준
- 기존 수작업 흐름
- 자동화 후 흐름
- AI 사용 위치
- AI를 제한한 이유
- 테스트와 안전장치
- 실무 확장 가능성
- 크로노스튜디오 공고와의 연결

## 4. 최종 산출물 목록

### 코드 산출물

- Python package
- CLI scanner
- Project scanner
- Config scanner
- Log scanner
- Asset scanner
- JSON report writer
- Markdown report writer
- HTML report writer
- AI provider adapter
- AI guardrail validator
- pytest tests

### 샘플 데이터

- `samples/problem_project_snapshot`
- `samples/healthy_project_snapshot`
- `samples/logs/buildcookrun_failure.log`
- `samples/logs/shader_ddc_warning.log`
- `samples/logs/missing_reference.log`

### 리포트 산출물

- `reports/sample/findings.json`
- `reports/sample/health_summary.json`
- `reports/sample/ai_summary.json`
- `reports/sample/health_report.md`
- `reports/sample/health_report.html`
- `reports/sample/screenshots/report_overview.png`

### 문서 산출물

- `README.md`
- `docs/portfolio_case_study.md`
- `docs/architecture.md`
- `docs/quality_rules.md`
- `docs/ue_integration_guide.md`
- `docs/ai_guardrails.md`
- `docs/portfolio_submission_plan.md`

### 자동화 산출물

- `.github/workflows/ue5-health-check.yml`
- CI 실행 예시
- `--fail-on critical` 동작

## 5. 제작 단계

## Phase 1: Reality Upgrade

목표:

- "가짜 샘플 로그 파서"처럼 보이지 않게 현실적인 UE5 문제 세트를 만든다.

작업:

1. 현재 `DemoGame.log`를 더 현실적인 multi-section 로그로 확장한다.
2. BuildCookRun 실패 로그 fixture를 별도 파일로 만든다.
3. Shader/DDC 경고 로그 fixture를 별도 파일로 만든다.
4. missing reference / redirector 문제 로그 fixture를 만든다.
5. `healthy_project_snapshot`을 만든다.
6. problem snapshot과 healthy snapshot의 리포트 차이를 보여준다.

완료 기준:

- problem snapshot은 critical/warning finding이 의미 있게 나온다.
- healthy snapshot은 낮은 finding count와 높은 health score가 나온다.
- README에서 두 결과를 비교할 수 있다.

## Phase 2: Report Product Upgrade

목표:

- Markdown raw report를 넘어, 포트폴리오에서 한눈에 보이는 결과물을 만든다.

작업:

1. `health_report.md` 구조 개선
2. `health_report.html` 생성기 추가
3. severity badge, category summary, role action section 추가
4. evidence table 개선
5. "Top 5 Risks" 섹션 추가
6. HTML screenshot 생성

완료 기준:

- `reports/sample/health_report.html`을 열면 프로젝트 가치가 바로 보인다.
- 스크린샷 하나만 봐도 이 도구가 무엇을 하는지 설명 가능하다.

## Phase 3: Real AI Tooling Upgrade

목표:

- `--ai mock`에서 벗어나 실제 AI provider adapter와 guardrail을 보여준다.

작업:

1. `--ai mock`, `--ai openai`, `--ai off` 구조 정리
2. OpenAI provider adapter 구현
3. AI input payload schema 작성
4. AI output schema 작성
5. AI output validator 구현
6. finding id 없는 action item을 reject하는 테스트 추가
7. API key가 없을 때 mock으로 graceful fallback

완료 기준:

- API key가 있으면 실제 AI summary 생성
- API key가 없어도 mock mode로 데모 가능
- AI output은 반드시 known finding id만 인용
- hallucination guardrail test 통과

## Phase 4: Automation / CI Upgrade

목표:

- 내부 개발 생산성 도구처럼 자동화 파이프라인에 붙일 수 있게 만든다.

작업:

1. `--fail-on critical` 옵션 추가
2. `--fail-on warning` 옵션 추가
3. exit code 정책 작성
4. GitHub Actions workflow 예시 추가
5. CI artifact로 report 업로드하는 예시 작성
6. README에 CI 사용법 추가

완료 기준:

- critical finding이 있으면 CLI가 non-zero exit code를 반환한다.
- GitHub Actions 예시만 봐도 nightly/preflight check로 확장 가능하다.

## Phase 5: UE Workflow Integration Guide

목표:

- 실제 UE5 팀에서 어떻게 쓰는지 문서로 보여준다.

작업:

1. UE Editor log 위치 문서화
2. AutomationTool / BuildCookRun log 위치 문서화
3. Data Validation commandlet 연결 예시 작성
4. Python Editor Scripting 연동 가능성 설명
5. Perforce/Git LFS/large binary asset 주의사항 정리

완료 기준:

- "이 도구를 실제 UE5 프로젝트에 어디에 붙이면 되는가"가 명확하다.

## Phase 6: Portfolio Packaging

목표:

- GitHub/Notion/자기소개서에서 바로 보여줄 수 있는 형태로 포장한다.

작업:

1. README 첫 화면 재작성
2. architecture diagram 추가
3. sample report screenshot 추가
4. `docs/portfolio_case_study.md` 작성
5. Chrono Studio 공고 대응 bullet 작성
6. Notion 포트폴리오 페이지용 요약 작성
7. 자기소개서/경력기술서 문장으로 변환

완료 기준:

- README 첫 화면에서 문제, 해결, AI 사용, 안전장치, 결과가 1분 안에 이해된다.
- Notion에 붙일 case study가 준비된다.
- 지원서에 넣을 수 있는 3~5개 bullet이 준비된다.

## 6. 권장 제작 일정

### 1일차: Reality Upgrade

- 로그 fixture 확장
- healthy snapshot 추가
- scanner rule 보정
- problem/healthy 결과 비교

### 2일차: Report Product Upgrade

- HTML report writer
- report layout 개선
- screenshot 준비

### 3일차: AI Tooling Upgrade

- OpenAI provider adapter
- structured output schema
- guardrail validator
- AI tests

### 4일차: Automation Upgrade

- `--fail-on` 옵션
- exit code policy
- GitHub Actions 예시
- CI 문서

### 5일차: Portfolio Packaging

- README 개선
- architecture diagram
- case study
- 지원서 bullet
- Notion 포트폴리오 초안

## 7. 제출용 완성 기준

아래 조건을 만족하면 "제출 가능한 포트폴리오"로 본다.

- problem snapshot과 healthy snapshot을 모두 스캔할 수 있다.
- `reports/sample/health_report.html`이 생성된다.
- 실제 AI provider 또는 mock fallback이 동작한다.
- AI action item은 finding id를 반드시 인용한다.
- `--fail-on critical`로 CI 실패 처리가 가능하다.
- pytest가 통과한다.
- README에 데모 명령, 샘플 결과, 아키텍처, AI guardrail이 있다.
- case study 문서가 있다.
- 지원 직무와의 연결 문장이 있다.
- GitHub에 공개 가능한 상태다.

## 8. 포트폴리오에서 강조할 차별점

### 단순 로그 파서가 아니다

로그, config, project metadata, asset snapshot을 함께 보는 pipeline health check 도구다.

### AI가 근거 없이 말하지 못하게 했다

AI는 scanner가 만든 finding만 요약하며, 모든 action item은 finding id를 인용해야 한다.

### 내부 도구로 확장 가능하다

CLI, JSON, HTML report, CI exit code, GitHub Actions 예시를 통해 팀 자동화에 붙일 수 있다.

### Unreal 워크플로우를 이해하고 있다

DDC, ShaderCompileWorker, BuildCookRun, Data Validation, 에셋 네이밍, missing reference 같은 실제 UE 개발 병목을 다룬다.

## 9. 면접 설명 스크립트

> UE5 프로젝트에서 반복적으로 발생하는 셰이더 컴파일, DDC, BuildCookRun 실패, missing reference, 에셋 네이밍 문제를 자동으로 점검하는 Pipeline Health Agent를 만들었습니다. 핵심은 AI가 먼저 추측하지 않도록 scanner가 근거를 구조화하고, AI는 그 finding id를 인용해 직군별 action item을 작성하도록 제한한 점입니다. 이 구조는 내부 개발 생산성 도구로 확장하기 쉽고, CI에서 preflight check로 사용할 수 있게 설계했습니다.

## 10. 다음 즉시 작업

다음 작업은 Phase 1부터 진행한다.

1. `samples/healthy_project_snapshot` 생성
2. `samples/logs/`에 현실적인 로그 fixture 추가
3. scanner가 problem/healthy snapshot을 구분하도록 rule 보정
4. `reports/problem`과 `reports/healthy` 샘플 출력 생성
5. README에 before/after 비교 섹션 추가

