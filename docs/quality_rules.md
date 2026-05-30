# Quality Rules

작성일: 2026-05-31

## Scanner Rules

- Scanner는 target UE 프로젝트를 수정하지 않는다.
- Scanner는 output directory 외부에 파일을 쓰지 않는다.
- 모든 warning/critical finding은 evidence와 recommended action을 가진다.
- Finding id는 report, AI summary, tests에서 추적 가능해야 한다.
- 새 scanner를 추가하면 최소 1개 이상의 regression test를 추가한다.

## Severity Rules

### critical

빌드, cook, package, scanner 실행 자체를 막을 가능성이 큰 문제다.

예:

- `.uproject` parse failure
- missing required project folder
- BuildCookRun failure
- Cook/package failure

### warning

반복 작업 시간 증가, 협업 비용 증가, QA/빌드 실패 가능성 증가와 연결되는 문제다.

예:

- Shared DDC signal 없음
- ShaderCompileWorker warning
- missing reference
- asset naming rule 위반
- temporary asset name

### info

그 자체로 문제라고 단정할 수 없지만 확인 가치가 있는 신호다.

예:

- high-cost render feature enabled
- largest assets list
- Source folder 없음
- explicit packaging settings 없음

## Health Score Rules

- 시작 점수: 100
- critical: -30
- warning: -8
- info: -1

점수는 절대적인 프로젝트 품질 점수가 아니라 preflight review 우선순위 지표다.

## AI Guardrails

- AI는 `findings.json`과 `health_summary.json`만 입력으로 사용한다.
- AI action item은 known finding id를 반드시 인용한다.
- finding id 없는 action item은 실패로 처리한다.
- AI는 프로젝트 파일 수정 명령을 직접 생성하지 않는다.
- 위험한 명령은 manual review required로 표현한다.

## Report Rules

- Markdown report와 HTML report는 같은 finding id를 포함해야 한다.
- HTML report는 외부 CDN 없이 단일 파일로 생성한다.
- 모든 reference link는 finding category와 연결된 공식 문서 또는 명확한 근거 문서여야 한다.

## Test Rules

테스트는 다음을 보장한다.

- problem snapshot에서 의도한 finding이 나온다.
- healthy snapshot은 high score를 유지한다.
- CLI가 JSON, Markdown, HTML, AI summary를 생성한다.
- AI summary가 unknown finding id를 인용하지 않는다.
- scanner가 sample project files를 수정하지 않는다.
- `--fail-on critical` 정책이 동작한다.
