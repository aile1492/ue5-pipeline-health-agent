from __future__ import annotations

from pathlib import Path

from ue5_health.models import Evidence, Finding
from ue5_health.path_utils import display_path


SOURCE = "asset_scanner"
UNREAL_ASSET_SUFFIXES = {".uasset", ".umap"}

RECOMMENDED_PREFIXES = (
    "BP_",
    "WBP_",
    "ABP_",
    "M_",
    "MI_",
    "MF_",
    "T_",
    "RT_",
    "SM_",
    "SK_",
    "PHYS_",
    "S_",
    "NS_",
    "L_",
    "DT_",
    "DA_",
    "E_",
    "ST_",
    "BPI_",
    "EQS_",
    "UI_",
    "StrT_",
)

TEMPORARY_NAME_MARKERS = (
    "NewBlueprint",
    "Untitled",
    "Backup",
    "Final_Final",
    "Copy",
    "Test",
)


def scan_assets(project_file: Path, top_n: int = 5) -> list[Finding]:
    project_root = project_file.resolve().parent
    content_root = project_root / "Content"

    if not content_root.exists():
        return [
            Finding(
                id="ASSET_FOLDER_001",
                title="Content folder was not found",
                severity="critical",
                category="asset",
                source=SOURCE,
                evidence=Evidence(path=display_path(content_root, project_root)),
                why_it_matters="Content is required for asset naming and asset hygiene checks.",
                recommended_action="Provide a complete UE project snapshot with the Content folder.",
                roles=["Artist", "Technical Artist", "Build/DevOps"],
            )
        ]

    asset_files = sorted(
        path
        for path in content_root.rglob("*")
        if path.is_file()
        and path.suffix.lower() in UNREAL_ASSET_SUFFIXES
        and not _is_engine_generated_asset_path(path, content_root)
    )
    findings: list[Finding] = []

    if not asset_files:
        findings.append(
            Finding(
                id="ASSET_FILE_001",
                title="No Unreal asset files found in Content",
                severity="info",
                category="asset",
                source=SOURCE,
                evidence=Evidence(path=display_path(content_root, project_root)),
                why_it_matters="Asset scanner needs .uasset or .umap files to evaluate naming and size signals.",
                recommended_action="Include representative .uasset/.umap files in snapshots for asset hygiene checks.",
                roles=["Artist", "Technical Artist"],
            )
        )
        return findings

    findings.extend(_scan_naming(project_root, asset_files))
    findings.extend(_scan_temporary_names(project_root, asset_files))
    findings.extend(_scan_path_compatibility(project_root, asset_files))
    findings.extend(_scan_largest_assets(project_root, asset_files, top_n))
    return findings


def _scan_naming(project_root: Path, asset_files: list[Path]) -> list[Finding]:
    findings: list[Finding] = []
    bad_assets = [
        asset
        for asset in asset_files
        if not _is_ignored_for_naming(asset, project_root)
        and not asset.name.startswith(RECOMMENDED_PREFIXES)
    ]

    for index, asset in enumerate(bad_assets[:10], start=1):
        findings.append(
            Finding(
                id=f"ASSET_NAMING_{index:03d}",
                title="Asset uses an unrecognized naming prefix",
                severity="info",
                category="asset_naming",
                source=SOURCE,
                evidence=Evidence(
                    path=display_path(asset, project_root),
                    value=asset.name,
                ),
                why_it_matters="Consistent prefixes make assets easier to search, filter, validate, and discuss across disciplines. Project-specific prefixes may be valid, so this is informational unless paired with temporary naming patterns.",
                recommended_action="Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set.",
                roles=["Artist", "Technical Artist", "QA"],
                references=[
                    "https://dev.epicgames.com/documentation/en-us/unreal-engine/recommended-asset-naming-conventions-in-unreal-engine-projects"
                ],
            )
        )

    if len(bad_assets) > 10:
        findings.append(
            Finding(
                id="ASSET_NAMING_SUMMARY",
                title="Additional assets without recognized naming prefixes were omitted",
                severity="info",
                category="asset_naming",
                source=SOURCE,
                evidence=Evidence(
                    path=display_path(project_root / "Content", project_root),
                    value=str(len(bad_assets) - 10),
                ),
                why_it_matters="Large numbers of inconsistent asset names usually indicate that naming rules are not automated.",
                recommended_action="Run a full asset naming audit and agree on project-specific prefix exceptions.",
                roles=["Artist", "Technical Artist", "QA"],
            )
        )

    return findings


def _scan_temporary_names(project_root: Path, asset_files: list[Path]) -> list[Finding]:
    findings: list[Finding] = []

    for asset in asset_files:
        if _is_ignored_for_naming(asset, project_root):
            continue
        matching_marker = next((marker for marker in TEMPORARY_NAME_MARKERS if _has_temp_marker(asset.stem, marker)), None)
        if matching_marker is None:
            continue

        findings.append(
            Finding(
                id=f"ASSET_TEMP_{len(findings) + 1:03d}",
                title="Temporary or ambiguous asset name detected",
                severity="warning",
                category="asset_naming",
                source=SOURCE,
                evidence=Evidence(
                    path=display_path(asset, project_root),
                    value=matching_marker,
                ),
                why_it_matters="Temporary names make ownership and intent unclear, especially when assets reach cook/package or QA.",
                recommended_action="Rename the asset to describe its type, owner, and purpose using the project naming convention.",
                roles=["Artist", "Technical Artist", "QA"],
            )
        )

    return findings


def _is_engine_generated_asset_path(path: Path, content_root: Path) -> bool:
    try:
        parts = path.relative_to(content_root).parts
    except ValueError:
        return False
    return any(part in {"__ExternalActors__", "__ExternalObjects__"} for part in parts)


def _is_ignored_for_naming(path: Path, project_root: Path) -> bool:
    try:
        parts = path.relative_to(project_root / "Content").parts
    except ValueError:
        return False
    return any(part.startswith("_") for part in parts)


def _has_temp_marker(stem: str, marker: str) -> bool:
    lower_stem = stem.lower()
    lower_marker = marker.lower()
    tokens = [token for token in lower_stem.replace("-", "_").split("_") if token]

    if lower_marker == "final_final":
        return "final_final" in lower_stem
    if marker in {"NewBlueprint", "Untitled"}:
        return lower_stem.startswith(lower_marker)
    return lower_marker in tokens


def _scan_path_compatibility(project_root: Path, asset_files: list[Path]) -> list[Finding]:
    findings: list[Finding] = []

    for asset in asset_files:
        relative_path = display_path(asset, project_root)
        if " " not in relative_path and all(ord(char) < 128 for char in relative_path):
            continue

        findings.append(
            Finding(
                id=f"ASSET_PATH_{len(findings) + 1:03d}",
                title="Asset path contains spaces or non-ASCII characters",
                severity="info",
                category="asset_path",
                source=SOURCE,
                evidence=Evidence(path=relative_path),
                why_it_matters="Some automation scripts, build logs, or external tools are less reliable with spaces or non-ASCII asset paths.",
                recommended_action="Confirm project path rules and rename assets only after redirector-safe review in the editor.",
                roles=["Artist", "Technical Artist", "Build/DevOps"],
            )
        )

    return findings


def _scan_largest_assets(project_root: Path, asset_files: list[Path], top_n: int) -> list[Finding]:
    if top_n <= 0:
        return []

    largest_assets = sorted(asset_files, key=lambda path: path.stat().st_size, reverse=True)[:top_n]
    if not largest_assets:
        return []

    summary = "; ".join(
        f"{display_path(asset, project_root)} ({asset.stat().st_size} bytes)"
        for asset in largest_assets
    )

    return [
        Finding(
            id="ASSET_SIZE_001",
            title=f"Top {len(largest_assets)} largest Unreal asset files captured",
            severity="info",
            category="asset_size",
            source=SOURCE,
            evidence=Evidence(
                path=display_path(project_root / "Content", project_root),
                value=summary,
            ),
            why_it_matters="Largest asset lists help teams decide what to inspect first when package size, cook time, or load time grows.",
            recommended_action="Review the largest assets with their owners and decide whether compression, LODs, streaming, or split assets are needed.",
            roles=["Artist", "Technical Artist", "Build/DevOps", "QA"],
        )
    ]
