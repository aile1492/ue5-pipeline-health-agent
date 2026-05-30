# UE5 Development Bottleneck Research

작성일: 2026-05-31

## 목적

크로노스튜디오 개발 자동화 엔지니어 공고에 맞춰, UE5 게임 개발에서 개발자들이 반복적으로 겪는 병목을 조사하고, 미니 프로젝트로 해결 가능한 범위를 정리한다.

## 결론 요약

포트폴리오 미니 프로젝트는 "UE5 게임을 하나 더 만드는 것"보다 "UE5 프로젝트의 반복 점검과 병목 진단을 자동화하는 도구"가 더 적합하다.

가장 추천하는 주제는 다음이다.

> UE5 Pipeline Health Agent: UE5 프로젝트의 설정, 로그, 에셋 규칙, 빌드/쿡/셰이더 관련 위험 신호를 자동 분석하고 AI 리포트를 생성하는 개발 자동화 도구.

이 주제는 크로노스튜디오 공고의 다음 항목과 직접 맞는다.

- 게임 개발 전반에 활용되는 AI 도구 설계 및 개발
- 반복 작업 자동화 및 생산성 향상 시스템 구축
- AI Agent를 활용한 개발 워크플로우 최적화
- 내부 개발 생산성 극대화를 위한 AI Tooling 제작
- Unreal Engine 이해도 보완

## 주요 병목 순위

### 1. 셰이더 컴파일 / DDC / 첫 실행 대기 시간

#### 왜 병목인가

UE 에셋은 사용 전에 플랫폼별 derived data가 필요하고, 대표적으로 머티리얼 셰이더 컴파일이 발생한다. Epic 문서에서도 팀 단위에서는 Shared DDC를 강하게 권장하며, 한 사람이 처리한 derived data를 다른 사람이 재사용하면 대부분의 처리 시간을 줄일 수 있다고 설명한다.

커뮤니티 포럼에서도 "UE5를 열 때마다 shader compile이 반복된다", "30분 이상 기다린다"는 불만이 자주 보인다. 특히 DDC 경로가 잘못되었거나, 로컬/공유 DDC 정책이 없거나, 캐시가 자주 무효화되면 모든 개발자가 같은 비용을 반복해서 낸다.

#### 미니 프로젝트로 케어 가능한 부분

- `DefaultEngine.ini`에서 Shared DDC 설정 유무 검사
- `Saved/Logs/*.log`에서 shader compile, DDC miss, ShaderCompileWorker 관련 경고 추출
- DDC 경로, 환경변수, 프로젝트 DDC Pak 사용 여부 점검
- "팀에 Shared DDC가 없다", "로컬 DDC가 자주 지워지는 구조다" 같은 리포트 생성

#### 포트폴리오 가치

TA팀/엔진팀/개발지원팀이 실제로 관심 가질 만한 생산성 이슈다. 그래픽 품질을 직접 구현하지 않아도, 그래픽 개발 과정의 대기 시간을 줄이는 도구로 포지셔닝할 수 있다.

### 2. Cook / Package / BuildCookRun 시간과 실패 분석

#### 왜 병목인가

UE 패키징은 UAT의 `BuildCookRun` 단계로 build, cook, stage, package, deploy, run을 진행한다. 대형 프로젝트에서는 cook 시간이 길어지고, 실패 로그도 길어져 원인 파악이 늦어진다. Epic의 Unreal Insights 문서도 긴 cook 시간이 큰 프로젝트 팀의 생산성에 영향을 준다고 설명한다.

#### 미니 프로젝트로 케어 가능한 부분

- `RunUAT`, `BuildCookRun`, `Cook`, `Package` 로그 파싱
- error/warning을 파일, 에셋, 플러그인, 플랫폼별로 분류
- cook duration 또는 패키지별 문제 후보를 리포트화
- "반복되는 실패 원인 Top N" 추출
- 다음 실행에 필요한 command 예시 생성

#### 포트폴리오 가치

크로노스튜디오처럼 PC/콘솔 멀티플랫폼 대형 프로젝트를 개발하는 조직에서는 빌드/패키징 실패 분석 자동화가 실무적이다.

### 3. 에셋 네이밍 / 성능 예산 / 의존성 검증

#### 왜 병목인가

Epic의 Data Validation 문서는 이름 규칙, 공간/성능 budget, cyclic dependency 검사를 대표적인 validation use case로 제시한다. 에셋 수가 늘어날수록 네이밍, 폴더 구조, 의존성, 크기, 참조 관계 문제는 사람이 수동으로 잡기 어렵다.

#### 미니 프로젝트로 케어 가능한 부분

- `Content/` 폴더 파일명 prefix 규칙 검사
- `.uasset`, `.umap` 크기 기준 경고
- 금지 폴더, 임시 폴더, redirector 의심 파일 패턴 검사
- 에셋 타입별 naming convention rule 적용
- Data Validation commandlet 실행 가이드 생성

#### 포트폴리오 가치

아트, 기획, 코드, QA 모두와 연결된다. 공고의 "게임 개발 전반(아트, 기획, 코드, QA 등)에 활용되는 AI 도구"와 가장 넓게 맞는다.

### 4. 성능 최적화를 너무 늦게 시작하는 문제

#### 왜 병목인가

UE5는 Nanite, Lumen, Virtual Shadow Maps, World Partition 등 고급 기능을 제공하지만, 성능 목표와 플랫폼 제약을 늦게 확인하면 후반부에 큰 비용이 생긴다. Epic 문서에서는 Unreal Insights, Stat commands, RenderDoc 등을 통해 CPU/GPU/memory/network를 프로파일링할 수 있다고 설명한다.

#### 미니 프로젝트로 케어 가능한 부분

- 로그에서 FPS, hitch, PSO, shader stutter 관련 문구 추출
- 프로젝트 설정에서 Lumen/Nanite/VSM 사용 여부 요약
- 플랫폼별 성능 리스크 체크리스트 생성
- Unreal Insights trace 위치와 리포트 작성 템플릿 제공

#### 포트폴리오 가치

TA팀의 플랫폼 최적화/그래픽 표현/성능 관리와 연결된다. 단, 실제 렌더링 최적화 구현까지 가면 범위가 커지므로 MVP에서는 "초기 위험 신호 탐지"에 집중한다.

### 5. Source Control / 대형 바이너리 에셋 협업

#### 왜 병목인가

UE 프로젝트는 `.uasset`, `.umap`처럼 병합이 어려운 바이너리 파일이 많다. Epic의 Virtual Assets 문서는 대형 프로젝트에서 source control sync 시간이 점점 길어진다고 설명하고, Virtual Assets와 Shared DDC를 활용해 sync performance를 개선할 수 있다고 말한다.

#### 미니 프로젝트로 케어 가능한 부분

- Git 사용 시 대형 바이너리 파일과 LFS 누락 후보 검사
- Perforce/Virtual Assets 관련 설정 유무 검사
- 대형 `.uasset`, `.umap` Top N 리포트
- 같은 폴더에 대형 binary asset이 몰려 있는지 분석

#### 포트폴리오 가치

대형 팀 개발의 현실적인 병목이다. 다만 Perforce 서버까지 직접 구축하지 않아도, 프로젝트 상태 점검 리포트만으로 충분히 의미가 있다.

### 6. World Partition / HLOD / Open World 빌드 복잡도

#### 왜 병목인가

Chrono Odyssey처럼 오픈월드 게임이라면 World Partition, HLOD, streaming source, minimap builder 등은 매우 중요하다. Epic 문서도 World Partition builder commandlet과 HLOD commandlet을 제공한다. 커뮤니티에서는 HLOD build가 오래 걸리거나, 완료되지 않거나, packaged build에서 다르게 동작하는 사례가 자주 보인다.

#### 미니 프로젝트로 케어 가능한 부분

- 로그에서 `WorldPartition`, `HLOD`, `Outdated HLOD`, `Streaming` 관련 경고 추출
- World Partition map 후보 파일 식별
- HLOD builder commandlet 실행 가이드 생성
- open-world project health checklist 생성

#### 포트폴리오 가치

크로노스튜디오의 대표작 맥락과 잘 맞는다. 다만 직접 완전 해결하기 어렵기 때문에 "진단과 리포트"로 범위를 제한하는 것이 좋다.

## 미니 프로젝트 추천 방향

### 프로젝트명

UE5 Pipeline Health Agent

### 목표

UE5 프로젝트 폴더를 입력하면 다음을 자동 분석한다.

1. 프로젝트 구조
2. UE 버전과 플러그인
3. Config 설정
4. DDC / Shared DDC 설정
5. 에셋 네이밍과 대형 파일
6. Saved/Logs의 error/warning
7. shader/cook/package/world partition/HLOD 관련 위험 신호
8. AI 요약 리포트

### MVP 기능

- Python CLI
  - `python ue5_health.py scan --project "Sample.uproject"`
- JSON summary 출력
- Markdown report 출력
- rule-based severity 분류
- LLM API 또는 local summarizer는 optional

### 포트폴리오에 보여줄 화면/산출물

- 샘플 UE5 프로젝트 스캔 결과
- `reports/sample_health_report.md`
- 위험도별 summary
- "Action Items for TA / Programmer / Artist / QA" 섹션
- before/after 또는 manual checklist 대비 자동화 효과

## Agent 설계 아이디어

### Tools

- `ProjectScanner`
- `ConfigParser`
- `LogParser`
- `AssetRuleChecker`
- `BuildIssueClassifier`
- `ReportWriter`
- `DocsRetriever`

### Agent Flow

1. Scan project
2. Parse configs
3. Parse logs
4. Check assets
5. Classify findings
6. Retrieve relevant guidance
7. Generate report

### AI 사용 방식

AI가 직접 프로젝트를 고치게 하지 않고, 우선은 다음 역할을 맡긴다.

- 긴 로그 요약
- 발견된 문제의 우선순위 정리
- 직군별 action item 작성
- 관련 UE 문서 링크 추천
- Claude Code/Cursor에 넘길 follow-up prompt 생성

이 방식은 hallucination 리스크를 줄이고, "AI가 판단하되 자동 수정은 하지 않는다"는 안전한 내부 도구 관점에 맞다.

## 참고 자료

- Epic Data Validation: https://dev.epicgames.com/documentation/unreal-engine/data-validation-in-unreal-engine
- Epic Derived Data Cache: https://dev.epicgames.com/documentation/en-us/unreal-engine/derived-data-cache
- Epic Build Operations / BuildCookRun: https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine
- Epic Shader Stuttering / PSO Precaching: https://www.unrealengine.com/tech-blog/game-engines-and-shader-stuttering-unreal-engines-solution-to-the-problem
- Epic Virtual Assets: https://dev.epicgames.com/documentation/unreal-engine/overview-of-virtual-assets-in-unreal-engine
- Epic Performance Profiling: https://dev.epicgames.com/documentation/en-us/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine
- Epic Unreal Insights: https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-in-unreal-engine
- Epic Gauntlet: https://dev.epicgames.com/documentation/unreal-engine/gauntlet-automation-framework-overview-in-unreal-engine
- Epic World Partition: https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine
- Unity 2026 Game Development Report: https://unity.com/resources/gaming-report

