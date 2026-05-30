from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Literal


Severity = Literal["critical", "warning", "info"]


@dataclass(frozen=True)
class Evidence:
    path: str
    line: int | None = None
    snippet: str | None = None
    value: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {key: value for key, value in asdict(self).items() if value is not None}


@dataclass(frozen=True)
class Finding:
    id: str
    title: str
    severity: Severity
    category: str
    source: str
    evidence: Evidence
    why_it_matters: str
    recommended_action: str
    roles: list[str] = field(default_factory=list)
    references: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["evidence"] = self.evidence.to_dict()
        return data


@dataclass(frozen=True)
class HealthSummary:
    project_path: str
    scanned_at: str
    total_findings: int
    counts_by_severity: dict[str, int]
    counts_by_category: dict[str, int]
    health_score: int
    scanner_versions: dict[str, str]

    @classmethod
    def from_findings(cls, project_path: Path, findings: list[Finding]) -> "HealthSummary":
        severity_counts = {"critical": 0, "warning": 0, "info": 0}
        category_counts: dict[str, int] = {}

        for finding in findings:
            severity_counts[finding.severity] = severity_counts.get(finding.severity, 0) + 1
            category_counts[finding.category] = category_counts.get(finding.category, 0) + 1

        score = 100
        score -= severity_counts.get("critical", 0) * 30
        score -= severity_counts.get("warning", 0) * 8
        score -= severity_counts.get("info", 0) * 1

        return cls(
            project_path=str(project_path),
            scanned_at=datetime.now(timezone.utc).isoformat(),
            total_findings=len(findings),
            counts_by_severity=severity_counts,
            counts_by_category=category_counts,
            health_score=max(score, 0),
            scanner_versions={
                "project_scanner": "0.1.0",
                "config_scanner": "0.1.0",
                "log_scanner": "0.1.0",
                "asset_scanner": "0.1.0",
            },
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def findings_to_dicts(findings: list[Finding]) -> list[dict[str, Any]]:
    return [finding.to_dict() for finding in findings]
