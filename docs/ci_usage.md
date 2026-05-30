# CI Usage

작성일: 2026-05-31

## 목적

UE5 Pipeline Health Agent는 로컬 CLI뿐 아니라 CI preflight check로 사용할 수 있어야 한다.

## 기본 명령

```powershell
ue5-health scan --project samples/healthy_project_snapshot/DemoHealthy.uproject --out reports/ci-healthy --ai mock --fail-on critical
```

## Exit Code

- `0`: scan completed and fail policy was not triggered.
- `2`: scan completed but fail policy was triggered.

## Fail Policy

```powershell
--fail-on never
--fail-on critical
--fail-on warning
--fail-on info
```

추천:

- local exploration: `--fail-on never`
- pull request preflight: `--fail-on critical`
- nightly stricter check: `--fail-on warning`

## GitHub Actions

예시 workflow:

```text
.github/workflows/ue5-health-check.yml
```

이 workflow는 다음을 수행한다.

- Python 설치
- 패키지 설치
- pytest 실행
- healthy sample scan
- problem sample report artifact 생성

실제 UE5 프로젝트에 붙일 때는 `--project` 경로를 실제 `.uproject`로 바꾸고, 필요한 경우 `--log-dir`에 AutomationTool log 경로를 넘긴다.

