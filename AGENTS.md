# AGENTS.md

This file is the agent-facing map for the UE5 Pipeline Health Agent project.
Keep it short. Detailed knowledge belongs in `docs/`.

## Project Goal

Build a small portfolio-grade AI tooling project for UE5 development automation.

The tool scans a UE5 project snapshot and reports project health findings around:

- UE project structure
- Config and plugin settings
- DDC / shader / cook / package log signals
- Asset naming and large file risks
- Role-based action items for programmers, technical artists, artists, QA, and build/devops

## Core Principle

Evidence first, AI second.

Rule-based scanners produce structured findings. AI may summarize those findings, but AI must not invent evidence or modify project files.

## Repository Map

- `docs/ue5_bottleneck_research.md`: UE5 bottleneck research and project rationale.
- `docs/mini_portfolio_scope_report.md`: MVP scope and implementation plan.
- `docs/harness_engineering_plan.md`: Harness engineering interpretation and project application.
- `docs/implementation_plan.md`: Detailed build plan, phases, schema, CLI, tests, and acceptance criteria.
- `docs/day1_progress_report.md`: Day 1 implementation results and verification output.
- `docs/mvp_completion_report.md`: MVP implementation summary, commands, outputs, and test result.
- `docs/portfolio_submission_plan.md`: Portfolio-grade production plan and submission quality bar.
- `docs/official_sample_log_strategy.md`: Strategy for generating portfolio logs from official Unreal sample projects.
- `docs/architecture.md`: Component map, data flow, and exit code policy.
- `docs/quality_rules.md`: Scanner, severity, AI, report, and test rules.
- `docs/ci_usage.md`: CI usage and fail-on policy guide.
- `docs/portfolio_case_study.md`: Portfolio case study draft.
- `docs/portfolio_upgrade_progress_report.md`: Progress report for portfolio-grade upgrades done before UE sample logs are available.
- `docs/stackobot_scan_report.md`: Local official Stack O Bot scan results and scanner rule calibration notes.
- `docs/portfolio_phase_1_3_completion_report.md`: Completion report for README, report visualization, and Stack O Bot case study work.
- `samples/`: Sample UE project snapshots and logs.
- `reports/`: Generated sample reports.
- `src/`: Python implementation.
- `tests/`: Regression tests for scanner and report behavior.

## Editing Rules

- Prefer small, deterministic Python modules.
- Keep scanners read-only by default.
- Do not mutate UE project files in MVP.
- Emit machine-readable JSON before natural-language reports.
- Every report finding should include evidence: file path, matched pattern, source scanner, and severity.
- AI summaries must be derived from `findings.json` or `health_summary.json`.

## Validation Expectations

When implementation starts, every scanner should have:

- A small fixture under `samples/`.
- A deterministic expected finding.
- A command or test that can be run locally without Unreal installed.

## Non-Goals

- Do not build a UE5 game.
- Do not write a UE C++ plugin for the MVP.
- Do not build editor UI until the CLI and reports are useful.
- Do not execute `RunUAT`, `UnrealEditor-Cmd`, or destructive commands automatically.
- Do not claim to fix performance; report risks and next actions.
