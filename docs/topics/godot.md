# Godot

[전체 목록](../index.md) · [설치 안내](../../README.md)

## [GDScript로 상호작용 상태를 한곳에서 관리하기](../../skills/zuku-godot-gdscript/SKILL.md)

Godot의 GDScript로 씬 동작을 작성하거나 노드 초기화 순서, 타입 누락과 중복 실행으로 생기는 오류를 줄일 때 사용한다.

```text
$zuku-godot-gdscript Godot 4에서 보급함에 가까이 가서 열기 키를 누르면 한 번만 보상이 나오게 해 줘. 저장 후 돌아왔을 때 수량도 확인해 줘.
```

## [CharacterBody2D에서 속도와 변위 구분하기](../../skills/zuku-godot-2d-movement/SKILL.md)

Godot 4의 CharacterBody2D로 횡스크롤 이동, 점프, 착지와 벽 충돌을 구현하거나 이동 속도 오류를 추적할 때 사용한다.

```text
$zuku-godot-2d-movement Godot 4 횡스크롤 캐릭터가 벽에 붙고 기기마다 속도가 달라져. 가속, 점프, 바닥 판정을 이 예제와 비교해 원인을 찾아 줘.
```

## [Godot 3D 장면의 기준축과 크기 잡기](../../skills/zuku-godot-3d-essentials/SKILL.md)

Godot 3D에서 캐릭터와 카메라의 축이 어긋나거나 모델 크기, 충돌 모양, 조명과 공간 배치를 처음 검토할 때 사용한다.

```text
$zuku-godot-3d-essentials Godot 3D 관측소에서 카메라를 돌리면 전진 방향이 어긋나. 모델의 정면과 카메라 축을 분리하고 문과 충돌체 크기도 맞춰 줘.
```

## [Godot 애니메이션 전환과 행동 종료 관리](../../skills/zuku-godot-animation/SKILL.md)

Godot의 AnimationPlayer와 AnimationTree에서 대기·이동·행동 전환, 재생 위치 초기화, 중단된 애니메이션의 잔여 효과를 다룰 때 사용한다.

```text
$zuku-godot-animation Godot에서 달리다가 우산을 펼치면 첫 장면이 반복돼. AnimationTree의 전환과 도중 피격 시 방어 취소를 함께 고쳐 줘.
```

## [Godot 오디오 버스와 재생 노드의 수명 맞추기](../../skills/zuku-godot-audio/SKILL.md)

Godot에서 효과음이 잘리거나 장면을 바꿔도 소리가 겹치고, 오디오 버스별 음량과 공간 감쇠를 조정해야 할 때 사용한다.

```text
$zuku-godot-audio Godot에서 문을 열면 소리가 중간에 끊기고 비 오는 방을 다시 들어가면 비가 두 배로 들려. 재생 노드 수명과 환경 버스를 정리해 줘.
```

## [Godot C# 노드의 참조와 구독 수명 관리](../../skills/zuku-godot-csharp/SKILL.md)

Godot 프로젝트에 C# 노드를 연결하거나 생명주기, 이벤트 구독 해제, 내보낸 참조와 비동기 작업 오류를 다룰 때 사용한다.

```text
$zuku-godot-csharp Godot C# 상점에서 패널을 다시 열 때마다 주문이 늘어나. 시그널 연결과 비동기 완료 처리를 추적하고 한 번 클릭에 한 건만 기록되게 해 줘.
```

## [Godot 내보내기 결과에서 빠진 리소스 찾기](../../skills/zuku-godot-export/SKILL.md)

Godot 프로젝트를 실행 가능한 파일로 내보낼 때 프리셋, 내보내기 템플릿, 포함 리소스와 실행 환경 차이를 점검한다.

```text
$zuku-godot-export Godot에서 내보낸 버전만 다섯 번째 방이 비어 있어. 동적 로드와 포함 목록을 비교하고 기존 프리셋을 보존한 채 별도 출력으로 확인해 줘.
```

## [Godot 헤드리스 테스트에서 실패를 확실히 전달하기](../../skills/zuku-godot-gdscript-headless-testing/SKILL.md)

Godot GDScript의 게임 규칙과 씬 전환을 디스플레이 없이 재현하고 테스트가 실패하면 종료 상태로 알리도록 만들 때 사용한다.

```text
$zuku-godot-gdscript-headless-testing 문을 연 뒤 열쇠가 두 번 줄어드는 회귀를 Godot 헤드리스 검사로 잡아 줘. 정상과 의도적인 실패에서 종료 코드가 달라야 해.
```

## [Godot 협동 플레이에서 명령과 확정 상태 구분하기](../../skills/zuku-godot-multiplayer/SKILL.md)

Godot에서 협동 플레이의 상태 동기화, RPC 호출 권한, 지연된 입력과 중도 참가·재접속 동작을 설계할 때 사용한다.

```text
$zuku-godot-multiplayer Godot 협동 게임에서 마지막 횃불을 동시에 집을 때 두 사람 모두 획득하는 문제를 고쳐 줘. 뒤늦게 참여한 사람도 같은 보관함을 보도록 시험해 줘.
```

## [Godot 씬의 소유 범위와 생성 순서 정하기](../../skills/zuku-godot-nodes-scenes/SKILL.md)

Godot 노드 트리를 재사용할 씬으로 나누거나 동적 인스턴스 생성, 부모 의존, 장면 전환 뒤 남는 노드를 정리할 때 사용한다.

```text
$zuku-godot-nodes-scenes Godot의 여러 방에 복사해 둔 출입문을 재사용 씬으로 정리해 줘. 목적지만 다르게 설정하고 방을 오가도 이전 문이 남지 않게 해 줘.
```

## [Godot 물리 레이어와 접촉 사건 점검](../../skills/zuku-godot-physics/SKILL.md)

Godot에서 물체가 겹쳐도 감지되지 않거나 벽이 통과되고 접촉 한 번에 여러 판정이 나는 문제를 추적할 때 사용한다.

```text
$zuku-godot-physics Godot 2D에서 두 사람이 동시에 밟으면 열리고 모두 떠나면 닫히는 발판을 만들어 줘. 충돌 모양이 여러 개인 캐릭터도 한 명으로 세어 줘.
```

## [Godot Resource에서 공유할 값 고르기](../../skills/zuku-godot-resources/SKILL.md)

Godot Resource로 아이템 정의와 수치를 관리하거나 한 인스턴스의 변경이 다른 인스턴스까지 번지는 문제를 해결할 때 사용한다.

```text
$zuku-godot-resources Godot에서 같은 아이템 리소스를 쓰는 등불들이 연료를 공유해. 정의와 개체 상태를 분리하고 두 개를 동시에 켰을 때와 저장 복귀 후를 확인해 줘.
```

## [Godot 스프라이트의 색과 투명도를 보존하는 피격 효과](../../skills/zuku-godot-shaders/SKILL.md)

Godot 셰이더에서 2D 피격 강조, 투명 가장자리, 인스턴스별 재질 값과 화면 해상도에 따른 효과 차이를 다룰 때 사용한다.

```text
$zuku-godot-shaders Godot 스프라이트 피격 효과를 만들면 옆 캐릭터도 하얗게 변해. 반투명 가장자리와 노드 색을 유지하면서 맞은 대상만 잠깐 강조해 줘.
```

## [Godot 시그널과 그룹으로 문과 장치 연결하기](../../skills/zuku-godot-signals-groups/SKILL.md)

Godot의 시그널과 그룹으로 장면 간 알림을 연결하거나 반복 등록, 늦은 구독, 제거된 대상 호출을 줄일 때 사용한다.

```text
$zuku-godot-signals-groups Godot 퍼즐 방에서 스위치 세 개를 켜면 열리는 금고를 구현해 줘. 중복 신호와 방 초기화, 저장 뒤 늦게 붙는 장치까지 검증해 줘.
```

## [Godot 타일 좌표와 실제 이동 가능 영역 맞추기](../../skills/zuku-godot-tilemap/SKILL.md)

Godot 타일맵에서 그리드 좌표가 어긋나거나 지형 연결, 타일 충돌과 길찾기 정보가 불일치할 때 사용한다.

```text
$zuku-godot-tilemap Godot 타일맵에서 카메라를 확대하면 다리가 한 칸 옆에 놓여. 음수 좌표와 레이어 이동을 포함해 배치와 충돌, 길찾기를 맞춰 줘.
```

## [Godot Control 메뉴의 크기와 입력 흐름 설계](../../skills/zuku-godot-ui-control/SKILL.md)

Godot Control 기반 메뉴와 HUD에서 컨테이너 배치, 긴 번역, 마우스 가로채기와 키보드·패드 포커스 흐름을 고칠 때 사용한다.

```text
$zuku-godot-ui-control Godot의 정지 메뉴에서 작은 화면은 버튼이 잘리고 패드는 설정 창을 닫으면 포커스를 잃어. 컨테이너와 이동 순서를 같이 정리해 줘.
```
