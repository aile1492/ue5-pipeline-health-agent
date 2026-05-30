from __future__ import annotations

import json
from pathlib import Path

from ue5_health.cli import main


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "samples" / "problem_project_snapshot" / "DemoGame.uproject"


def test_markdown_report_contains_every_finding_id(tmp_path: Path) -> None:
    main(["scan", "--project", str(PROJECT), "--out", str(tmp_path), "--ai", "mock"])

    findings = json.loads((tmp_path / "findings.json").read_text(encoding="utf-8"))
    markdown = (tmp_path / "health_report.md").read_text(encoding="utf-8")
    html = (tmp_path / "health_report.html").read_text(encoding="utf-8")

    for finding in findings:
        assert finding["id"] in markdown
        assert finding["id"] in html


def test_all_warning_and_critical_findings_have_evidence_and_actions(tmp_path: Path) -> None:
    main(["scan", "--project", str(PROJECT), "--out", str(tmp_path), "--ai", "mock"])

    findings = json.loads((tmp_path / "findings.json").read_text(encoding="utf-8"))

    for finding in findings:
        if finding["severity"] not in {"critical", "warning"}:
            continue
        assert finding["evidence"].get("path")
        assert finding["why_it_matters"]
        assert finding["recommended_action"]
