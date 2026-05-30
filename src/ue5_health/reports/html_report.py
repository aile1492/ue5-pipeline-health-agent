from __future__ import annotations

from html import escape
from pathlib import Path
from typing import Any

from ue5_health.models import Finding, HealthSummary


SEVERITY_ORDER = {"critical": 0, "warning": 1, "info": 2}


def write_html_report(
    out_dir: Path,
    findings: list[Finding],
    summary: HealthSummary,
    ai_summary: dict[str, Any] | None = None,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "health_report.html").write_text(
        build_html_report(findings, summary, ai_summary),
        encoding="utf-8",
    )


def build_html_report(
    findings: list[Finding],
    summary: HealthSummary,
    ai_summary: dict[str, Any] | None = None,
) -> str:
    sorted_findings = sorted(findings, key=lambda item: (SEVERITY_ORDER[item.severity], item.category, item.id))
    top_risks = sorted_findings[:5]
    project_name = Path(summary.project_path).stem
    assessment = _assessment(summary)

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>UE5 Pipeline Health Report</title>
  <style>
    :root {{
      --bg: #f6f7f4;
      --panel: #ffffff;
      --panel-soft: #eef3f1;
      --ink: #151716;
      --muted: #5c625f;
      --line: #d7dcd7;
      --critical: #b42318;
      --warning: #b54708;
      --info: #175cd3;
      --ok: #067647;
      --accent: #006d77;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: Arial, Helvetica, sans-serif;
      line-height: 1.5;
    }}
    main {{
      width: min(1220px, calc(100% - 32px));
      margin: 0 auto;
      padding: 30px 0 52px;
    }}
    header {{
      display: grid;
      grid-template-columns: minmax(0, 1.4fr) minmax(300px, 0.6fr);
      gap: 20px;
      align-items: stretch;
      padding-bottom: 24px;
      border-bottom: 1px solid var(--line);
    }}
    h1 {{
      margin: 0 0 10px;
      font-size: 36px;
      line-height: 1.12;
      letter-spacing: 0;
    }}
    h2 {{
      margin: 0 0 14px;
      font-size: 20px;
      letter-spacing: 0;
    }}
    h3 {{
      margin: 18px 0 8px;
      font-size: 16px;
      letter-spacing: 0;
    }}
    p, ul {{ margin-top: 0; }}
    a {{ color: var(--accent); }}
    code {{
      background: #edf0ec;
      border: 1px solid var(--line);
      border-radius: 4px;
      padding: 1px 5px;
    }}
    .eyebrow {{
      color: var(--accent);
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0;
      text-transform: uppercase;
    }}
    .hero-copy {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 22px;
    }}
    .assessment {{
      background: var(--panel-soft);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 18px;
    }}
    .summary {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
      margin: 22px 0 26px;
    }}
    .metric {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 14px;
      min-height: 96px;
    }}
    .metric span {{
      display: block;
      color: var(--muted);
      font-size: 12px;
      text-transform: uppercase;
    }}
    .metric strong {{
      display: block;
      margin-top: 8px;
      font-size: 28px;
    }}
    section {{
      margin-top: 26px;
      padding-top: 24px;
      border-top: 1px solid var(--line);
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      overflow: hidden;
      display: table;
    }}
    th, td {{
      border-bottom: 1px solid var(--line);
      padding: 10px 12px;
      text-align: left;
      vertical-align: top;
      font-size: 14px;
    }}
    th {{
      background: #edf0ec;
      font-size: 12px;
      text-transform: uppercase;
      color: var(--muted);
    }}
    tr:last-child td {{ border-bottom: none; }}
    .badge {{
      display: inline-block;
      border-radius: 999px;
      padding: 2px 8px;
      color: #fff;
      font-size: 12px;
      font-weight: 700;
      white-space: nowrap;
    }}
    .critical {{ background: var(--critical); }}
    .warning {{ background: var(--warning); }}
    .info {{ background: var(--info); }}
    .ok {{ background: var(--ok); }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 16px;
    }}
    .contract {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
    }}
    .contract-card, .role {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 14px 16px;
    }}
    .contract-card strong {{
      display: block;
      margin-bottom: 6px;
    }}
    .role ul {{ padding-left: 20px; }}
    .muted {{ color: var(--muted); }}
    .path {{
      overflow-wrap: anywhere;
      margin-bottom: 0;
    }}
    @media (max-width: 900px) {{
      main {{ width: min(100% - 20px, 1220px); padding-top: 20px; }}
      header, .summary, .grid, .contract {{ grid-template-columns: 1fr; }}
      h1 {{ font-size: 27px; }}
      table {{ display: block; overflow-x: auto; }}
    }}
  </style>
</head>
<body>
  <main>
    <header>
      <div class="hero-copy">
        <div class="eyebrow">UE5 Pipeline Health Agent</div>
        <h1>{escape(project_name)} Preflight Health Report</h1>
        <p class="muted">Evidence-backed scan result for Unreal Engine 5 development workflow review.</p>
        <p class="path"><code>{escape(summary.project_path)}</code></p>
      </div>
      <div class="assessment">
        <div class="eyebrow">Assessment</div>
        <h2>{escape(assessment["title"])}</h2>
        <p>{escape(assessment["body"])}</p>
        <p class="muted">Score is a preflight priority indicator, not an absolute quality grade.</p>
      </div>
    </header>

    <div class="summary">
      {_metric("Health Score", str(summary.health_score), _score_class(summary.health_score))}
      {_metric("Total Findings", str(summary.total_findings))}
      {_metric("Critical", str(summary.counts_by_severity.get("critical", 0)), "critical")}
      {_metric("Warnings", str(summary.counts_by_severity.get("warning", 0)), "warning")}
    </div>

    <section>
      <h2>Scan Contract</h2>
      <div class="contract">
        <div class="contract-card"><strong>Evidence first</strong><span class="muted">Rule-based scanners produce findings before AI summary.</span></div>
        <div class="contract-card"><strong>Read-only</strong><span class="muted">No asset rename, config rewrite, or RunUAT execution is performed.</span></div>
        <div class="contract-card"><strong>AI bounded</strong><span class="muted">AI action items are generated from findings and cite finding ids.</span></div>
      </div>
    </section>

    <section>
      <h2>Top Risks</h2>
      {_top_risks_table(top_risks)}
    </section>

    <section>
      <h2>Findings by Category</h2>
      {_category_table(summary)}
    </section>

    <section>
      <h2>Role-based Action Items</h2>
      {_role_actions(ai_summary)}
    </section>

    <section>
      <h2>All Findings</h2>
      {_findings_table(sorted_findings)}
    </section>

    <section>
      <h2>References</h2>
      {_references(findings)}
    </section>
  </main>
</body>
</html>
"""


def _assessment(summary: HealthSummary) -> dict[str, str]:
    critical = summary.counts_by_severity.get("critical", 0)
    warning = summary.counts_by_severity.get("warning", 0)
    if critical:
        return {
            "title": "Action Required",
            "body": "At least one critical pipeline signal was found. Review the top risks before packaging, QA handoff, or team-wide automation.",
        }
    if warning:
        return {
            "title": "Review Recommended",
            "body": "No critical issues were found, but warning signals indicate likely iteration or collaboration costs.",
        }
    return {
        "title": "Healthy Baseline",
        "body": "No critical or warning findings were detected. Remaining findings are informational review signals.",
    }


def _metric(label: str, value: str, badge_class: str | None = None) -> str:
    if badge_class:
        value_html = f'<strong><span class="badge {badge_class}">{escape(value)}</span></strong>'
    else:
        value_html = f"<strong>{escape(value)}</strong>"
    return f'<div class="metric"><span>{escape(label)}</span>{value_html}</div>'


def _score_class(score: int) -> str:
    if score >= 85:
        return "ok"
    if score >= 60:
        return "warning"
    return "critical"


def _top_risks_table(findings: list[Finding]) -> str:
    if not findings:
        return "<p>No findings.</p>"
    rows = []
    for finding in findings:
        rows.append(
            "<tr>"
            f"<td><code>{escape(finding.id)}</code></td>"
            f'<td><span class="badge {escape(finding.severity)}">{escape(finding.severity)}</span></td>'
            f"<td>{escape(finding.title)}</td>"
            f"<td>{escape(finding.recommended_action)}</td>"
            "</tr>"
        )
    return "<table><thead><tr><th>ID</th><th>Severity</th><th>Finding</th><th>Next Action</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table>"


def _category_table(summary: HealthSummary) -> str:
    if not summary.counts_by_category:
        return "<p>No categories.</p>"
    rows = []
    for category, count in sorted(summary.counts_by_category.items()):
        rows.append(f"<tr><td>{escape(category)}</td><td>{count}</td></tr>")
    return "<table><thead><tr><th>Category</th><th>Count</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table>"


def _role_actions(ai_summary: dict[str, Any] | None) -> str:
    if not ai_summary:
        return '<p class="muted">AI summary was not requested. Run with <code>--ai mock</code>.</p>'

    chunks = ['<div class="grid">']
    for role_group in ai_summary.get("role_actions", []):
        role = escape(str(role_group.get("role", "Unknown")))
        actions = role_group.get("actions", [])
        chunks.append(f'<div class="role"><h3>{role}</h3>')
        if not actions:
            chunks.append('<p class="muted">No action items from current findings.</p>')
        else:
            chunks.append("<ul>")
            for action in actions:
                ids = ", ".join(f"<code>{escape(str(finding_id))}</code>" for finding_id in action.get("finding_ids", []))
                chunks.append(f"<li>{escape(str(action.get('action', '')))} ({ids})</li>")
            chunks.append("</ul>")
        chunks.append("</div>")
    chunks.append("</div>")
    return "".join(chunks)


def _findings_table(findings: list[Finding]) -> str:
    if not findings:
        return "<p>No findings.</p>"
    rows = []
    for finding in findings:
        evidence = finding.evidence.to_dict()
        evidence_text = "; ".join(f"{key}={value}" for key, value in evidence.items())
        rows.append(
            "<tr>"
            f"<td><code>{escape(finding.id)}</code></td>"
            f'<td><span class="badge {escape(finding.severity)}">{escape(finding.severity)}</span></td>'
            f"<td>{escape(finding.category)}</td>"
            f"<td>{escape(finding.title)}</td>"
            f"<td>{escape(evidence_text)}</td>"
            "</tr>"
        )
    return "<table><thead><tr><th>ID</th><th>Severity</th><th>Category</th><th>Title</th><th>Evidence</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table>"


def _references(findings: list[Finding]) -> str:
    references = sorted({reference for finding in findings for reference in finding.references})
    if not references:
        return '<p class="muted">No references.</p>'
    items = "".join(f'<li><a href="{escape(reference)}">{escape(reference)}</a></li>' for reference in references)
    return f"<ul>{items}</ul>"

