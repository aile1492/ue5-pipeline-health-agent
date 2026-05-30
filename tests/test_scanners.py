from __future__ import annotations

from pathlib import Path

from ue5_health.scanners.asset_scanner import scan_assets
from ue5_health.scanners.config_scanner import scan_config
from ue5_health.scanners.log_scanner import scan_logs
from ue5_health.scanners.project_scanner import scan_project


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "samples" / "problem_project_snapshot" / "DemoGame.uproject"


def test_project_and_config_scanners_find_expected_pipeline_signals() -> None:
    findings = scan_project(PROJECT) + scan_config(PROJECT)
    finding_ids = {finding.id for finding in findings}

    assert "PROJECT_PLUGIN_001" in finding_ids
    assert "CONFIG_DDC_001" in finding_ids
    assert "CONFIG_VALIDATION_001" in finding_ids
    assert "CONFIG_PACKAGING_001" in finding_ids
    assert {"CONFIG_RENDER_001", "CONFIG_RENDER_002", "CONFIG_RENDER_003", "CONFIG_RENDER_004"}.issubset(
        finding_ids
    )


def test_log_scanner_finds_shader_ddc_cook_asset_and_world_partition_signals() -> None:
    findings = scan_logs(PROJECT)
    finding_ids = {finding.id for finding in findings}

    assert "LOG_DDC_001" in finding_ids
    assert "LOG_SHADER_001" in finding_ids
    assert "LOG_COOK_001" in finding_ids
    assert "LOG_ASSET_REF_001" in finding_ids
    assert "LOG_WORLD_PARTITION_001" in finding_ids


def test_asset_scanner_finds_naming_temp_path_and_size_signals() -> None:
    findings = scan_assets(PROJECT)
    finding_ids = {finding.id for finding in findings}

    assert "ASSET_NAMING_001" in finding_ids
    assert "ASSET_TEMP_001" in finding_ids
    assert "ASSET_PATH_001" in finding_ids
    assert "ASSET_SIZE_001" in finding_ids

