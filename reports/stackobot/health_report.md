# UE5 Pipeline Health Report

## Executive Summary

- Project: `<StackOBotProject>\StackOBot.uproject`
- Health score: `51`
- Total findings: `20`
- Severity: critical=1, warning=0, info=19

## Findings by Category

- `asset_naming`: 11
- `asset_size`: 1
- `automation`: 1
- `build`: 1
- `ddc`: 1
- `project_structure`: 1
- `rendering`: 3
- `validation`: 1

## Findings by Severity

| ID | Severity | Category | Title | Action |
| --- | --- | --- | --- | --- |
| LOG_COOK_001 | critical | build | Cook or package issue detected | Review the surrounding AutomationTool log and reproduce with a saved BuildCookRun command line. |
| ASSET_NAMING_001 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_002 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_003 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_004 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_005 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_006 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_007 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_008 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_009 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_010 | info | asset_naming | Asset uses an unrecognized naming prefix | Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. |
| ASSET_NAMING_SUMMARY | info | asset_naming | Additional assets without recognized naming prefixes were omitted | Run a full asset naming audit and agree on project-specific prefix exceptions. |
| ASSET_SIZE_001 | info | asset_size | Top 5 largest Unreal asset files captured | Review the largest assets with their owners and decide whether compression, LODs, streaming, or split assets are needed. |
| PROJECT_PLUGIN_001 | info | automation | UE editor automation plugins are not enabled in the project file | If editor-side integration is planned, evaluate enabling PythonScriptPlugin or EditorScriptingUtilities. |
| CONFIG_DDC_001 | info | ddc | No Shared DDC configuration signal found | Review whether this project should document or configure a shared DDC for team iteration speed. |
| PROJECT_STRUCTURE_SOURCE_MISSING | info | project_structure | Useful project folder missing: Source | Include Source in snapshots when you want this scanner to provide deeper pipeline checks. |
| CONFIG_RENDER_001 | info | rendering | High-cost UE5 rendering feature enabled | Confirm the intended target platforms and capture performance evidence before production milestones. |
| CONFIG_RENDER_002 | info | rendering | High-cost UE5 rendering feature enabled | Confirm the intended target platforms and capture performance evidence before production milestones. |
| CONFIG_RENDER_003 | info | rendering | High-cost UE5 rendering feature enabled | Confirm the intended target platforms and capture performance evidence before production milestones. |
| CONFIG_VALIDATION_001 | info | validation | No data validation configuration signal found | Consider documenting how asset validation is handled, even if this project uses custom scanner rules. |

## Role-based Action Items

### Programmer

- Review the surrounding AutomationTool log and reproduce with a saved BuildCookRun command line. (`LOG_COOK_001`)
- Review whether this project should document or configure a shared DDC for team iteration speed. (`CONFIG_DDC_001`)
- Confirm the intended target platforms and capture performance evidence before production milestones. (`CONFIG_RENDER_001`)
- Confirm the intended target platforms and capture performance evidence before production milestones. (`CONFIG_RENDER_002`)
- Confirm the intended target platforms and capture performance evidence before production milestones. (`CONFIG_RENDER_003`)

### Technical Artist

- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_001`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_002`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_003`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_004`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_005`)

### Artist

- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_001`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_002`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_003`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_004`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_005`)

### QA

- Review the surrounding AutomationTool log and reproduce with a saved BuildCookRun command line. (`LOG_COOK_001`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_001`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_002`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_003`)
- Review whether the asset follows the project's naming convention or add the prefix to the allowed rule set. (`ASSET_NAMING_004`)

### Build/DevOps

- Review the surrounding AutomationTool log and reproduce with a saved BuildCookRun command line. (`LOG_COOK_001`)
- Review the largest assets with their owners and decide whether compression, LODs, streaming, or split assets are needed. (`ASSET_SIZE_001`)
- Review whether this project should document or configure a shared DDC for team iteration speed. (`CONFIG_DDC_001`)
- Consider documenting how asset validation is handled, even if this project uses custom scanner rules. (`CONFIG_VALIDATION_001`)
- If editor-side integration is planned, evaluate enabling PythonScriptPlugin or EditorScriptingUtilities. (`PROJECT_PLUGIN_001`)

## Evidence Table

| ID | Source | Evidence |
| --- | --- | --- |
| PROJECT_STRUCTURE_SOURCE_MISSING | project_scanner | path=Source |
| PROJECT_PLUGIN_001 | project_scanner | path=StackOBot.uproject; value=AudioModulation, ControlRig, EnhancedInput, FullBodyIK, GameplayInsights, GameplayStateTree, Metasound, NiagaraFluids, PCG, PCGGeometryScriptInterop |
| CONFIG_DDC_001 | config_scanner | path=Config/DefaultEngine.ini; snippet=No DerivedDataCache/Shared DDC markers found in scanned config files. |
| CONFIG_RENDER_001 | config_scanner | path=Config/DefaultEngine.ini; line=17; snippet=r.DynamicGlobalIlluminationMethod=1 |
| CONFIG_RENDER_002 | config_scanner | path=Config/DefaultEngine.ini; line=18; snippet=r.ReflectionMethod=1 |
| CONFIG_RENDER_003 | config_scanner | path=Config/DefaultEngine.ini; line=19; snippet=r.Shadow.Virtual.Enable=1 |
| CONFIG_VALIDATION_001 | config_scanner | path=Config; snippet=No DataValidation/AssetValidation markers found in scanned config files. |
| LOG_COOK_001 | log_scanner | path=Saved/Logs/StackOBot.log; line=950; snippet=AutomationTool exiting with ExitCode=1 (Error_Unknown) |
| ASSET_NAMING_001 | asset_scanner | path=Content/Splash/EdSplash.uasset; value=EdSplash.uasset |
| ASSET_NAMING_002 | asset_scanner | path=Content/Splash/Splash.uasset; value=Splash.uasset |
| ASSET_NAMING_003 | asset_scanner | path=Content/StackOBot/AI/StateTree_Elements/STC_PlayerDistance.uasset; value=STC_PlayerDistance.uasset |
| ASSET_NAMING_004 | asset_scanner | path=Content/StackOBot/AI/StateTree_Elements/STC_TargetDistance.uasset; value=STC_TargetDistance.uasset |
| ASSET_NAMING_005 | asset_scanner | path=Content/StackOBot/AI/StateTree_Elements/STT_ForgetPlayer.uasset; value=STT_ForgetPlayer.uasset |
| ASSET_NAMING_006 | asset_scanner | path=Content/StackOBot/AI/StateTree_Elements/STT_SaveLocation.uasset; value=STT_SaveLocation.uasset |
| ASSET_NAMING_007 | asset_scanner | path=Content/StackOBot/AI/StateTree_Elements/STT_SeePlayer.uasset; value=STT_SeePlayer.uasset |
| ASSET_NAMING_008 | asset_scanner | path=Content/StackOBot/AI/StateTree_Elements/STT_SetMovementParameters.uasset; value=STT_SetMovementParameters.uasset |
| ASSET_NAMING_009 | asset_scanner | path=Content/StackOBot/AI/STree_Bug.uasset; value=STree_Bug.uasset |
| ASSET_NAMING_010 | asset_scanner | path=Content/StackOBot/Audio/DATA/Attenuations/Attenuation_characters.uasset; value=Attenuation_characters.uasset |
| ASSET_NAMING_SUMMARY | asset_scanner | path=Content; value=170 |
| ASSET_SIZE_001 | asset_scanner | path=Content; value=Content/StackOBot/Environment/Rocks/SM_RockFlats_01.uasset (149463701 bytes); Content/StackOBot/Environment/Materials/Textures/T_ConcreteTileable_N.uasset (55566840 bytes); Content/StackOBot/Audio/SFX/Waves/Wind_01.uasset (30148638 bytes); Content/StackOBot/Environment/Materials/Textures/T_ConcreteTileable_BC.uasset (23923207 bytes); Content/StackOBot/Audio/MUSIC/Waves/MUS_Crop_Main_Stem_Strings_Loop.uasset (23085402 bytes) |

## Suggested Follow-up Prompts

- Use the cited finding ids to create a prioritized UE5 pipeline cleanup checklist.
- Convert critical and warning findings into Jira-style tasks with owner roles.
- Explain which additional logs or config files would improve confidence for this scan.

## References

- https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine
- https://dev.epicgames.com/documentation/en-us/unreal-engine/derived-data-cache
- https://dev.epicgames.com/documentation/en-us/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine
- https://dev.epicgames.com/documentation/en-us/unreal-engine/recommended-asset-naming-conventions-in-unreal-engine-projects
- https://dev.epicgames.com/documentation/en-us/unreal-engine/scripting-the-unreal-editor-using-python
- https://dev.epicgames.com/documentation/unreal-engine/data-validation-in-unreal-engine
