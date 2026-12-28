# Roblox

[전체 목록](../index.md) · [설치 안내](../../README.md)

## [Luau 모듈에서 플레이어별 채집 가방 만들기](../../skills/zuku-roblox-luau/SKILL.md)

Roblox Luau에서 ModuleScript의 공유 상태를 분리하고 서버 스크립트와 로컬 스크립트의 역할을 정할 때 사용한다.

```text
$zuku-roblox-luau Roblox Luau에서 채집 가방이 모든 플레이어에게 공유돼. 모듈의 설정과 개별 상태를 나누고 남은 용량만 수납하는 사례를 검증해 줘.
```

## [Roblox 캐릭터가 바뀔 때 장비와 상태 이어 주기](../../skills/zuku-roblox-characters/SKILL.md)

Roblox 캐릭터가 다시 태어날 때 장비가 사라지거나 이전 캐릭터의 이동·애니메이션·피해 이벤트가 남는 문제를 다룬다.

```text
$zuku-roblox-characters Roblox에서 부활 직후 이전 캐릭터의 달리기 효과가 겹쳐. 장비 선택은 유지하면서 캐릭터별 연결과 애니메이션을 정리해 줘.
```

## [저장 실패를 새 게임으로 착각하지 않게 만들기](../../skills/zuku-roblox-datastores/SKILL.md)

Roblox DataStore에 저장하는 진행도가 덮어써지거나 불러오기 실패 뒤 초기화될 때 버전 관리와 중복 방지 절차를 설계한다.

```text
$zuku-roblox-datastores Roblox 도감에서 저장 오류가 난 뒤 빈 기록으로 덮어쓰는 문제를 막아 줘. 읽기 실패와 신규 플레이어를 구분하고 두 세션의 발견 목록을 합쳐 줘.
```

## [Roblox 협동 레버를 여러 플레이어가 함께 조작하기](../../skills/zuku-roblox-networking/SKILL.md)

Roblox 멀티플레이에서 RemoteEvent 요청, 서버 판정과 클라이언트 표시가 어긋나거나 같은 상호작용이 두 번 반영될 때 사용한다.

```text
$zuku-roblox-networking Roblox 협동 레버가 지연 때문에 두 번 뒤집혀. RemoteEvent 요청 형식, 서버 판정, 늦게 입장한 플레이어의 상태 복원을 설계해 줘.
```

## [Roblox 화물 승강기의 떨림 줄이기](../../skills/zuku-roblox-physics/SKILL.md)

Roblox에서 움직이는 발판, 운반 물체와 연결 부품이 흔들릴 때 물리 조립체, 제약 조건, 충돌과 소유권을 점검한다.

```text
$zuku-roblox-physics Roblox 화물 승강기가 사람이 올라서면 흔들려. 부품 연결, 이동축, 힘과 소유권을 차례로 확인하고 시험할 하중별 조건을 써 줘.
```

## [수집 게임의 첫 강화가 실제로 시간을 줄이는지 계산하기](../../skills/zuku-roblox-simulator-economy/SKILL.md)

Roblox 수집·가공·판매형 시뮬레이터에서 반복 시간, 첫 강화 비용과 병목을 계산해 성장 곡선을 조정할 때 사용한다.

```text
$zuku-roblox-simulator-economy 조개 수집 시뮬레이터에서 첫 강화가 느리게 느껴져. 판매 횟수와 잔액을 1분 단위로 비교하고 가방 확장과 속도 강화 중 무엇이 유리한지 계산해 줘.
```

## [Roblox Studio에서 협동 퍼즐을 재현하는 작업 순서](../../skills/zuku-roblox-studio-workflow/SKILL.md)

Roblox Studio에서 테스트 장소와 실제 장소를 구분하고 여러 플레이어로 변경 사항을 재현하거나 팀에 넘길 때 사용한다.

```text
$zuku-roblox-studio-workflow Roblox Studio에서 두 사람이 밟으면 열리는 문을 확인하고 싶어. 실제 장소를 건드리지 않고 퇴장·재입장까지 재현할 순서를 정리해 줘.
```

## [Roblox 인벤토리를 터치와 패드로 조작하기](../../skills/zuku-roblox-ui/SKILL.md)

Roblox ScreenGui에서 모바일과 데스크톱의 잘림, 패드 포커스, 반복 클릭과 인벤토리 상태 표시를 다룰 때 사용한다.

```text
$zuku-roblox-ui Roblox 가방 UI가 휴대폰에서 마지막 줄이 잘려. 폭에 맞춰 열을 계산하고 패드 선택 복귀와 사용 실패 상태도 처리해 줘.
```
