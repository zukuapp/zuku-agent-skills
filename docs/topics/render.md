# 화면 표현과 렌더링

[전체 목록](../index.md) · [설치 안내](../../README.md)

## [3D 물체가 문을 지나갈 수 있게 맞추기](../../skills/zuku-render-fit-models/SKILL.md)

가져온 3D 모델의 크기와 진행 방향이 장면에 맞지 않거나 돌릴 때 중심에서 벗어나는 경우에 사용한다.

```text
$zuku-render-fit-models 내가 만든 손수레가 헛간 문을 못 지나가. 문과 수레의 실제 폭을 재고 충돌 상자와 회전 중심까지 맞춰 줘.
```

## [멀리서도 알아볼 수 있는 표지물](../../skills/zuku-render-distance-detail/SKILL.md)

멀리 있는 3D 모델의 세부를 줄여 그리거나 거리에 따라 물체의 모습이 튀는 현상을 고칠 때 사용한다.

```text
$zuku-render-distance-detail 들판 저편에 보이는 풍차는 길 안내에 중요해. 멀어지면 창문은 생략하되 날개가 사라지거나 깜빡이지 않게 해 줘.
```

## [모퉁이에서도 주인공을 놓치지 않는 카메라](../../skills/zuku-render-follow-through-corners/SKILL.md)

3인칭 게임의 카메라가 벽을 통과하거나 좁은 길에서 갑자기 당겨졌다 멀어지는 현상을 고칠 때 사용한다.

```text
$zuku-render-follow-through-corners 탐험 게임의 주인공이 골목에서 돌면 카메라가 벽 안으로 들어가. 좁은 곳은 바로 당기고 넓어진 뒤 천천히 돌아오게 해 줘.
```

## [빛을 받을 때 검게 갈라지는 지면 고치기](../../skills/zuku-render-repair-surface-normals/SKILL.md)

직접 만든 3D 지형에 삼각형 모양의 검은 얼룩이 생기거나 특정 각도에서 면이 사라질 때 사용한다.

```text
$zuku-render-repair-surface-normals 높이 지도로 만든 언덕에 어두운 삼각형이 보여. 면의 순서와 노멀을 확인하고 계단 모서리는 또렷하게 남겨 줘.
```

## [새 금속과 녹슨 부분, 젖은 돌 표현하기](../../skills/zuku-render-weathered-surfaces/SKILL.md)

3D 장면의 금속이 회색 플라스틱처럼 보이거나 물에 젖은 바닥이 거울 같은 금속으로 보일 때 사용한다.

```text
$zuku-render-weathered-surfaces 항구의 난간은 구리빛이 나고 오래된 부분에는 녹청이 보이게 해 줘. 젖은 바닥은 금속처럼 보이지 않게 조정해 줘.
```

## [셰이더를 바꾼 뒤 화면이 비었을 때](../../skills/zuku-render-debug-webgl-shaders/SKILL.md)

WebGL 2 게임에서 직접 만든 물결, 지형 색, 조명 셰이더가 표시되지 않을 때 오류가 나는 단계를 찾는다.

```text
$zuku-render-debug-webgl-shaders 만든 호수 셰이더를 입히니 화면이 까매졌어. 단색부터 좌표와 물결까지 켜 보면서 어느 단계에서 문제가 생기는지 찾아 줘.
```

## [열린 문 너머의 방만 더 그리기](../../skills/zuku-render-draw-visible-rooms/SKILL.md)

방이 많은 3D 미로에서 보이지 않는 공간까지 그려 느리거나 문턱에서 보물과 적이 갑자기 사라질 때 사용한다.

```text
$zuku-render-draw-visible-rooms 세 방이 둥글게 이어진 지하 광산이야. 문 뒤가 보일 때만 멀리 있는 방을 그리되 광차 이동은 계속되게 해 줘.
```

## [평균 속도에 가려진 끊김 찾기](../../skills/zuku-render-measure-frame-time/SKILL.md)

휴대폰에서 게임이 간헐적으로 멈칫하거나 화면 해상도와 효과 품질 중 무엇을 줄일지 정할 때 사용한다.

```text
$zuku-render-measure-frame-time 휴대폰에서 꽃잎이 날릴 때마다 게임이 끊겨. 느린 순간을 재서 그림자와 꽃잎 중 어느 쪽을 줄일지 알려 줘. 캐릭터 속도는 유지해 줘.
```

## [화면을 돌려도 제자리에 맞는 터치](../../skills/zuku-render-align-rotated-touch/SKILL.md)

휴대폰을 돌리거나 게임 영역의 크기가 바뀐 후 보이는 버튼과 실제 터치 위치가 어긋날 때 사용한다.

```text
$zuku-render-align-rotated-touch 게임을 가로로 돌리면 발사 버튼 옆을 눌러야 발사돼. 검은 여백은 입력에서 빼고 회전 뒤에도 점수는 남겨 줘.
```

## [처음 여는 순간부터 두 번째 판까지 검수하기](../../skills/zuku-render-test-second-round/SKILL.md)

완성한 게임을 다른 사람에게 보여 주기 전에 첫 조작, 실패와 성공, 재시작, 저장 복원을 실제 플레이로 점검할 때 사용한다.

```text
$zuku-render-test-second-round 만든 장애물 달리기 게임을 친구에게 보여 주기 전에 두 판 플레이해 줘. 첫 판은 일부러 실패하고 키보드와 터치에서 각각 다시 시작이 되는지 결과를 적어 줘.
```
