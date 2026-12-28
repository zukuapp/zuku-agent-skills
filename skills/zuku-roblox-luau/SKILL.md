---
name: zuku-roblox-luau
description: Roblox Luau에서 ModuleScript의 공유 상태를 분리하고 서버 스크립트와 로컬 스크립트의 역할을 정할 때 사용한다.
---

# Luau 모듈에서 플레이어별 채집 가방 만들기

## 공유되는 값을 먼저 찾는다

같은 실행 환경에서 모듈을 불러온 여러 스크립트가 같은 테이블을 쓸 수 있다. 가방 용량과 아이템 정의는 공유해도 되지만, 현재 수량과 선택한 칸을 모듈 최상단의 테이블 하나에 섞으면 다른 플레이어의 행동에 영향을 준다.

## 객체와 권한 나누기

서버에서 참여자마다 새 가방을 만들고 플레이어별로 보관한다. 종료하면 연결과 참조를 정리한다. 로컬 스크립트는 화면에 보여 줄 수량과 선택 강조를 담당한다. 양쪽에서 같은 모듈을 읽어도 변경 사항이 저절로 동기화된다고 가정하지 않는다.

```text
newBag(limit) -> {limit = limit, used = 0, items = {}}
add(bag, kind, amount):
    checkKnownKindAndPositiveInteger(kind, amount)
    accepted = min(amount, bag.limit - bag.used)
    bag.items[kind] = (bag.items[kind] or 0) + accepted
    bag.used += accepted
    return accepted
```

월드의 채집물에서도 실제로 수납된 수량만 줄인다. 두 변경 사이에 대기하는 함수가 있으면 동시에 집은 요청이 끼어들 수 있으므로 판정을 한 단계로 묶는다.

## 검증

A의 가방이 9/10일 때 열매 3개 중 1개를 담으면 월드에 2개가 남아야 한다. B의 가방은 그대로여야 한다. 다시 태어날 때 가방을 유지할지 초기화할지 정한 규칙대로 확인한다.

## 바로 쓰는 요청

> $zuku-roblox-luau Roblox Luau에서 채집 가방이 모든 플레이어에게 공유돼. 모듈의 설정과 개별 상태를 나누고 남은 용량만 수납하는 사례를 검증해 줘.
