from __future__ import annotations

import argparse
import json
from pathlib import Path

from ue5_health.ai.summarizer import build_mock_ai_summary
from ue5_health.models import Finding, HealthSummary, findings_to_dicts
from ue5_health.reports.html_report import write_html_report
from ue5_health.reports.json_report import write_json_outputs
from ue5_health.reports.markdown_report import write_markdown_report
from ue5_health.scanners.asset_scanner import scan_assets
from ue5_health.scanners.config_scanner import scan_config
from ue5_health.scanners.log_scanner import scan_logs
from ue5_health.scanners.project_scanner import scan_project


FAIL_ON_SEVERITIES = {
    "never": set(),
    "critical": {"critical"},
    "warning": {"critical", "warning"},
    "info": {"critical", "warning", "info"},
}


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "scan":
        return run_scan(args)

    parser.print_help()
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ue5-health",
        description="Read-only UE5 project health scanner.",
    )
    subparsers = parser.add_subparsers(dest="command")

    scan_parser = subparsers.add_parser("scan", help="Scan a UE5 project snapshot.")
    scan_parser.add_argument("--project", required=True, help="Path to a .uproject file.")
    scan_parser.add_argument("--out", default="reports/latest", help="Output directory for generated JSON reports.")
    scan_parser.add_argument("--log-dir", help="Optional extra log directory, such as AutomationTool logs.")
    scan_parser.add_argument("--asset-top-n", type=int, default=5, help="Number of largest assets to include in the size finding.")
    scan_parser.add_argument(
        "--ai",
        choices=["off", "mock"],
        default="off",
        help="Generate an AI-style summary from deterministic findings.",
    )
    scan_parser.add_argument(
        "--fail-on",
        choices=["never", "critical", "warning", "info"],
        default="never",
        help="Return exit code 2 when findings at or above this severity exist.",
    )
    scan_parser.add_argument(
        "--format",
        choices=["files", "json"],
        default="files",
        help="Write files or print the combined JSON result to stdout.",
    )

    return parser


def run_scan(args: argparse.Namespace) -> int:
    project_file = Path(args.project).resolve()
    out_dir = Path(args.out).resolve()

    findings = []
    findings.extend(scan_project(project_file))

    if project_file.exists() and project_file.suffix.lower() == ".uproject":
        findings.extend(scan_config(project_file))
        findings.extend(scan_logs(project_file, Path(args.log_dir) if args.log_dir else None))
        findings.extend(scan_assets(project_file, args.asset_top_n))

    summary = HealthSummary.from_findings(project_file, findings)
    ai_summary = build_mock_ai_summary(findings, summary) if args.ai == "mock" else None
    should_fail = _should_fail(findings, args.fail_on)

    if args.format == "json":
        print(
            json.dumps(
                {
                    "summary": summary.to_dict(),
                    "findings": findings_to_dicts(findings),
                    "ai_summary": ai_summary,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return 2 if should_fail else 0

    write_json_outputs(out_dir, findings, summary, ai_summary)
    write_markdown_report(out_dir, findings, summary, ai_summary)
    write_html_report(out_dir, findings, summary, ai_summary)
    print(f"Scanned: {project_file}")
    print(f"Findings: {len(findings)}")
    print(f"Health score: {summary.health_score}")
    print(f"Wrote: {out_dir / 'findings.json'}")
    print(f"Wrote: {out_dir / 'health_summary.json'}")
    if ai_summary is not None:
        print(f"Wrote: {out_dir / 'ai_summary.json'}")
    print(f"Wrote: {out_dir / 'health_report.md'}")
    print(f"Wrote: {out_dir / 'health_report.html'}")
    if should_fail:
        print(f"Fail-on policy triggered: {args.fail_on}")
        return 2
    return 0


def _should_fail(findings: list[Finding], fail_on: str) -> bool:
    severities = FAIL_ON_SEVERITIES[fail_on]
    return any(finding.severity in severities for finding in findings)
