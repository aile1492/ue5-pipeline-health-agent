from __future__ import annotations

import hashlib
import json
from pathlib import Path

from ue5_health.cli import main


ROOT = Path(__file__).resolve().parents[1]
SAMPLE_ROOT = ROOT / "samples" / "problem_project_snapshot"
PROJECT = SAMPLE_ROOT / "DemoGame.uproject"
HEALTHY_PROJECT = ROOT / "samples" / "healthy_project_snapshot" / "DemoHealthy.uproject"


def test_cli_writes_json_markdown_and_ai_summary(tmp_path: Path) -> None:
    exit_code = main(
        [
            "scan",
            "--project",
            str(PROJECT),
            "--out",
            str(tmp_path),
            "--ai",
            "mock",
        ]
    )

    assert exit_code == 0
    assert (tmp_path / "findings.json").exists()
    assert (tmp_path / "health_summary.json").exists()
    assert (tmp_path / "ai_summary.json").exists()
    assert (tmp_path / "health_report.md").exists()
    assert (tmp_path / "health_report.html").exists()

    findings = json.loads((tmp_path / "findings.json").read_text(encoding="utf-8"))
    summary = json.loads((tmp_path / "health_summary.json").read_text(encoding="utf-8"))

    assert summary["total_findings"] == len(findings)
    assert summary["health_score"] < 100
    assert "LOG_COOK_001" in {finding["id"] for finding in findings}


def test_healthy_sample_has_high_score(tmp_path: Path) -> None:
    exit_code = main(["scan", "--project", str(HEALTHY_PROJECT), "--out", str(tmp_path), "--ai", "mock"])

    summary = json.loads((tmp_path / "health_summary.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert summary["health_score"] >= 90
    assert summary["counts_by_severity"]["critical"] == 0
    assert summary["counts_by_severity"]["warning"] == 0


def test_fail_on_critical_returns_non_zero_for_problem_sample(tmp_path: Path) -> None:
    exit_code = main(
        [
            "scan",
            "--project",
            str(PROJECT),
            "--out",
            str(tmp_path),
            "--ai",
            "mock",
            "--fail-on",
            "critical",
        ]
    )

    assert exit_code == 2


def test_fail_on_critical_passes_for_healthy_sample(tmp_path: Path) -> None:
    exit_code = main(
        [
            "scan",
            "--project",
            str(HEALTHY_PROJECT),
            "--out",
            str(tmp_path),
            "--ai",
            "mock",
            "--fail-on",
            "critical",
        ]
    )

    assert exit_code == 0


def test_ai_summary_only_cites_known_finding_ids(tmp_path: Path) -> None:
    main(["scan", "--project", str(PROJECT), "--out", str(tmp_path), "--ai", "mock"])

    findings = json.loads((tmp_path / "findings.json").read_text(encoding="utf-8"))
    ai_summary = json.loads((tmp_path / "ai_summary.json").read_text(encoding="utf-8"))
    known_ids = {finding["id"] for finding in findings}

    for role_group in ai_summary["role_actions"]:
        for action in role_group["actions"]:
            assert set(action["finding_ids"]).issubset(known_ids)


def test_scan_does_not_modify_sample_project_files(tmp_path: Path) -> None:
    before = _hash_tree(SAMPLE_ROOT)
    main(["scan", "--project", str(PROJECT), "--out", str(tmp_path), "--ai", "mock"])
    after = _hash_tree(SAMPLE_ROOT)

    assert before == after


def _hash_tree(root: Path) -> dict[str, str]:
    hashes: dict[str, str] = {}
    for path in sorted(item for item in root.rglob("*") if item.is_file()):
        relative = str(path.relative_to(root)).replace("\\", "/")
        hashes[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashes
