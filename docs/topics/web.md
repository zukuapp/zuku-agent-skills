# 웹과 2D·3D 엔진

[전체 목록](../index.md) · [설치 안내](../../README.md)

## [Phaser에서 한 판과 HUD의 수명 맞추기](../../skills/zuku-phaser-core/SKILL.md)

Phaser 장면을 시작·중단·재시작할 때 이벤트가 누적되거나 게임과 HUD가 서로 다른 상태를 표시하는 문제를 다룬다.

```text
$zuku-phaser-core Phaser에서 재시작할 때마다 점수가 10점씩 더 붙어. 플레이 장면과 HUD의 이벤트 연결·해제 위치를 찾고 세 번 재시작하는 검증을 만들어 줘.
```

## [Phaser Arcade Physics에서 충돌과 겹침 나누기](../../skills/zuku-phaser-arcade-physics/SKILL.md)

Phaser Arcade Physics의 캐릭터 충돌 상자, 바닥 판정, 수집물 중복 획득과 빠른 투사체 관통을 점검할 때 사용한다.

```text
$zuku-phaser-arcade-physics Phaser Arcade Physics로 만든 횡스크롤 게임에서 열매가 두 번 집히고 빠른 탄환이 벽을 넘어가. 두 경우의 판정 방식과 회귀 검사를 나눠 줘.
```

## [Three.js 화면 크기와 카메라 구도 고정하기](../../skills/zuku-threejs-scene-setup/SKILL.md)

Three.js 캔버스가 늘어나거나 카메라 밖으로 장면이 잘리고, 화면 전환 뒤 렌더 루프가 중복될 때 초기 구성을 점검한다.

```text
$zuku-threejs-scene-setup Three.js 퍼즐판이 작은 휴대폰에서 잘려. 실제 컨테이너 크기와 시야각으로 보이는 범위를 계산하고 화면을 다시 열었을 때 렌더링 중복도 점검해 줘.
```

## [glTF 모델을 바꿔도 장면이 비지 않게 불러오기](../../skills/zuku-threejs-gltf-loading/SKILL.md)

Three.js에서 glTF·GLB 모델의 의존 파일, 축척, 애니메이션 또는 비동기 교체 실패를 처리할 때 사용한다.

```text
$zuku-threejs-gltf-loading Three.js 캐릭터 선택에서 GLB를 빠르게 바꾸면 이전 캐릭터가 다시 보여. 마지막 선택 유지, 발 위치, 로딩 실패 시 복구까지 설계해 줘.
```

## [Three.js 재질을 기준 물체로 비교하기](../../skills/zuku-threejs-materials-lighting/SKILL.md)

Three.js의 금속·거친 표면이 너무 어둡거나 색이 바래 보일 때 텍스처 색 공간, 환경 반사, 조명과 노출을 분리해 점검한다.

```text
$zuku-threejs-materials-lighting 금속 열쇠가 Three.js 장면에서 검게 보여. 회색 구와 금속 구를 기준으로 색 공간, 반사 환경, 거칠기 중 어느 쪽 문제인지 판별해 줘.
```

## [PixiJS에서 붐비는 항구 화면 가볍게 그리기](../../skills/zuku-pixijs-rendering/SKILL.md)

PixiJS에서 스프라이트가 많은 2D 장면의 그리기 순서, 텍스처 교체와 프레임 저하를 다룰 때 사용한다.

```text
$zuku-pixijs-rendering PixiJS 항구에서 물보라가 몰리면 프레임이 길어져. 표시 순서를 지키면서 아틀라스, 객체 재사용, 구역 캐시의 효과를 각각 비교해 줘.
```

## [Ebitengine에서 틱과 그리기 분리하기](../../skills/zuku-ebitengine-game/SKILL.md)

Go 기반 Ebitengine에서 Update·Draw·Layout의 책임을 나누고 논리 해상도, 입력과 게임 진행 속도를 맞출 때 사용한다.

```text
$zuku-ebitengine-game Go Ebitengine 프로젝트에서 저사양 환경만 이동 속도가 달라져. Update와 Draw를 분리하고 24틱 이동량을 고정 입력으로 확인해 줘.
```

## [Bevy ECS에서 수확과 점수 처리를 한 번씩 실행하기](../../skills/zuku-bevy-ecs/SKILL.md)

Rust Bevy에서 시스템 실행 순서가 흔들리거나 같은 엔티티를 중복 처리할 때 컴포넌트, 자원, 명령 적용 시점을 정리한다.

```text
$zuku-bevy-ecs Bevy 게임에서 두 캐릭터가 같은 열매를 수확하면 점수가 두 번 올라. 컴포넌트와 시스템 순서를 정리하고 중복 지급 테스트를 만들어 줘.
```

## [Defold에서 방 전환과 메시지 순서 정리하기](../../skills/zuku-defold-core/SKILL.md)

Defold 프로젝트에서 컬렉션 전환, 게임 오브젝트 메시지, 팩토리 생성과 입력 포커스의 수명을 맞출 때 사용한다.

```text
$zuku-defold-core Defold에서 출구를 연타하면 방이 두 번 바뀌고 캐릭터 입력이 사라져. 프록시 메시지와 입력 포커스 이전 순서를 정리해 줘.
```

## [LÖVE에서 느린 프레임에도 점프를 한 번만 처리하기](../../skills/zuku-love2d-core/SKILL.md)

LÖVE와 Lua로 만든 2D 게임에서 가변 프레임 이동, 충돌 갱신, 키 입력과 화면 배율을 안정화할 때 사용한다.

```text
$zuku-love2d-core LÖVE 게임에서 창을 옮긴 뒤 캐릭터가 벽을 통과해. 고정 간격 갱신과 점프 입력 소비 구조를 제안하고 시간 상한의 영향도 알려 줘.
```

## [pygame에서 하나의 루프로 시작과 재도전 처리하기](../../skills/zuku-pygame-core/SKILL.md)

pygame에서 이벤트 큐가 밀리거나 느린 이동이 사라지고 재시작할 때 루프가 늘어나는 문제를 잡을 때 사용한다.

```text
$zuku-pygame-core pygame에서 천천히 움직이는 적이 멈춰 있고 재시작할수록 생성 속도가 빨라져. 좌표 누적과 이벤트 타이머의 수명을 함께 고쳐 줘.
```
