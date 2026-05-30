from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ue5_health.models import Evidence, Finding
from ue5_health.path_utils import display_path


SOURCE = "log_scanner"


@dataclass(frozen=True)
class LogRule:
    id_prefix: str
    title: str
    severity: str
    category: str
    keywords: tuple[str, ...]
    why_it_matters: str
    recommended_action: str
    roles: tuple[str, ...]
    references: tuple[str, ...] = ()


LOG_RULES = [
    LogRule(
        id_prefix="LOG_SHADER",
        title="Shader compile issue detected",
        severity="warning",
        category="shader",
        keywords=("ShaderCompileWorker", "LogShaderCompilers", "shader compile"),
        why_it_matters="Shader compile instability or repeated compile warnings can slow iteration and mask DDC problems.",
        recommended_action="Review shader compiler output and compare it with DDC settings before the next cook/package run.",
        roles=("Programmer", "Technical Artist", "Build/DevOps"),
        references=("https://dev.epicgames.com/documentation/en-us/unreal-engine/derived-data-cache",),
    ),
    LogRule(
        id_prefix="LOG_DDC",
        title="Derived Data Cache issue detected",
        severity="warning",
        category="ddc",
        keywords=("DerivedDataCache", "DDC", "Shared data cache"),
        why_it_matters="DDC misses and cache path issues often create avoidable waiting time for artists and programmers.",
        recommended_action="Confirm local and shared DDC paths, then capture a clean editor start log after configuration changes.",
        roles=("Programmer", "Technical Artist", "Build/DevOps"),
        references=("https://dev.epicgames.com/documentation/en-us/unreal-engine/derived-data-cache",),
    ),
    LogRule(
        id_prefix="LOG_COOK",
        title="Cook or package issue detected",
        severity="critical",
        category="build",
        keywords=("BuildCookRun", "AutomationTool", "Cook failed", "PackagingResults", "UATHelper"),
        why_it_matters="Cook and package failures block QA handoff, platform testing, and release validation.",
        recommended_action="Review the surrounding AutomationTool log and reproduce with a saved BuildCookRun command line.",
        roles=("Programmer", "QA", "Build/DevOps"),
        references=(
            "https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine",
        ),
    ),
    LogRule(
        id_prefix="LOG_ASSET_REF",
        title="Missing asset reference or load failure detected",
        severity="warning",
        category="asset_reference",
        keywords=("Failed to load", "Can't find file", "missing reference", "LogLinker"),
        why_it_matters="Missing references can surface late during cook/package and waste QA or build engineer time.",
        recommended_action="Open the referenced asset path in the editor, fix redirectors, and re-run asset validation.",
        roles=("Programmer", "Artist", "Technical Artist", "QA"),
        references=("https://dev.epicgames.com/documentation/unreal-engine/data-validation-in-unreal-engine",),
    ),
    LogRule(
        id_prefix="LOG_WORLD_PARTITION",
        title="World Partition or streaming warning detected",
        severity="info",
        category="world_partition",
        keywords=("WorldPartition", "HLOD", "Streaming"),
        why_it_matters="Open-world streaming warnings can grow into build, memory, or traversal issues as content scales.",
        recommended_action="Review World Partition/HLOD warnings with the owning level designer or technical artist.",
        roles=("Technical Artist", "Artist", "QA"),
        references=("https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine",),
    ),
]

PROBLEM_MARKERS = (
    "warning",
    "error",
    "failed",
    "failure",
    "missing",
    "unable",
    "not found",
    "can't find",
)


def scan_logs(project_file: Path, extra_log_dir: Path | None = None) -> list[Finding]:
    project_root = project_file.resolve().parent
    log_roots = [project_root / "Saved" / "Logs"]
    if extra_log_dir is not None:
        log_roots.append(extra_log_dir.resolve())

    log_files = _collect_log_files(log_roots)
    if not log_files:
        return [
            Finding(
                id="LOG_FOLDER_001",
                title="No UE log files found",
                severity="info",
                category="logs",
                source=SOURCE,
                evidence=Evidence(path=display_path(project_root / "Saved" / "Logs", project_root)),
                why_it_matters="Log scanning needs editor, cook, or AutomationTool logs to detect pipeline failures.",
                recommended_action="Include Saved/Logs or pass --log-dir with AutomationTool logs for deeper diagnostics.",
                roles=["Programmer", "QA", "Build/DevOps"],
            )
        ]

    findings: list[Finding] = []
    counters: dict[str, int] = {}

    for log_file in log_files:
        findings.extend(_scan_log_file(log_file, project_root, counters))

    return findings


def _collect_log_files(log_roots: list[Path]) -> list[Path]:
    log_files: list[Path] = []
    seen: set[Path] = set()

    for log_root in log_roots:
        if not log_root.exists():
            continue
        for log_file in sorted(log_root.rglob("*.log")):
            resolved = log_file.resolve()
            if resolved not in seen:
                log_files.append(resolved)
                seen.add(resolved)

    return log_files


def _scan_log_file(log_file: Path, project_root: Path, counters: dict[str, int]) -> list[Finding]:
    findings: list[Finding] = []
    matched_rules_by_file: set[str] = set()

    for line_number, line in enumerate(log_file.read_text(encoding="utf-8-sig", errors="replace").splitlines(), start=1):
        lower_line = line.lower()

        for rule in LOG_RULES:
            if rule.id_prefix in matched_rules_by_file:
                continue
            if not any(keyword.lower() in lower_line for keyword in rule.keywords):
                continue
            if not _is_actionable_match(rule, lower_line):
                continue

            counters[rule.id_prefix] = counters.get(rule.id_prefix, 0) + 1
            matched_rules_by_file.add(rule.id_prefix)
            findings.append(
                Finding(
                    id=f"{rule.id_prefix}_{counters[rule.id_prefix]:03d}",
                    title=rule.title,
                    severity=rule.severity,  # type: ignore[arg-type]
                    category=rule.category,
                    source=SOURCE,
                    evidence=Evidence(
                        path=display_path(log_file, project_root),
                        line=line_number,
                        snippet=line.strip()[:240],
                    ),
                    why_it_matters=rule.why_it_matters,
                    recommended_action=rule.recommended_action,
                    roles=list(rule.roles),
                    references=list(rule.references),
                )
            )

    return findings


def _is_actionable_match(rule: LogRule, lower_line: str) -> bool:
    if rule.id_prefix == "LOG_COOK":
        cook_failure_markers = (
            "buildcookrun failed",
            "cook failed",
            "packagingresults: error",
            "automationtool exiting with exitcode",
            "uathelper: packaging",
            "error:",
        )
        return any(marker in lower_line for marker in cook_failure_markers)

    if rule.id_prefix == "LOG_ASSET_REF":
        if ".dll" in lower_line:
            return False
        asset_reference_markers = (
            "/game/",
            ".uasset",
            ".umap",
            "loglinker",
            "can't find file",
            "missing reference",
        )
        return any(marker in lower_line for marker in asset_reference_markers) and any(
            marker in lower_line for marker in PROBLEM_MARKERS
        )

    if rule.id_prefix == "LOG_WORLD_PARTITION":
        world_markers = ("logworldpartition", "loghlod", "worldpartition", "hlod")
        return any(marker in lower_line for marker in world_markers) and any(
            marker in lower_line for marker in PROBLEM_MARKERS
        )

    if rule.id_prefix in {"LOG_SHADER", "LOG_DDC"}:
        return "warning" in lower_line or "error" in lower_line

    return True
