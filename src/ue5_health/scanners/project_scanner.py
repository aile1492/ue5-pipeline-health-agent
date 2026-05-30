from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ue5_health.models import Evidence, Finding
from ue5_health.path_utils import display_path


SOURCE = "project_scanner"
AUTOMATION_PLUGIN_NAMES = {
    "PythonScriptPlugin",
    "EditorScriptingUtilities",
}


def scan_project(project_file: Path) -> list[Finding]:
    project_file = project_file.resolve()
    project_root = project_file.parent
    findings: list[Finding] = []

    if not project_file.exists():
        return [
            Finding(
                id="PROJECT_FILE_001",
                title=".uproject file was not found",
                severity="critical",
                category="project",
                source=SOURCE,
                evidence=Evidence(path=str(project_file)),
                why_it_matters="The scanner needs a valid .uproject file to determine the UE project root and metadata.",
                recommended_action="Check the --project path and pass the full path to the target .uproject file.",
                roles=["Programmer", "Build/DevOps"],
            )
        ]

    if project_file.suffix.lower() != ".uproject":
        findings.append(
            Finding(
                id="PROJECT_FILE_002",
                title="Project path does not point to a .uproject file",
                severity="critical",
                category="project",
                source=SOURCE,
                evidence=Evidence(path=display_path(project_file, project_root), value=project_file.suffix),
                why_it_matters="UE project health checks are anchored around the .uproject file.",
                recommended_action="Pass a .uproject file instead of a folder or unrelated file.",
                roles=["Programmer", "Build/DevOps"],
            )
        )
        return findings

    project_data = _load_uproject(project_file, project_root)
    if isinstance(project_data, Finding):
        findings.append(project_data)
        return findings

    findings.extend(_scan_project_folders(project_root))
    findings.extend(_scan_plugins(project_file, project_root, project_data))
    findings.extend(_scan_engine_association(project_file, project_root, project_data))
    return findings


def _load_uproject(project_file: Path, project_root: Path) -> dict[str, Any] | Finding:
    try:
        return json.loads(project_file.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as exc:
        return Finding(
            id="PROJECT_PARSE_001",
            title=".uproject JSON parse failed",
            severity="critical",
            category="project",
            source=SOURCE,
            evidence=Evidence(
                path=display_path(project_file, project_root),
                line=exc.lineno,
                snippet=exc.msg,
            ),
            why_it_matters="Invalid .uproject metadata can block automation tools from reading project configuration.",
            recommended_action="Open the .uproject file and fix the JSON syntax before running additional checks.",
            roles=["Programmer", "Build/DevOps"],
        )


def _scan_project_folders(project_root: Path) -> list[Finding]:
    findings: list[Finding] = []

    required_folders = {
        "Config": "Project settings and pipeline-related defaults are usually stored here.",
        "Content": "Game assets and maps are expected under Content for later asset hygiene checks.",
    }
    optional_but_useful_folders = {
        "Source": "No Source folder was found. This can be normal for Blueprint-only projects, but code projects usually need it.",
        "Saved/Logs": "No Saved/Logs folder was found. Log-based pipeline checks will have less evidence.",
    }

    for folder_name, reason in required_folders.items():
        folder_path = project_root / folder_name
        if not folder_path.exists():
            findings.append(
                Finding(
                    id=f"PROJECT_STRUCTURE_{folder_name.upper()}_MISSING",
                    title=f"Required project folder missing: {folder_name}",
                    severity="critical",
                    category="project_structure",
                    source=SOURCE,
                    evidence=Evidence(path=display_path(folder_path, project_root)),
                    why_it_matters=reason,
                    recommended_action=f"Confirm whether this snapshot is complete and restore the {folder_name} folder if needed.",
                    roles=["Programmer", "Build/DevOps"],
                )
            )

    for folder_name, reason in optional_but_useful_folders.items():
        folder_path = project_root / folder_name
        if not folder_path.exists():
            findings.append(
                Finding(
                    id=f"PROJECT_STRUCTURE_{folder_name.replace('/', '_').upper()}_MISSING",
                    title=f"Useful project folder missing: {folder_name}",
                    severity="info",
                    category="project_structure",
                    source=SOURCE,
                    evidence=Evidence(path=display_path(folder_path, project_root)),
                    why_it_matters=reason,
                    recommended_action=f"Include {folder_name} in snapshots when you want this scanner to provide deeper pipeline checks.",
                    roles=["Programmer", "Build/DevOps", "QA"],
                )
            )

    return findings


def _scan_plugins(project_file: Path, project_root: Path, project_data: dict[str, Any]) -> list[Finding]:
    plugins = project_data.get("Plugins", [])
    enabled_plugins = {
        plugin.get("Name")
        for plugin in plugins
        if isinstance(plugin, dict) and plugin.get("Enabled") is True
    }

    if enabled_plugins.intersection(AUTOMATION_PLUGIN_NAMES):
        return []

    return [
            Finding(
                id="PROJECT_PLUGIN_001",
                title="UE editor automation plugins are not enabled in the project file",
                severity="info",
                category="automation",
                source=SOURCE,
                evidence=Evidence(
                path=display_path(project_file, project_root),
                value=", ".join(sorted(enabled_plugins)) if enabled_plugins else "No enabled plugins listed",
            ),
            why_it_matters="Python and Editor Scripting plugins make it easier to connect scanner output to UE editor automation later. This is an integration readiness signal, not a project defect.",
            recommended_action="If editor-side integration is planned, evaluate enabling PythonScriptPlugin or EditorScriptingUtilities.",
            roles=["Programmer", "Technical Artist", "Build/DevOps"],
            references=[
                "https://dev.epicgames.com/documentation/en-us/unreal-engine/scripting-the-unreal-editor-using-python"
            ],
        )
    ]


def _scan_engine_association(project_file: Path, project_root: Path, project_data: dict[str, Any]) -> list[Finding]:
    engine_association = str(project_data.get("EngineAssociation", "")).strip()
    if engine_association:
        return []

    return [
        Finding(
            id="PROJECT_ENGINE_001",
            title="EngineAssociation is missing from .uproject",
            severity="info",
            category="project",
            source=SOURCE,
            evidence=Evidence(path=display_path(project_file, project_root), value="EngineAssociation missing"),
            why_it_matters="A missing engine association can make local automation less predictable across machines.",
            recommended_action="Confirm the target UE version in project documentation or set EngineAssociation where appropriate.",
            roles=["Programmer", "Build/DevOps"],
        )
    ]
