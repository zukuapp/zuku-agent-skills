---
name: zuku-love2d-core
description: LÖVE와 Lua로 만든 2D 게임에서 가변 프레임 이동, 충돌 갱신, 키 입력과 화면 배율을 안정화할 때 사용한다.
---

# LÖVE에서 느린 프레임에도 점프를 한 번만 처리하기

## 입력을 받아 두고 물리 단계에서 소비한다

`love.keypressed`에서 점프 요청을 걸고, 이동처럼 계속 누르는 조작은 매 갱신에 읽는다. 키 반복 이벤트를 새 점프로 처리하지 않는다. `love.draw`에는 현재 위치를 그리는 일만 둔다.

## 고정 간격 예시

다음은 초 단위로 시간을 받는 단일 플레이 예다. 한 번에 감당할 물리 계산 수를 정해 창 복귀 직후 긴 정지를 피한다.

```text
step = 1 / 120
carry = min(carry + dt, 8 * step)
while carry >= step:
    previous = copyPosition(player)
    simulate(step, heldDirection, takeJumpOnce())
    carry -= step
drawPosition = lerp(previous, player.position, carry / step)
```

첫 프레임에는 이전 위치도 시작 위치로 채운다. 한 번도 갱신하지 못한 프레임에서는 요청을 보존한다. 예시의 상한은 밀린 게임 시간을 일부 버린다. 실제 경과 시간이 중요한 게임에서는 경기 시계와 물리 시간을 구분한다.

## 검증

초당 240픽셀의 캐릭터는 한 물리 단계에 2픽셀 이동한다. 30Hz와 120Hz로 화면을 그려도 120단계를 마쳤을 때 이동 거리가 같은지 비교한다. 창 포커스를 잃었을 때 눌림 상태를 정리하고, 복귀 후 누르지 않은 점프가 발생하지 않는지 본다.

## 바로 쓰는 요청

> $zuku-love2d-core LÖVE 게임에서 창을 옮긴 뒤 캐릭터가 벽을 통과해. 고정 간격 갱신과 점프 입력 소비 구조를 제안하고 시간 상한의 영향도 알려 줘.
