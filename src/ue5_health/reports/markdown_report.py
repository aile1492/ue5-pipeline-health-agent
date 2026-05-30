from __future__ import annotations

from pathlib import Path
from typing import Any

from ue5_health.models import Finding, HealthSummary


def write_markdown_report(
    out_dir: Path,
    findings: list[Finding],
    summary: HealthSummary,
    ai_summary: dict[str, Any] | None = None,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    report_path = out_dir / "health_report.md"
    report_path.write_text(
        build_markdown_report(findings, summary, ai_summary),
        encoding="utf-8",
    )


def build_markdown_report(
    findings: list[Finding],
    summary: HealthSummary,
    ai_summary: dict[str, Any] | None = None,
) -> str:
    lines: list[str] = []
    lines.append("# UE5 Pipeline Health Report")
    lines.append("")
    lines.append("## Executive Summary")
    lines.append("")
    lines.append(f"- Project: `{summary.project_path}`")
    lines.append(f"- Health score: `{summary.health_score}`")
    lines.append(f"- Total findings: `{summary.total_findings}`")
    lines.append(
        "- Severity: "
        + ", ".join(f"{severity}={count}" for severity, count in summary.counts_by_severity.items())
    )
    lines.append("")

    lines.extend(_category_section(summary))
    lines.extend(_findings_section(findings))
    lines.extend(_role_action_section(ai_summary))
    lines.extend(_evidence_section(findings))
    lines.extend(_follow_up_prompt_section(ai_summary))
    lines.extend(_reference_section(findings))
    return "\n".join(lines).rstrip() + "\n"


def _category_section(summary: HealthSummary) -> list[str]:
    lines = ["## Findings by Category", ""]
    if not summary.counts_by_category:
        lines.append("- No categories.")
        lines.append("")
        return lines

    for category, count in sorted(summary.counts_by_category.items()):
        lines.append(f"- `{category}`: {count}")
    lines.append("")
    return lines


def _findings_section(findings: list[Finding]) -> list[str]:
    lines = ["## Findings by Severity", ""]
    if not findings:
        lines.append("No findings.")
        lines.append("")
        return lines

    severity_order = {"critical": 0, "warning": 1, "info": 2}
    sorted_findings = sorted(findings, key=lambda item: (severity_order[item.severity], item.category, item.id))
    lines.append("| ID | Severity | Category | Title | Action |")
    lines.append("| --- | --- | --- | --- | --- |")
    for finding in sorted_findings:
        lines.append(
            "| "
            + " | ".join(
                [
                    _cell(finding.id),
                    _cell(finding.severity),
                    _cell(finding.category),
                    _cell(finding.title),
                    _cell(finding.recommended_action),
                ]
            )
            + " |"
        )
    lines.append("")
    return lines


def _role_action_section(ai_summary: dict[str, Any] | None) -> list[str]:
    lines = ["## Role-based Action Items", ""]
    if not ai_summary:
        lines.append("AI summary was not requested. Run with `--ai mock` to generate role-based action items.")
        lines.append("")
        return lines

    for role_group in ai_summary.get("role_actions", []):
        role = role_group.get("role", "Unknown")
        actions = role_group.get("actions", [])
        lines.append(f"### {role}")
        lines.append("")
        if not actions:
            lines.append("- No action items from current findings.")
            lines.append("")
            continue
        for action in actions:
            finding_ids = ", ".join(f"`{finding_id}`" for finding_id in action.get("finding_ids", []))
            lines.append(f"- {action.get('action', '')} ({finding_ids})")
        lines.append("")

    return lines


def _evidence_section(findings: list[Finding]) -> list[str]:
    lines = ["## Evidence Table", ""]
    if not findings:
        lines.append("No evidence.")
        lines.append("")
        return lines

    lines.append("| ID | Source | Evidence |")
    lines.append("| --- | --- | --- |")
    for finding in findings:
        evidence = finding.evidence.to_dict()
        evidence_bits = []
        for key in ("path", "line", "snippet", "value"):
            if key in evidence:
                evidence_bits.append(f"{key}={evidence[key]}")
        lines.append(f"| {_cell(finding.id)} | {_cell(finding.source)} | {_cell('; '.join(evidence_bits))} |")
    lines.append("")
    return lines


def _follow_up_prompt_section(ai_summary: dict[str, Any] | None) -> list[str]:
    lines = ["## Suggested Follow-up Prompts", ""]
    if not ai_summary:
        lines.append("- Generate role-based cleanup tasks from `findings.json`.")
        lines.append("- Ask for additional evidence needed before changing UE project settings.")
        lines.append("")
        return lines

    for prompt in ai_summary.get("follow_up_prompts", []):
        lines.append(f"- {prompt}")
    lines.append("")
    return lines


def _reference_section(findings: list[Finding]) -> list[str]:
    references = sorted({reference for finding in findings for reference in finding.references})
    lines = ["## References", ""]
    if not references:
        lines.append("- No references.")
        return lines

    for reference in references:
        lines.append(f"- {reference}")
    return lines


def _cell(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ").strip()

