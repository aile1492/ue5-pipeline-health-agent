from __future__ import annotations

from collections import defaultdict
from typing import Any

from ue5_health.ai.prompt_templates import MOCK_SUMMARY_PROMPT
from ue5_health.models import Finding, HealthSummary


ROLE_ORDER = ["Programmer", "Technical Artist", "Artist", "QA", "Build/DevOps"]
SEVERITY_RANK = {"critical": 0, "warning": 1, "info": 2}


def build_mock_ai_summary(findings: list[Finding], summary: HealthSummary) -> dict[str, Any]:
    sorted_findings = sorted(findings, key=lambda item: (SEVERITY_RANK[item.severity], item.id))
    role_actions: list[dict[str, Any]] = []

    findings_by_role: dict[str, list[Finding]] = defaultdict(list)
    for finding in sorted_findings:
        for role in finding.roles:
            findings_by_role[role].append(finding)

    for role in ROLE_ORDER:
        actions = []
        for finding in findings_by_role.get(role, [])[:5]:
            actions.append(
                {
                    "finding_ids": [finding.id],
                    "action": finding.recommended_action,
                    "reason": finding.why_it_matters,
                }
            )
        role_actions.append({"role": role, "actions": actions})

    top_risks = [
        {
            "finding_id": finding.id,
            "severity": finding.severity,
            "title": finding.title,
        }
        for finding in sorted_findings[:5]
    ]

    follow_up_prompts = [
        "Use the cited finding ids to create a prioritized UE5 pipeline cleanup checklist.",
        "Convert critical and warning findings into Jira-style tasks with owner roles.",
        "Explain which additional logs or config files would improve confidence for this scan.",
    ]

    return {
        "mode": "mock",
        "prompt_contract": MOCK_SUMMARY_PROMPT,
        "project_path": summary.project_path,
        "health_score": summary.health_score,
        "evidence_count": summary.total_findings,
        "top_risks": top_risks,
        "role_actions": role_actions,
        "follow_up_prompts": follow_up_prompts,
        "guardrails": [
            "Generated only from deterministic findings.",
            "Every action item cites finding ids.",
            "No project files are modified.",
        ],
    }

