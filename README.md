# UE5 Pipeline Health Agent

AI-assisted preflight health check tool for Unreal Engine 5 development pipelines.

This project scans UE5 project metadata, config files, editor logs, packaging signals, and asset naming signals, then turns them into evidence-backed JSON, Markdown, and HTML reports. It is designed as a portfolio project for AI game development automation and internal developer productivity tooling.

## Why This Project Exists

UE5 teams often lose time before actual feature work starts:

- Checking shader/DDC warnings after opening a project
- Reading BuildCookRun or AutomationTool failures
- Finding missing references and asset hygiene issues
- Reviewing packaging, validation, plugin, and rendering settings
- Translating raw logs into tasks for programmers, TA, artists, QA, and build/devops

UE5 Pipeline Health Agent automates that first-pass review. It does not modify the project. It reads evidence, classifies findings, and produces action-oriented reports.

## Portfolio Highlights

| Area | Result |
| --- | --- |
| Official UE sample | Scanned Epic Stack O Bot sample generated with UE 5.7 |
| Real log signal | Detected local AutomationTool `ExitCode=1` / `BUILD FAILED` from Stack O Bot log |
| Evidence-first AI | AI summary is generated only from deterministic findings and cites finding ids |
| Reports | JSON, Markdown, and standalone HTML |
| CI-ready | `--fail-on critical/warning/info` exit policy and GitHub Actions example |
| Safety | Read-only scanner, no auto-fix, no automatic RunUAT execution |
| Tests | `11 passed` |

## Demo Results

| Target | Findings | Critical | Warning | Info | Health Score |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stack O Bot official sample | 20 | 1 | 0 | 19 | 51 |
| Synthetic problem snapshot | 24 | 1 | 12 | 11 | 5 |
| Healthy comparison snapshot | 1 | 0 | 0 | 1 | 99 |

Key official-sample finding:

```text
LOG_COOK_001
AutomationTool exiting with ExitCode=1 (Error_Unknown)
BUILD FAILED
```

Report outputs:

- `reports/stackobot/health_report.html`
- `reports/problem/health_report.html`
- `reports/healthy/health_report.html`

Preview:

![Stack O Bot report overview](docs/assets/stackobot_report_overview.png)

## How It Works

```text
UE5 project snapshot
  -> project scanner
  -> config scanner
  -> log scanner
  -> asset scanner
  -> findings.json
  -> health_summary.json
  -> ai_summary.json
  -> health_report.md / health_report.html
```

Core rule:

> Evidence first, AI second.

The scanner creates structured findings first. The AI layer, currently a mock provider for portfolio safety, can only summarize those findings and must cite known finding ids. A real OpenAI provider can be added later behind the same contract, but the portfolio does not require an API key to run.

## Scanners

| Scanner | Reads | Detects |
| --- | --- | --- |
| Project scanner | `.uproject` | engine association, plugins, folder structure |
| Config scanner | `Config/*.ini` | DDC, rendering, validation, packaging signals |
| Log scanner | `Saved/Logs/*.log` | BuildCookRun, AutomationTool, shader, DDC, missing reference, World Partition signals |
| Asset scanner | `Content/**/*.uasset`, `Content/**/*.umap` | naming convention signals, temporary names, path compatibility, largest assets |

## Quick Start

Install:

```powershell
python -m pip install -e .[dev]
```

Scan the official Stack O Bot project:

```powershell
ue5-health scan --project "<StackOBotProject>\StackOBot.uproject" --out reports/stackobot --ai mock
```

Scan the bundled comparison samples:

```powershell
ue5-health scan --project samples/problem_project_snapshot/DemoGame.uproject --out reports/problem --ai mock
ue5-health scan --project samples/healthy_project_snapshot/DemoHealthy.uproject --out reports/healthy --ai mock
```

Generated files:

```text
reports/<target>/
  findings.json
  health_summary.json
  ai_summary.json
  health_report.md
  health_report.html
```

## CI Usage

Fail only when critical findings exist:

```powershell
ue5-health scan --project samples/healthy_project_snapshot/DemoHealthy.uproject --out reports/ci --ai mock --fail-on critical
```

Fail policy:

- `--fail-on never`
- `--fail-on critical`
- `--fail-on warning`
- `--fail-on info`

GitHub Actions example:

```text
.github/workflows/ue5-health-check.yml
```

## Test

```powershell
$env:PYTHONPATH="src"
python -m pytest
```

Expected:

```text
11 passed
```

## What This Demonstrates

- Understanding of UE5 production bottlenecks: DDC, shader compilation, AutomationTool, packaging, asset conventions, validation readiness
- Python automation for game development workflows
- AI tooling design with guardrails instead of open-ended log summarization
- Agent-readable intermediate artifacts for future tool-use or MCP workflows
- Report generation for both engineers and non-engineering reviewers
- CI-oriented preflight checks for internal developer productivity

## Portfolio Documents

- `docs/portfolio_case_study.md`: complete case study
- `docs/stackobot_scan_report.md`: official Stack O Bot scan result
- `docs/architecture.md`: component architecture and data flow
- `docs/quality_rules.md`: scanner, report, AI, and test rules
- `docs/ci_usage.md`: CI usage and fail policy
- `docs/official_sample_log_strategy.md`: official Unreal sample log strategy
