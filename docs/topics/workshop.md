# 첫 판부터 완성본까지

[전체 목록](../index.md) · [설치 안내](../../README.md)

## [한 파일로 완성하는 첫 게임](../../skills/zuku-workshop-first-round/SKILL.md)

처음 만드는 작은 게임을 인터넷 없이 열고, 한 판을 시작해 성공하거나 실패한 뒤 다시 플레이하고 싶을 때 사용한다.

```text
$zuku-workshop-first-round 화분에 물을 주는 작은 게임을 한 파일로 만들어 줘. 인터넷이 없는 교실에서도 방향키와 화면 화살표로 놀 수 있게 해 줘.
```

## [받은 자료 묶음을 열기 전 확인할 것](../../skills/zuku-workshop-inspect-asset-pack/SKILL.md)

게임 제작용 색상표, 지도, 그림 설정을 묶음으로 주고받을 때 빠진 파일이나 중복 이름을 찾아 기존 작업을 보호한다.

```text
$zuku-workshop-inspect-asset-pack 동아리에서 받은 지도와 그림 묶음을 살펴봐 줘. 이름이 같은 내 그림을 보존하고 누락된 연결을 목록으로 알려 줘.
```

## [걷는 캐릭터의 발바닥을 고정하기](../../skills/zuku-workshop-anchor-animation/SKILL.md)

여러 동작을 한 장에 모은 스프라이트 아틀라스에서 재생할 때 캐릭터가 들썩이거나 좌우로 흔들릴 때 사용한다.

```text
$zuku-workshop-anchor-animation 여백을 잘라 모은 고양이 그림으로 걷기 애니메이션을 만들었어. 꼬리만 움직이는 순간에도 발이 흔들리는 원인을 찾아 줘.
```

## [그림을 바꿔도 통행 규칙이 남는 지도](../../skills/zuku-workshop-tile-collision-map/SKILL.md)

격자 지도에서 꽃을 그린 뒤 길이 막히거나 불러온 타일의 위치가 한 칸씩 어긋날 때 사용한다.

```text
$zuku-workshop-tile-collision-map 연못에 다리를 그렸는데 여전히 물로 판정돼. 배경을 그대로 두고 통행 지도와 좌표를 확인해 줘.
```

## [장면에 넣기 전 3D 모델의 무게 재기](../../skills/zuku-workshop-inspect-gltf/SKILL.md)

glTF 모델을 가져올 때 원본은 작은데 장면이 느리거나 그림과 재질이 빠지는 문제를 점검할 때 사용한다.

```text
$zuku-workshop-inspect-gltf 직접 만든 가로등 모델을 시장에 여러 개 놓으려고 해. glTF 파일 한 개의 면 수와 스무 개 배치했을 때 예상되는 양, 누락된 그림을 확인해 줘.
```

## [무대에서 한 물체만 움직이기](../../skills/zuku-workshop-bind-stage-coordinates/SKILL.md)

무대 그림의 가로·세로 위치를 변수에 연결하거나 상자 하나를 옮길 때 바닥까지 따라오는 문제를 해결할 때 사용한다.

```text
$zuku-workshop-bind-stage-coordinates 연극 무대의 달 모양 소품을 방향키로 옮기고 싶어. 달만 움직이고 커튼과 바닥은 고정되게 좌표를 연결해 줘.
```

## [가지고 있는 그림을 게임 소품으로 쓰기](../../skills/zuku-workshop-reuse-project-art/SKILL.md)

직접 그렸거나 사용이 허용된 그림을 게임에 넣고, 같은 이름의 기존 파일을 지키며 내보내기 후에도 표시하려 할 때 사용한다.

```text
$zuku-workshop-reuse-project-art 내가 그린 솔방울 그림을 줍는 물건으로 추가해 줘. 예전 솔방울은 메뉴에 그대로 두고 새 그림의 투명한 테두리는 판정에서 빼 줘.
```

## [게임 화면과 메뉴가 같은 상태를 보도록 만들기](../../skills/zuku-workshop-canvas-menus/SKILL.md)

캔버스 게임에서 시작, 일시 정지, 결과 메뉴를 그리면서 포인터와 키보드 조작 및 읽기 안내를 함께 맞출 때 사용한다.

```text
$zuku-workshop-canvas-menus 미로 게임에서 정지 메뉴를 열면 캐릭터까지 움직여. 정지와 계속하기를 터치와 키보드로 쓸 수 있게 만들고 선택한 항목도 읽어 줘.
```

## [내보낸 게임에 빠진 파일 찾기](../../skills/zuku-workshop-check-offline-export/SKILL.md)

편집기에서는 잘 되지만 내보낸 게임을 새 환경에서 열면 첫 화면이 비거나 다음 장면에서 멈출 때 사용한다.

```text
$zuku-workshop-check-offline-export 편집기에서 열리는 보너스 방이 내보낸 사본에서는 하얗게 보여. 첫 장면 이후에 필요한 파일까지 추적해서 빠진 연결을 찾아 줘.
```

## [기존 게임에서 규칙 하나만 바꾸기](../../skills/zuku-workshop-edit-one-rule/SKILL.md)

이미 만든 게임에 작은 수정을 하면서 입력 방식, 진행 기록, 그림과 사용자가 지켜 달라고 한 동작을 보존해야 할 때 사용한다.

```text
$zuku-workshop-edit-one-rule 힌트를 한 판에 한 번 더 쓰게 해 줘. 지금 쓰는 H 키와 힌트당 감점은 유지하고, 저장해 둔 판에서도 남은 횟수를 확인해 줘.
```
