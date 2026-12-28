---
name: zuku-godot-2d-movement
description: "Godot 4의 CharacterBody2D로 횡스크롤 이동, 점프, 착지와 벽 충돌을 구현하거나 이동 속도 오류를 추적할 때 사용한다."
---

# CharacterBody2D에서 속도와 변위 구분하기

아래쪽이 양수인 2D 장면을 기준으로 입력 맵의 좌우와 점프 행동, 캐릭터 충돌 모양, 바닥과 만나는 충돌 마스크를 확인한다. 탑다운 이동이라면 중력과 바닥 점프는 제외한다.

## 가속을 주는 이동 예시

```gdscript
extends CharacterBody2D

func _physics_process(delta: float) -> void:
    var axis := Input.get_axis("walk_left", "walk_right")
    velocity.x = move_toward(velocity.x, axis * 220.0, 1100.0 * delta)
    if not is_on_floor():
        velocity.y += 1200.0 * delta
    elif Input.is_action_just_pressed("jump"):
        velocity.y = -420.0
    move_and_slide()
```

`velocity`는 초당 픽셀이다. 중력과 가속도에만 시간 간격을 곱하고 이동 함수에는 이미 계산한 속도를 맡긴다. 평지에서 0부터 최고 속력까지 약 0.2초가 걸린다. 이동 전의 바닥 상태는 직전 이동 결과이므로 방금 착지한 효과는 이동 전후 값을 비교해 한 번만 처리한다.

## 검증

좌우를 함께 눌렀을 때 정지하는지, 벽을 밀다가 놓아도 가속이 남지 않는지 확인한다. 평지, 완만한 비탈, 천장이 낮은 구역에서 각각 한 번씩 점프한다. 같은 물리 주기로 렌더링 빈도만 바꿔 1초 뒤 위치와 최고점을 비교한다.

## 요청 예시

> $zuku-godot-2d-movement Godot 4 횡스크롤 캐릭터가 벽에 붙고 기기마다 속도가 달라져. 가속, 점프, 바닥 판정을 이 예제와 비교해 원인을 찾아 줘.
