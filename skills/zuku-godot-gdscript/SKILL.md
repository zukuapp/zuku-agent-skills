---
name: zuku-godot-gdscript
description: "Godot의 GDScript로 씬 동작을 작성하거나 노드 초기화 순서, 타입 누락과 중복 실행으로 생기는 오류를 줄일 때 사용한다."
---

# GDScript로 상호작용 상태를 한곳에서 관리하기

프로젝트가 사용하는 Godot 버전과 시작 씬을 확인한다. 문제를 일으키는 노드의 부모, 자식, 연결된 시그널을 트리에서 찾는다. 아래 코드는 Godot 4에서 한 번만 열리는 보급함을 예로 든다.

## 상태 변경과 표시 분리

씬에서 조정할 수량은 내보낸 속성으로, 실행 중 바뀌는 개봉 여부는 인스턴스 변수로 둔다. 자식 노드 참조는 트리 구성이 끝난 뒤 가져온다. 상호작용을 요청하는 여러 경로는 한 메서드에 모은다.

```gdscript
extends Node2D

signal opened(amount: int)
@export_range(1, 20) var amount: int = 3
@onready var lid: Node2D = $Lid
var is_open := false

func try_open() -> bool:
    if is_open:
        return false
    is_open = true
    lid.visible = false
    opened.emit(amount)
    return true
```

이 예시는 수신 측이 항상 보상을 받을 수 있다는 가정이다. 가방 한도가 있다면 지급 가능 여부와 수량 변경을 먼저 한 작업으로 확정한 뒤 개봉을 알린다. 저장본을 읽을 때는 뚜껑 표시만 갱신해 보상을 다시 보내지 않는다.

## 검증

같은 씬에서 보급함 두 개를 만들고 첫 상자에 두 번 요청한다. 반환값은 참과 거짓, 알림은 한 번이고 둘째 상자는 닫혀 있어야 한다. 편집기의 경로 변경으로 `Lid`를 찾지 못하면 노드 경로부터 고친다.

## 요청 예시

> $zuku-godot-gdscript Godot 4에서 보급함에 가까이 가서 열기 키를 누르면 한 번만 보상이 나오게 해 줘. 저장 후 돌아왔을 때 수량도 확인해 줘.
