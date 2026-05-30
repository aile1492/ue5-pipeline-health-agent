from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ue5_health.models import Finding, HealthSummary, findings_to_dicts


def write_json_outputs(
    out_dir: Path,
    findings: list[Finding],
    summary: HealthSummary,
    ai_summary: dict[str, Any] | None = None,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    _write_json(out_dir / "findings.json", findings_to_dicts(findings))
    _write_json(out_dir / "health_summary.json", summary.to_dict())
    if ai_summary is not None:
        _write_json(out_dir / "ai_summary.json", ai_summary)


def _write_json(path: Path, data: Any) -> None:
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
