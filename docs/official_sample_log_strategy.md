# Official Unreal Sample Log Strategy

작성일: 2026-05-31

## 결론

UE5 로그가 없는 경우, Epic이 제공하는 공식 샘플 프로젝트를 사용해 포트폴리오용 로그 근거를 만들 수 있다.

다만 Epic이 일반적으로 "완성된 로그 파일"을 배포하는 방식은 아니다. 공식 샘플 프로젝트를 다운로드한 뒤, 로컬 Unreal Editor에서 열기/실행/쿠킹/패키징을 수행해 `Saved/Logs`와 AutomationTool 로그를 직접 생성하는 방식이 가장 적절하다.

## 확인한 공식 근거

- Unreal Logging 문서: 로그는 Unreal Editor의 Output Log에서 볼 수 있고, 프로젝트의 `Saved/Logs` 디렉터리에 저장된다.
- Build Operations 문서: 패키징 과정은 UAT/AutomationTool의 `BuildCookRun`을 사용하며, cook/build/stage/package/deploy/run 단계로 구성된다.
- Lyra 문서: Epic Games Launcher의 Unreal Engine > Samples에서 Lyra Starter Game을 Create Project로 생성할 수 있다.
- Stack O Bot 문서: Fab/Epic Games Launcher를 통해 sample project를 생성할 수 있고, PCG, Blueprints, level instances, HLOD 등 UE5 기능을 포함한다.
- City Sample 문서: Lumen, Nanite, Virtual Shadow Maps, World Partition 계열 대형 프로젝트 신호를 얻기 좋다.

## 추천 샘플

### 1. Stack O Bot

가장 추천한다.

이유:

- 공식 UE5 sample project다.
- Lyra나 City Sample보다 포트폴리오 실험 비용이 낮다.
- PCG, Blueprints, HLOD, level instances 등 pipeline health scanner가 볼 만한 기능이 있다.
- PC와 모바일까지 고려된 샘플이라 "가벼운 공식 프로젝트"로 쓰기 좋다.

사용 목적:

- healthy snapshot
- editor startup log
- asset naming/config baseline
- HLOD/PCG 관련 정보가 있는 현실적인 프로젝트 구조

### 2. Lyra Starter Game

두 번째 추천이다.

이유:

- Epic의 대표적인 UE5 sample game이다.
- 실제 게임 구조, plugin, config, multiplayer/EOS 설정 등 복잡도가 있다.
- BuildCookRun, packaging, plugin/config scanner 데모에 좋다.

주의:

- EOS 설정이나 source build 관련 절차가 섞이면 범위가 커질 수 있다.
- 처음 포트폴리오 로그 생성용으로는 Stack O Bot보다 무겁다.

사용 목적:

- config/plugin scanner 검증
- packaging log fixture
- AI action item 품질 검증

### 3. City Sample

선택적 확장으로만 추천한다.

이유:

- Lumen, Nanite, Virtual Shadow Maps, World Partition, 대형 에셋/오픈월드 병목 설명에 강하다.
- 하지만 프로젝트 규모가 크고 요구 사양도 높다.

사용 목적:

- 대형 프로젝트 병목 사례 설명
- rendering/world partition category reference

## 로컬 확인 결과

현재 PC에서 확인한 기본 경로:

- `C:\Program Files\Epic Games`
- `<UnrealProjectsRoot>`
- `<WorkspaceRoot>` 아래 `.uproject`

결과:

- 기본 경로에서 Unreal Engine 설치 폴더는 확인되지 않았다.
- 기존 UE 프로젝트는 발견되지 않았다.
- 현재 발견된 `.uproject`는 이 포트폴리오용 샘플인 `samples/problem_project_snapshot/DemoGame.uproject`뿐이다.

따라서 지금 즉시 공식 샘플 기반 로그를 생성하려면 Unreal Engine과 샘플 프로젝트 설치가 먼저 필요하다.

## 추천 절차

### Step 1: Unreal Engine 설치

Epic Games Launcher에서 Unreal Engine 5.6 또는 현재 안정 버전을 설치한다.

### Step 2: Stack O Bot 생성

Fab 또는 Epic Games Launcher의 Fab Library에서 Stack O Bot sample을 `Create Project`로 생성한다.

### Step 3: 기본 로그 생성

프로젝트를 한 번 연 뒤 종료한다.

수집 대상:

```text
<StackOBotProject>/Saved/Logs/*.log
```

### Step 4: Packaging 또는 Cook 로그 생성

Unreal Editor에서 Platforms > Windows > Package Project를 실행하거나, Project Launcher로 Custom Launch Profile을 만든다.

수집 대상:

```text
<StackOBotProject>/Saved/Logs/*.log
%APPDATA%/Unreal Engine/AutomationTool/Logs/**/Log.txt
```

### Step 5: 포트폴리오 샘플로 편입

수집한 로그를 직접 공개하기 전에 다음을 제거한다.

- 개인 사용자 이름
- 절대 경로
- 계정/토큰/인증 정보
- 회사/개인 프로젝트명

그 후 다음 위치에 sanitized fixture로 저장한다.

```text
samples/logs/official_stackobot_editor.log
samples/logs/official_stackobot_buildcookrun.log
```

## 포트폴리오에서의 표현

추천 문장:

> 실제 UE5 로그가 없는 상태에서 임의 로그만 만드는 대신, Epic 공식 sample project인 Stack O Bot/Lyra를 기준으로 로그 수집 절차를 설계했습니다. Unreal Editor와 BuildCookRun에서 생성되는 로그를 sanitized fixture로 편입해 scanner의 현실성을 높이는 구조입니다.

## 참고 링크

- Unreal Logging: https://dev.epicgames.com/documentation/unreal-engine/logging-in-unreal-engine
- Build Operations / BuildCookRun: https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine
- Lyra setup: https://dev.epicgames.com/documentation/unreal-engine/using-lyra-with-epic-online-services-in-unreal-engine
- Stack O Bot: https://dev.epicgames.com/documentation/unreal-engine/stack-o-bot-sample-game-in-unreal-engine
- City Sample: https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration
