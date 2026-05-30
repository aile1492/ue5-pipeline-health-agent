# UE5 Pipeline Health Report

## Executive Summary

- Project: `samples/healthy_project_snapshot/DemoHealthy.uproject`
- Health score: `99`
- Total findings: `1`
- Severity: critical=0, warning=0, info=1

## Findings by Category

- `asset_size`: 1

## Findings by Severity

| ID | Severity | Category | Title | Action |
| --- | --- | --- | --- | --- |
| ASSET_SIZE_001 | info | asset_size | Top 5 largest Unreal asset files captured | Review the largest assets with their owners and decide whether compression, LODs, streaming, or split assets are needed. |

## Role-based Action Items

### Programmer

- No action items from current findings.

### Technical Artist

- Review the largest assets with their owners and decide whether compression, LODs, streaming, or split assets are needed. (`ASSET_SIZE_001`)

### Artist

- Review the largest assets with their owners and decide whether compression, LODs, streaming, or split assets are needed. (`ASSET_SIZE_001`)

### QA

- Review the largest assets with their owners and decide whether compression, LODs, streaming, or split assets are needed. (`ASSET_SIZE_001`)

### Build/DevOps

- Review the largest assets with their owners and decide whether compression, LODs, streaming, or split assets are needed. (`ASSET_SIZE_001`)

## Evidence Table

| ID | Source | Evidence |
| --- | --- | --- |
| ASSET_SIZE_001 | asset_scanner | path=Content; value=Content/Props/SM_Crate.uasset (76 bytes); Content/UI/WBP_StatusPanel.uasset (76 bytes); Content/Materials/M_Surface.uasset (69 bytes); Content/Blueprints/BP_Interactable.uasset (67 bytes); Content/Maps/L_Arena.umap (60 bytes) |

## Suggested Follow-up Prompts

- Use the cited finding ids to create a prioritized UE5 pipeline cleanup checklist.
- Convert critical and warning findings into Jira-style tasks with owner roles.
- Explain which additional logs or config files would improve confidence for this scan.

## References

- No references.
