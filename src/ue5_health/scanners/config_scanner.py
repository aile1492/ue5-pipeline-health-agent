from __future__ import annotations

from pathlib import Path

from ue5_health.models import Evidence, Finding
from ue5_health.path_utils import display_path


SOURCE = "config_scanner"
CONFIG_FILES = [
    "DefaultEngine.ini",
    "DefaultGame.ini",
    "DefaultEditor.ini",
]

HIGH_COST_RENDER_PATTERNS = {
    "r.DynamicGlobalIlluminationMethod=1": "Lumen global illumination is enabled.",
    "r.ReflectionMethod=1": "Lumen reflections are enabled.",
    "r.Shadow.Virtual.Enable=1": "Virtual Shadow Maps are enabled.",
    "r.Nanite.ProjectEnabled=1": "Nanite is enabled for the project.",
}


def scan_config(project_file: Path) -> list[Finding]:
    project_root = project_file.resolve().parent
    config_root = project_root / "Config"
    findings: list[Finding] = []

    if not config_root.exists():
        return [
            Finding(
                id="CONFIG_FOLDER_001",
                title="Config folder was not found",
                severity="critical",
                category="config",
                source=SOURCE,
                evidence=Evidence(path=display_path(config_root, project_root)),
                why_it_matters="Config files contain render, packaging, validation, and pipeline-related settings.",
                recommended_action="Provide a complete UE project snapshot with the Config folder.",
                roles=["Programmer", "Build/DevOps"],
            )
        ]

    config_texts = _read_config_files(config_root, project_root, findings)
    combined_text = "\n".join(text for _, text in config_texts)

    findings.extend(_scan_ddc(project_root, config_texts, combined_text))
    findings.extend(_scan_render_settings(project_root, config_texts))
    findings.extend(_scan_validation_settings(project_root, combined_text))
    findings.extend(_scan_packaging_settings(project_root, combined_text))
    return findings


def _read_config_files(
    config_root: Path,
    project_root: Path,
    findings: list[Finding],
) -> list[tuple[Path, str]]:
    config_texts: list[tuple[Path, str]] = []

    for file_name in CONFIG_FILES:
        config_path = config_root / file_name
        if not config_path.exists():
            findings.append(
                Finding(
                    id=f"CONFIG_FILE_{file_name.replace('.', '_').upper()}_MISSING",
                    title=f"Expected config file missing: {file_name}",
                    severity="info",
                    category="config",
                    source=SOURCE,
                    evidence=Evidence(path=display_path(config_path, project_root)),
                    why_it_matters="Missing config files reduce the scanner evidence available for pipeline checks.",
                    recommended_action=f"Include {file_name} in the snapshot if the project uses it.",
                    roles=["Programmer", "Build/DevOps"],
                )
            )
            continue

        config_texts.append((config_path, config_path.read_text(encoding="utf-8-sig", errors="replace")))

    return config_texts


def _scan_ddc(
    project_root: Path,
    config_texts: list[tuple[Path, str]],
    combined_text: str,
) -> list[Finding]:
    ddc_markers = [
        "DerivedDataBackendGraph",
        "InstalledDerivedDataBackendGraph",
        "Shared",
        "SharedDerivedDataCache",
        "UE-SharedDataCachePath",
    ]

    if any(marker in combined_text for marker in ddc_markers):
        return []

    evidence_path = config_texts[0][0] if config_texts else project_root / "Config"
    return [
        Finding(
            id="CONFIG_DDC_001",
            title="No Shared DDC configuration signal found",
            severity="info",
            category="ddc",
            source=SOURCE,
            evidence=Evidence(
                path=display_path(evidence_path, project_root),
                snippet="No DerivedDataCache/Shared DDC markers found in scanned config files.",
            ),
            why_it_matters="A shared Derived Data Cache can reduce repeated shader and asset processing time for teams. For a local sample project, this is informational.",
            recommended_action="Review whether this project should document or configure a shared DDC for team iteration speed.",
            roles=["Programmer", "Technical Artist", "Build/DevOps"],
            references=[
                "https://dev.epicgames.com/documentation/en-us/unreal-engine/derived-data-cache"
            ],
        )
    ]


def _scan_render_settings(project_root: Path, config_texts: list[tuple[Path, str]]) -> list[Finding]:
    findings: list[Finding] = []

    for config_path, text in config_texts:
        for line_number, line in enumerate(text.splitlines(), start=1):
            normalized = line.strip()
            if normalized in HIGH_COST_RENDER_PATTERNS:
                findings.append(
                    Finding(
                        id=f"CONFIG_RENDER_{len(findings) + 1:03d}",
                        title="High-cost UE5 rendering feature enabled",
                        severity="info",
                        category="rendering",
                        source=SOURCE,
                        evidence=Evidence(
                            path=display_path(config_path, project_root),
                            line=line_number,
                            snippet=normalized,
                        ),
                        why_it_matters=HIGH_COST_RENDER_PATTERNS[normalized]
                        + " This can be valid, but teams often need profiling and platform budgets around it.",
                        recommended_action="Confirm the intended target platforms and capture performance evidence before production milestones.",
                        roles=["Programmer", "Technical Artist", "QA"],
                        references=[
                            "https://dev.epicgames.com/documentation/en-us/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine"
                        ],
                    )
                )

    return findings


def _scan_validation_settings(project_root: Path, combined_text: str) -> list[Finding]:
    validation_markers = [
        "DataValidation",
        "AssetValidation",
        "EditorValidator",
    ]
    if any(marker in combined_text for marker in validation_markers):
        return []

    return [
        Finding(
            id="CONFIG_VALIDATION_001",
            title="No data validation configuration signal found",
            severity="info",
            category="validation",
            source=SOURCE,
            evidence=Evidence(
                path=display_path(project_root / "Config", project_root),
                snippet="No DataValidation/AssetValidation markers found in scanned config files.",
            ),
            why_it_matters="Data validation hooks are useful for turning asset and content rules into CI-friendly checks.",
            recommended_action="Consider documenting how asset validation is handled, even if this project uses custom scanner rules.",
            roles=["Technical Artist", "Artist", "Build/DevOps"],
            references=[
                "https://dev.epicgames.com/documentation/unreal-engine/data-validation-in-unreal-engine"
            ],
        )
    ]


def _scan_packaging_settings(project_root: Path, combined_text: str) -> list[Finding]:
    if "[/Script/UnrealEd.ProjectPackagingSettings]" in combined_text:
        return []

    return [
        Finding(
            id="CONFIG_PACKAGING_001",
            title="No explicit project packaging settings found",
            severity="info",
            category="build",
            source=SOURCE,
            evidence=Evidence(
                path=display_path(project_root / "Config", project_root),
                snippet="ProjectPackagingSettings section not found.",
            ),
            why_it_matters="Packaging settings affect cook/package behavior and are important when diagnosing BuildCookRun output.",
            recommended_action="Include packaging settings or build profile documentation when preparing CI and release snapshots.",
            roles=["Programmer", "QA", "Build/DevOps"],
            references=[
                "https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine"
            ],
        )
    ]
