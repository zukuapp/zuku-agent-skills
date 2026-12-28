# Unity

[전체 목록](../index.md) · [설치 안내](../../README.md)

## [Unity 오브젝트를 재사용해도 초기 상태 보장하기](../../skills/zuku-unity-csharp-scripting/SKILL.md)

Unity C#의 MonoBehaviour에서 초기화 순서, 이벤트 중복과 오브젝트 풀 재사용 시 이전 상태가 남는 문제를 해결한다.

```text
$zuku-unity-csharp-scripting Unity에서 신호탄을 풀링했더니 두 번째 발사체가 중간에 사라져. 활성화 순서와 이전 대여의 만료 콜백을 확인하고 재사용 테스트를 추가해 줘.
```

## [Unity Animator와 이동 제어기의 역할 맞추기](../../skills/zuku-unity-animation/SKILL.md)

Unity Animator의 이동 블렌드, 상태 전환 조건, 루트 모션 중복, 행동이 중단된 뒤 판정이 남는 문제를 조정한다.

```text
$zuku-unity-animation Unity에서 달리며 짐을 집으면 발이 미끄러지고 중간에 맞았을 때 짐이 두 개가 돼. 이동 주체와 Animator 전환, 획득 판정을 정리해 줘.
```

## [Unity 빌드 크기 변화의 원인 찾기](../../skills/zuku-unity-build-size/SKILL.md)

Unity의 배포 파일이 커졌을 때 빌드 보고서와 실제 산출물을 비교하고 중복 리소스, 텍스처·오디오 압축의 영향을 분석한다.

```text
$zuku-unity-build-size 같은 플랫폼의 Unity 빌드 두 개에서 용량이 증가한 원인을 찾아 줘. 배포 크기와 메모리 추정을 분리하고 품질을 유지할 수 있는 후보부터 비교해 줘.
```

## [Unity 빌드 실패가 성공으로 기록되지 않게 하기](../../skills/zuku-unity-build-pipeline/SKILL.md)

Unity 에디터 빌드를 반복 가능한 로컬 또는 자동 빌드 절차로 옮기고 누락된 씬, 잘못된 출력과 실패 상태 전달을 점검한다.

```text
$zuku-unity-build-pipeline Unity 프로젝트의 기존 웹 빌드 과정을 반복 가능하게 정리해 줘. 시작 씬이 빠지면 실패하고 이전 결과물을 성공으로 오인하지 않게 해 줘.
```

## [Unity Input System에서 메뉴 입력이 플레이로 새는 문제 막기](../../skills/zuku-unity-input-system/SKILL.md)

Unity Input System에서 액션 맵 전환, 키 재지정, 패드·키보드 전환과 짧은 버튼 입력 누락을 고칠 때 사용한다.

```text
$zuku-unity-input-system Unity Input System에서 지도를 닫는 패드 버튼이 회피까지 실행해. 액션 맵 전환과 짧은 탭 처리, 재지정 취소를 함께 고쳐 줘.
```

## [Unity NavMesh에서 도착과 경로 실패 구별하기](../../skills/zuku-unity-navmesh/SKILL.md)

Unity NavMeshAgent가 목적지에 도착하지 못하거나 다른 층을 고르고 문이 닫혀도 계속 걷는 길찾기 문제를 진단한다.

```text
$zuku-unity-navmesh Unity에서 배달원이 아래층을 눌러도 위층으로 가고 닫힌 문 앞에서 배송이 완료돼. NavMesh 표본 선택과 도착 판정을 고쳐 줘.
```

## [Unity 물리에서 한 번의 접촉이 한 번의 결과를 만들게 하기](../../skills/zuku-unity-physics/SKILL.md)

Unity의 Rigidbody와 Collider에서 물리 갱신과 렌더링의 역할, 빠른 충돌 누락, 중복 접촉과 밀림을 추적할 때 사용한다.

```text
$zuku-unity-physics Unity에서 빠른 공이 점수판을 통과하거나 이음새에서 득점이 두 번 나와. 투척 충격량과 충돌 방식, 재사용 초기화를 점검해 줘.
```

## [Unity에서 공유할 설정과 한 판의 상태 나누기](../../skills/zuku-unity-scriptableobjects/SKILL.md)

Unity에서 아이템·기술 수치를 ScriptableObject로 공유하거나 플레이 중 값이 다른 개체와 다음 판에 섞이는 문제를 고칠 때 사용한다.

```text
$zuku-unity-scriptableobjects 내 Unity 프로젝트에서 공용 호루라기 에셋을 유지하면서 각 캐릭터의 충전 횟수와 대기 시간을 분리해 줘. 저장 후 재실행 검증도 포함해 줘.
```

## [Unity 타일맵에서 보이는 길과 걸을 수 있는 길 맞추기](../../skills/zuku-unity-tilemap-2d/SKILL.md)

Unity 2D 타일맵의 셀 경계, 벽 충돌, 앞뒤 가림 또는 런타임에 열리는 통로를 구성할 때 사용한다.

```text
$zuku-unity-tilemap-2d 32픽셀 타일로 만든 Unity 동굴에서 문이 사라져도 길이 막혀. 해당 칸의 좌표, 물리 충돌, 동료 경로 갱신 순서를 점검해 줘.
```
