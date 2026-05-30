# UE5 Pipeline Health Report

## Executive Summary

- Project: `samples/problem_project_snapshot/DemoGame.uproject`
- Health score: `0`
- Total findings: `24`
- Severity: critical=1, warning=12, info=11

## Findings by Category

- `asset_naming`: 7
- `asset_path`: 1
- `asset_reference`: 1
- `asset_size`: 1
- `automation`: 1
- `build`: 2
- `config`: 1
- `ddc`: 2
- `project_structure`: 1
- `rendering`: 4
- `shader`: 1
- `validation`: 1
- `world_partition`: 1

## Findings by Severity

| ID | Severity | Category | Title | Action |
| --- | --- | --- | --- | --- |
| LOG_COOK_001 | critical | build | Cook or package issue detected | Review the surrounding AutomationTool log and reproduce with a saved BuildCookRun command line. |
| ASSET_NAMING_001 | warning | asset_naming | Asset does not use a recognized UE naming prefix | Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. |
| ASSET_NAMING_002 | warning | asset_naming | Asset does not use a recognized UE naming prefix | Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. |
| ASSET_NAMING_003 | warning | asset_naming | Asset does not use a recognized UE naming prefix | Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. |
| ASSET_NAMING_004 | warning | asset_naming | Asset does not use a recognized UE naming prefix | Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. |
| ASSET_TEMP_001 | warning | asset_naming | Temporary or ambiguous asset name detected | Rename the asset to describe its type, owner, and purpose using the project naming convention. |
| ASSET_TEMP_002 | warning | asset_naming | Temporary or ambiguous asset name detected | Rename the asset to describe its type, owner, and purpose using the project naming convention. |
| ASSET_TEMP_003 | warning | asset_naming | Temporary or ambiguous asset name detected | Rename the asset to describe its type, owner, and purpose using the project naming convention. |
| LOG_ASSET_REF_001 | warning | asset_reference | Missing asset reference or load failure detected | Open the referenced asset path in the editor, fix redirectors, and re-run asset validation. |
| PROJECT_PLUGIN_001 | warning | automation | UE editor automation plugins are not enabled in the project file | If editor-side integration is planned, evaluate enabling PythonScriptPlugin or EditorScriptingUtilities. |
| CONFIG_DDC_001 | warning | ddc | No Shared DDC configuration signal found | Review whether this project should document or configure a shared DDC for team iteration speed. |
| LOG_DDC_001 | warning | ddc | Derived Data Cache issue detected | Confirm local and shared DDC paths, then capture a clean editor start log after configuration changes. |
| LOG_SHADER_001 | warning | shader | Shader compile issue detected | Review shader compiler output and compare it with DDC settings before the next cook/package run. |
| ASSET_PATH_001 | info | asset_path | Asset path contains spaces or non-ASCII characters | Confirm project path rules and rename assets only after redirector-safe review in the editor. |
| ASSET_SIZE_001 | info | asset_size | Top 5 largest Unreal asset files captured | Review the largest assets with their owners and decide whether compression, LODs, streaming, or split assets are needed. |
| CONFIG_PACKAGING_001 | info | build | No explicit project packaging settings found | Include packaging settings or build profile documentation when preparing CI and release snapshots. |
| CONFIG_FILE_DEFAULTEDITOR_INI_MISSING | info | config | Expected config file missing: DefaultEditor.ini | Include DefaultEditor.ini in the snapshot if the project uses it. |
| PROJECT_STRUCTURE_SOURCE_MISSING | info | project_structure | Useful project folder missing: Source | Include Source in snapshots when you want this scanner to provide deeper pipeline checks. |
| CONFIG_RENDER_001 | info | rendering | High-cost UE5 rendering feature enabled | Confirm the intended target platforms and capture performance evidence before production milestones. |
| CONFIG_RENDER_002 | info | rendering | High-cost UE5 rendering feature enabled | Confirm the intended target platforms and capture performance evidence before production milestones. |
| CONFIG_RENDER_003 | info | rendering | High-cost UE5 rendering feature enabled | Confirm the intended target platforms and capture performance evidence before production milestones. |
| CONFIG_RENDER_004 | info | rendering | High-cost UE5 rendering feature enabled | Confirm the intended target platforms and capture performance evidence before production milestones. |
| CONFIG_VALIDATION_001 | info | validation | No data validation configuration signal found | Consider documenting how asset validation is handled, even if this project uses custom scanner rules. |
| LOG_WORLD_PARTITION_001 | info | world_partition | World Partition or streaming warning detected | Review World Partition/HLOD warnings with the owning level designer or technical artist. |

## Role-based Action Items

### Programmer

- Review the surrounding AutomationTool log and reproduce with a saved BuildCookRun command line. (`LOG_COOK_001`)
- Review whether this project should document or configure a shared DDC for team iteration speed. (`CONFIG_DDC_001`)
- Open the referenced asset path in the editor, fix redirectors, and re-run asset validation. (`LOG_ASSET_REF_001`)
- Confirm local and shared DDC paths, then capture a clean editor start log after configuration changes. (`LOG_DDC_001`)
- Review shader compiler output and compare it with DDC settings before the next cook/package run. (`LOG_SHADER_001`)

### Technical Artist

- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_001`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_002`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_003`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_004`)
- Rename the asset to describe its type, owner, and purpose using the project naming convention. (`ASSET_TEMP_001`)

### Artist

- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_001`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_002`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_003`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_004`)
- Rename the asset to describe its type, owner, and purpose using the project naming convention. (`ASSET_TEMP_001`)

### QA

- Review the surrounding AutomationTool log and reproduce with a saved BuildCookRun command line. (`LOG_COOK_001`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_001`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_002`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_003`)
- Rename the asset with a project-approved prefix such as BP_, SM_, SK_, M_, MI_, T_, WBP_, or L_. (`ASSET_NAMING_004`)

### Build/DevOps

- Review the surrounding AutomationTool log and reproduce with a saved BuildCookRun command line. (`LOG_COOK_001`)
- Review whether this project should document or configure a shared DDC for team iteration speed. (`CONFIG_DDC_001`)
- Confirm local and shared DDC paths, then capture a clean editor start log after configuration changes. (`LOG_DDC_001`)
- Review shader compiler output and compare it with DDC settings before the next cook/package run. (`LOG_SHADER_001`)
- If editor-side integration is planned, evaluate enabling PythonScriptPlugin or EditorScriptingUtilities. (`PROJECT_PLUGIN_001`)

## Evidence Table

| ID | Source | Evidence |
| --- | --- | --- |
| PROJECT_STRUCTURE_SOURCE_MISSING | project_scanner | path=Source |
| PROJECT_PLUGIN_001 | project_scanner | path=DemoGame.uproject; value=EnhancedInput, OnlineSubsystem |
| CONFIG_FILE_DEFAULTEDITOR_INI_MISSING | config_scanner | path=Config/DefaultEditor.ini |
| CONFIG_DDC_001 | config_scanner | path=Config/DefaultEngine.ini; snippet=No DerivedDataCache/Shared DDC markers found in scanned config files. |
| CONFIG_RENDER_001 | config_scanner | path=Config/DefaultEngine.ini; line=2; snippet=r.DynamicGlobalIlluminationMethod=1 |
| CONFIG_RENDER_002 | config_scanner | path=Config/DefaultEngine.ini; line=3; snippet=r.ReflectionMethod=1 |
| CONFIG_RENDER_003 | config_scanner | path=Config/DefaultEngine.ini; line=4; snippet=r.Shadow.Virtual.Enable=1 |
| CONFIG_RENDER_004 | config_scanner | path=Config/DefaultEngine.ini; line=5; snippet=r.Nanite.ProjectEnabled=1 |
| CONFIG_VALIDATION_001 | config_scanner | path=Config; snippet=No DataValidation/AssetValidation markers found in scanned config files. |
| CONFIG_PACKAGING_001 | config_scanner | path=Config; snippet=ProjectPackagingSettings section not found. |
| LOG_DDC_001 | log_scanner | path=Saved/Logs/DemoGame.log; line=2; snippet=[2026.05.31-09.10.04:028][000]LogDerivedDataCache: Warning: Shared data cache path is not configured, using local cache only. |
| LOG_SHADER_001 | log_scanner | path=Saved/Logs/DemoGame.log; line=3; snippet=[2026.05.31-09.10.06:451][000]LogShaderCompilers: Warning: ShaderCompileWorker terminated unexpectedly for job 42. |
| LOG_ASSET_REF_001 | log_scanner | path=Saved/Logs/DemoGame.log; line=4; snippet=[2026.05.31-09.10.08:006][000]LogLinker: Warning: Failed to load '/Game/Characters/MissingHero.MissingHero' |
| LOG_WORLD_PARTITION_001 | log_scanner | path=Saved/Logs/DemoGame.log; line=5; snippet=[2026.05.31-09.10.09:721][000]LogWorldPartition: Warning: HLOD layer for /Game/Maps/OpenWorld is missing. |
| LOG_COOK_001 | log_scanner | path=Saved/Logs/DemoGame.log; line=6; snippet=[2026.05.31-09.10.12:808][000]LogUATHelper: Packaging (Windows): ERROR: AutomationTool was unable to run successfully. BuildCookRun failed. |
| ASSET_NAMING_001 | asset_scanner | path=Content/Blueprints/NewBlueprint.uasset; value=NewBlueprint.uasset |
| ASSET_NAMING_002 | asset_scanner | path=Content/Maps/Test_Map.umap; value=Test_Map.umap |
| ASSET_NAMING_003 | asset_scanner | path=Content/Materials/Final_Final_Material.uasset; value=Final_Final_Material.uasset |
| ASSET_NAMING_004 | asset_scanner | path=Content/UI/Main Menu.uasset; value=Main Menu.uasset |
| ASSET_TEMP_001 | asset_scanner | path=Content/Blueprints/NewBlueprint.uasset; value=NewBlueprint |
| ASSET_TEMP_002 | asset_scanner | path=Content/Maps/Test_Map.umap; value=Test |
| ASSET_TEMP_003 | asset_scanner | path=Content/Materials/Final_Final_Material.uasset; value=Final_Final |
| ASSET_PATH_001 | asset_scanner | path=Content/UI/Main Menu.uasset |
| ASSET_SIZE_001 | asset_scanner | path=Content; value=Content/Materials/Final_Final_Material.uasset (75 bytes); Content/Blueprints/NewBlueprint.uasset (72 bytes); Content/Maps/Test_Map.umap (70 bytes); Content/Characters/SK_Hero.uasset (66 bytes); Content/UI/Main Menu.uasset (65 bytes) |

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
- https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine
- https://dev.epicgames.com/documentation/unreal-engine/data-validation-in-unreal-engine
