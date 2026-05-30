# Harness Engineering Plan

작성일: 2026-05-31

참고 자료:

- OpenAI Harness Engineering: https://openai.com/ko-KR/index/harness-engineering/
- GPT-5-Codex Prompting Guide: https://cookbook.openai.com/examples/gpt-5-codex_prompting_guide
- AGENTS.md format: https://agents.md/

## 1. 하네스 엔지니어링이란 무엇인가

OpenAI의 "Harness Engineering" 글에서 핵심은 사람의 역할이 직접 코드 작성에서 환경 설계, 의도 명시, 피드백 루프 구축으로 이동한다는 점이다. 에이전트가 코드를 잘 쓰게 하려면 프롬프트만 좋아서는 부족하고, 에이전트가 읽고 실행하고 검증할 수 있는 리포지터리 구조가 필요하다.

이 프로젝트에서 하네스 엔지니어링은 다음을 뜻한다.

- 에이전트가 프로젝트 목적을 빠르게 이해할 수 있는 문서 맵
- 작은 단위의 실행 가능한 작업
- rule-based scanner와 테스트 fixture
- JSON 같은 기계 판독 가능한 중간 산출물
- Markdown report 같은 사람 판독 가능한 최종 산출물
- 자동 수정이 아닌 안전한 진단과 제안
- 품질 규칙, 검증 명령, 샘플 데이터가 리포지터리에 함께 있는 구조

## 2. OpenAI 글에서 가져올 핵심 교훈

### 2.1 사람은 코드보다 환경을 설계한다

OpenAI 글은 사람이 "환경을 설계하고, 의도를 명시하며, Codex 에이전트가 안정적인 작업을 수행할 수 있도록 피드백 루프를 구축"하는 역할로 이동한다고 설명한다.

적용:

- 이 프로젝트의 첫 산출물은 코드가 아니라 하네스다.
- `AGENTS.md`, `docs/`, `samples/`, `reports/`, scanner boundary를 먼저 만든다.
- 에이전트가 "무엇을 만들지"보다 "어떤 증거를 수집하고 어떻게 검증할지"를 먼저 알게 한다.

### 2.2 AGENTS.md는 백과사전이 아니라 목차다

OpenAI 글은 큰 `AGENTS.md`가 실패한다고 말한다. 대신 짧은 `AGENTS.md`는 맵이고, 깊은 지식은 구조화된 `docs/`에 둔다.

적용:

- 루트 `AGENTS.md`는 100줄 이내의 맵으로 유지한다.
- 상세 기획, 리서치, 설계 결정은 `docs/`에 둔다.
- 긴 규칙은 코드화하거나 샘플 fixture로 만든다.

### 2.3 에이전트 가독성이 목표다

에이전트가 볼 수 없는 지식은 존재하지 않는 것과 같다. 구두 설명, 임시 채팅, 사람 머릿속의 지식은 리포지터리 안으로 들어와야 한다.

적용:

- 크로노스튜디오 공고 대응 이유는 `docs/mini_portfolio_scope_report.md`에 기록한다.
- UE5 병목 조사 결과는 `docs/ue5_bottleneck_research.md`에 기록한다.
- 하네스 설계 이유는 이 문서에 기록한다.

### 2.4 규칙은 문서만이 아니라 코드로 강제한다

OpenAI 글은 아키텍처와 취향을 맞춤형 lint, 구조적 테스트, 불변 조건으로 강제했다고 설명한다.

적용:

- scanner 출력 schema를 고정한다.
- severity 규칙을 코드화한다.
- report finding은 evidence를 반드시 포함한다.
- AI summary는 `findings.json`에서만 생성되도록 제한한다.

### 2.5 애플리케이션을 에이전트가 읽을 수 있게 만든다

OpenAI 글은 UI, 로그, 메트릭, 추적을 에이전트가 읽고 검증할 수 있게 만든 사례를 설명한다.

적용:

- 이 도구의 핵심 출력은 `findings.json`, `health_summary.json`, `health_report.md`다.
- 각 scanner는 "무엇을 읽었고 무엇을 찾았는지"를 구조화해 남긴다.
- CLI는 사람이 읽는 텍스트보다 먼저 기계가 읽을 JSON을 만든다.

### 2.6 엔트로피를 정기적으로 청소한다

OpenAI 글은 에이전트가 기존 패턴을 복제하면서 드리프트가 생기므로, 정기적 정리와 품질 규칙이 필요하다고 말한다.

적용:

- `docs/`는 오래된 내용을 정리하는 "doc gardening" 대상으로 둔다.
- 구현 후 `reports/sample_health_report.md`는 최신 scanner 동작과 일치해야 한다.
- 샘플 fixture와 expected findings가 어긋나면 문서 또는 rule을 갱신한다.

## 3. 이 프로젝트의 하네스 구조

```text
ue5-pipeline-health-agent/
  AGENTS.md
  README.md
  docs/
    ue5_bottleneck_research.md
    mini_portfolio_scope_report.md
    harness_engineering_plan.md
    architecture.md
    decisions.md
    quality_rules.md
  src/
    ue5_health/
      cli.py
      scanners/
      rules/
      reports/
      ai/
  samples/
    healthy_project_snapshot/
    problem_project_snapshot/
    logs/
  reports/
    sample_health_report.md
    sample_health_summary.json
    findings.json
  tests/
    fixtures/
    test_project_scanner.py
    test_config_scanner.py
    test_log_scanner.py
    test_asset_scanner.py
```

## 4. 하네스 우선 구현 전략

### Phase 0: Project Harness

목표:

- 에이전트가 방향을 잃지 않는 리포지터리 구조를 만든다.

산출물:

- `AGENTS.md`
- `docs/harness_engineering_plan.md`
- `docs/architecture.md`
- `docs/quality_rules.md`
- `samples/` 구조

완료 기준:

- 새로운 에이전트가 `AGENTS.md`만 읽고 다음 문서로 이동할 수 있다.

### Phase 1: Deterministic Scanner Harness

목표:

- AI 없이도 가치 있는 findings를 만든다.

산출물:

- `.uproject` scanner
- config scanner
- log scanner
- asset naming scanner
- JSON schema

완료 기준:

- `samples/problem_project_snapshot`에서 고정된 findings가 나온다.

### Phase 2: Evaluation Harness

목표:

- scanner 품질을 사람이 매번 눈으로 보지 않아도 검증한다.

산출물:

- expected findings fixtures
- test command
- snapshot comparison
- sample report regeneration command

완료 기준:

- scanner를 고친 뒤 테스트로 report regression을 확인할 수 있다.

### Phase 3: AI Summary Harness

목표:

- AI가 rule-based evidence를 읽고 요약하게 한다.

산출물:

- prompt template
- mock summarizer
- optional provider summarizer
- hallucination guardrails

완료 기준:

- AI summary가 findings에 없는 문제를 만들지 않는다.

### Phase 4: Portfolio Harness

목표:

- 결과를 이직 자료로 바로 보여줄 수 있게 만든다.

산출물:

- README demo
- sample report
- screenshots
- case study text

완료 기준:

- "문제 -> 자동화 -> 결과 -> 안전장치 -> 확장"이 3분 안에 설명된다.

## 5. Finding Schema

모든 scanner는 다음 형태의 finding을 만든다.

```json
{
  "id": "LOG_SHADER_001",
  "title": "ShaderCompileWorker warning detected",
  "severity": "warning",
  "category": "shader",
  "source": "log_scanner",
  "evidence": {
    "path": "Saved/Logs/Sample.log",
    "line": 128,
    "snippet": "ShaderCompileWorker..."
  },
  "why_it_matters": "Repeated shader compilation can slow iteration and may indicate DDC issues.",
  "recommended_action": "Check Shared DDC settings and inspect shader compile logs.",
  "references": [
    "https://dev.epicgames.com/documentation/en-us/unreal-engine/derived-data-cache"
  ]
}
```

## 6. AI Guardrails

AI summary는 다음 규칙을 따른다.

- 입력은 `findings.json`과 `health_summary.json`만 사용한다.
- 증거가 없는 문제는 "가능성"으로도 쓰지 않는다.
- 파일 수정 명령을 제안하지 않는다.
- 위험한 command는 "manual review required"로 표시한다.
- UE 문서 링크는 finding category에 연결된 reference table에서만 가져온다.
- output에는 "confidence"보다 "evidence count"를 우선 표시한다.

## 7. Prompt Template 방향

```text
You are summarizing deterministic UE5 project health findings.
Use only the provided JSON.
Do not invent findings.
Group actions by role: Programmer, Technical Artist, Artist, QA, Build/DevOps.
For each action, cite finding ids.
If evidence is insufficient, say what extra data is needed.
```

## 8. Evaluation Ideas

### Golden Fixture Tests

- Sample log contains one shader warning.
- Expected finding id: `LOG_SHADER_001`.
- Test fails if no shader finding appears.

### Report Consistency Tests

- Every markdown finding must have a matching JSON finding id.
- Every AI action item must cite at least one finding id.
- No AI action item may cite an unknown finding id.

### Safety Tests

- Scanner must not write into the target UE project.
- Auto-fix commands are not generated in MVP.
- Dangerous commands are rendered as manual suggestions only.

## 9. Portfolio Messaging

면접 설명:

> 이 프로젝트는 단순히 AI로 코드를 생성한 것이 아니라, 에이전트가 안전하게 일할 수 있는 하네스를 먼저 설계한 사례입니다. UE5 프로젝트의 로그와 설정, 에셋 규칙을 rule-based scanner가 먼저 구조화하고, AI는 그 근거를 바탕으로 직군별 액션 아이템을 작성합니다. 자동 수정은 막고, evidence-first 리포트와 테스트 fixture를 통해 내부 개발 도구로 확장 가능한 형태를 목표로 했습니다.

## 10. 다음 작업

1. `docs/architecture.md` 작성
2. `docs/quality_rules.md` 작성
3. `samples/problem_project_snapshot` 구성
4. scanner JSON schema 구현
5. golden fixture tests 작성

