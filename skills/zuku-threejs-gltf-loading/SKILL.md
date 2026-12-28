---
name: zuku-threejs-gltf-loading
description: Three.js에서 glTF·GLB 모델의 의존 파일, 축척, 애니메이션 또는 비동기 교체 실패를 처리할 때 사용한다.
---

# glTF 모델을 바꿔도 장면이 비지 않게 불러오기

## 불러오기 전에 기록할 것

파일 형식, 외부 버퍼·텍스처 경로, 필요한 압축 확장, 크기 제한, 사용 가능한 애니메이션 이름을 확인한다. 단일 GLB여도 외부 참조가 남을 수 있다. 사용자가 제공한 파일은 허용된 자산 범위 안에서만 해석하고 지원하지 않는 디코더가 필요하면 그 항목을 알려 준다.

## 교체 순서

기존 모델을 유지한 채 새 모델을 준비한다. 늦게 완료된 요청이 사용자가 마지막으로 고른 모델을 덮어쓰지 않게 요청 번호를 둔다.

```text
ticket = nextSelection()
candidate = await loadApprovedAsset(selection)
if ticket != currentSelection:
    releaseOwned(candidate)
    return
validateBoundsAndClips(candidate)
attachThenRetirePrevious(candidate)
```

모델의 월드 행렬을 갱신해 경계 상자의 최저점과 높이를 구한다. 현재 높이 2.4인 캐릭터를 1.8에 맞춘다면 외부 그룹에 0.75배를 적용한다. 스킨 본의 비율은 건드리지 않고 다시 계산한 최저점을 바닥에 놓는다. 이전 애니메이션 믹서는 중단하고 다른 모델이 공유 중인 재질과 텍스처는 보존한다.

## 실패 검증

A 선택 직후 B를 선택하고 A가 뒤늦게 도착하는 순서를 재현한다. B만 보여야 한다. 손상된 모델과 텍스처 누락은 각각 구분해 표시하고, 이전 모델을 보존한 채 다시 선택할 수 있어야 한다. 정지 포즈와 달리기 중 발 위치도 비교한다.

## 바로 쓰는 요청

> $zuku-threejs-gltf-loading Three.js 캐릭터 선택에서 GLB를 빠르게 바꾸면 이전 캐릭터가 다시 보여. 마지막 선택 유지, 발 위치, 로딩 실패 시 복구까지 설계해 줘.
