# Blender 게임 에셋

[전체 목록](../index.md) · [설치 안내](../../README.md)

## [리토폴로지와 UV](../../skills/zuku-blender-retopology-uv/SKILL.md)

Blender에서 조각한 원본 위에 게임용 저해상도 메시를 다시 만들거나 관절이 접힐 때의 찌그러짐과 UV 무늬 늘어짐을 함께 고칠 때 쓴다.

```text
$zuku-blender-retopology-uv 등반 게임의 장갑을 다시 모델링해 줘. 손가락을 쥐어도 손등 표식이 읽히고 좌우에는 서로 다른 기호가 들어가야 해.
```

## [캐릭터 리깅](../../skills/zuku-blender-character-rigging/SKILL.md)

Blender 게임 캐릭터의 변형 뼈대, 관절 축, 스킨 가중치와 발 고정용 역운동학을 만들거나 기존 리그의 비틀림을 진단할 때 쓴다.

```text
$zuku-blender-character-rigging 짐을 든 배달원이 계단을 오를 때 발바닥이 바닥에 남고 무릎이 옆으로 튀지 않도록 다리 리그를 잡아 줘.
```

## [PBR 재질](../../skills/zuku-blender-pbr-materials/SKILL.md)

Blender에서 게임 소품의 금속·도장·고무처럼 서로 다른 표면 반사를 물리 기반 재질로 구성하거나 엔진에서 광택이 달라지는 문제를 분석할 때 쓴다.

```text
$zuku-blender-pbr-materials 손잡이는 고무이고 모서리의 칠이 벗겨진 금속 공구함을 만들어 줘. 낮과 야간 조명에서 구분되는 재질 설정도 알려 줘.
```

## [텍스처 베이킹](../../skills/zuku-blender-texture-baking/SKILL.md)

Blender에서 고해상도 조각의 법선, 주변광 차폐 또는 절차적 표면색을 게임용 메시의 이미지로 구워 옮기고 투영 오류를 고칠 때 쓴다.

```text
$zuku-blender-texture-baking 새긴 무늬가 많은 돌표지판을 가벼운 게임 메시로 옮겨 줘. 글자가 옆면에 겹쳐 찍히는 문제도 함께 해결해 줘.
```

## [하드서피스 모델링](../../skills/zuku-blender-hardsurface-modeling/SKILL.md)

Blender에서 문·기계·도구 같은 단단한 게임 소품을 치수와 가동부에 맞춰 모델링하거나 불리언 절삭 뒤의 면 울렁임을 정리할 때 쓴다.

```text
$zuku-blender-hardsurface-modeling 잠수정 게임에서 쓸 둥근 점검구를 만들어 줘. 잠금 레버가 먼저 돌아가고 문이 밖으로 열리는 구조로 잡아 줘.
```

## [디지털 조각](../../skills/zuku-blender-sculpting/SKILL.md)

Blender에서 게임용 생물·바위·장식물을 조각하면서 큰 덩어리부터 표면 손상까지 형태를 잡고 다음 제작 단계에 넘길 원본을 정리할 때 쓴다.

```text
$zuku-blender-sculpting 동굴 입구에서 잠든 굴착 생물을 조각해 줘. 웅크렸을 때도 앞발과 등딱지가 분명하게 보이면 좋겠어.
```

## [게임 메시 최적화](../../skills/zuku-blender-game-optimization/SKILL.md)

Blender 게임 메시의 세부 단계인 LOD를 설계하거나, 화면에서 차이가 작은 부분의 삼각형·정점·재질 비용을 줄일 때 쓴다.

```text
$zuku-blender-game-optimization 항구에 같은 닻이 수십 개 놓여. 가까이서는 고리 구멍을 유지하면서 멀어지면 단순해지는 모델 두 단계를 만들어 줘.
```

## [게임 모델 내보내기](../../skills/zuku-blender-export-pipelines/SKILL.md)

Blender 게임 모델을 glTF·GLB·FBX 등으로 내보낼 때 단위, 축, 피벗, 재질, 애니메이션 클립이 대상 엔진에 맞게 전달되는지 설정하고 확인한다.

```text
$zuku-blender-export-pipelines 회전 손잡이와 열림 동작이 있는 수문을 GLB로 옮겨 줘. 문 높이 3m와 축 위치가 게임에서도 유지돼야 해.
```

## [3D 에셋 검수](../../skills/zuku-blender-asset-qa/SKILL.md)

Blender로 만든 게임 에셋을 인수하거나 업데이트한 뒤 파일 누락, 형상 손상, 충돌 오류와 이전 판에서 잘되던 동작의 이상을 재현하고 판정할 때 쓴다.

```text
$zuku-blender-asset-qa 새로 받은 성문 묶음을 검수해 줘. 문을 열어도 길이 막히는 문제를 먼저 재현하고 시각 결함과 구별해 줘.
```

## [지오메트리 노드](../../skills/zuku-blender-geometry-nodes/SKILL.md)

Blender 지오메트리 노드로 게임 지형에 소품을 절차적으로 배치하거나 반복 구조를 만들고, 결과를 편집 가능하거나 내보낼 수 있는 형태로 정리할 때 쓴다.

```text
$zuku-blender-geometry-nodes 완만한 언덕에는 버섯을 심고 길과 절벽은 비워 줘. 난수 시드만 바꿔 다른 배치를 시험할 수 있게 해 줘.
```

## [3D 애니메이션](../../skills/zuku-blender-animation/SKILL.md)

Blender에서 게임용 이동·공격·상호작용 애니메이션을 만들고 루프 경계, 발 미끄러짐, 판정 시점과 루트 이동을 조정할 때 쓴다.

```text
$zuku-blender-animation 광부가 곡괭이를 휘두르는 동작을 만들어 줘. 바위에 닿는 시점과 다음 입력을 받을 수 있는 시점을 따로 표시해 줘.
```

## [얼굴 셰이프 키](../../skills/zuku-blender-facial-shapekeys/SKILL.md)

Blender에서 게임 캐릭터의 눈깜박임, 입 모양, 표정용 상대 셰이프 키를 만들거나 여러 표정을 섞을 때의 관통과 좌우 비대칭을 고칠 때 쓴다.

```text
$zuku-blender-facial-shapekeys 안내원이 웃으며 한쪽 눈을 감는 표정을 만들어 줘. 대사 중 입 모양이 섞여도 볼과 눈꺼풀이 겹치지 않아야 해.
```

## [3D 의상](../../skills/zuku-blender-clothing/SKILL.md)

Blender에서 게임 캐릭터의 의상을 몸에 맞추고, 겹쳐 입는 옷이나 교체 장비가 움직일 때 관통하지 않도록 메시와 스킨을 조정할 때 쓴다.

```text
$zuku-blender-clothing 허리 도구 가방과 함께 입는 긴 작업복을 만들어 줘. 쪼그려 앉을 때 앞자락이 허벅지를 뚫는 부분도 손봐 줘.
```

## [헤어 그루밍](../../skills/zuku-blender-hair-grooming/SKILL.md)

Blender에서 게임용 머리카락이나 털의 결을 곡선으로 다듬고 실시간용 덩어리 메시 또는 헤어 카드로 옮길 때 쓴다.

```text
$zuku-blender-hair-grooming 달리는 사막 탐험가의 짧은 곱슬머리를 잡아 줘. 모자를 벗겨도 옆머리 틈으로 두피가 보이지 않게 해 줘.
```

## [모델 텍스처링](../../skills/zuku-blender-texturing/SKILL.md)

Blender 게임 모델의 UV 위에 색·문양·마모·오염을 직접 그리거나 여러 부품의 텍스처 해상도와 이음매를 정리할 때 쓴다.

```text
$zuku-blender-texturing 수리 키트 상자에 개폐 방향을 알리는 문양과 손때를 그려 줘. 멀리서 표식이 먼저 읽히도록 해 줘.
```

## [라이팅과 룩 개발](../../skills/zuku-blender-lighting-lookdev/SKILL.md)

Blender에서 게임 캐릭터나 소품의 색과 재질을 평가할 기준 조명을 만들거나 배경에 묻히는 실루엣과 과한 반사광을 조정할 때 쓴다.

```text
$zuku-blender-lighting-lookdev 상점 장비 미리보기에서 검은 가죽과 짙은 금속이 한 덩어리로 보여. 두 재질이 읽히는 기준 조명을 잡아 줘.
```

## [Blender 렌더](../../skills/zuku-blender-rendering/SKILL.md)

Blender에서 게임 아이콘, 투명 배경 스프라이트, 턴테이블 또는 홍보용 컷을 이미지나 프레임 시퀀스로 출력하고 가장자리와 노이즈를 점검할 때 쓴다.

```text
$zuku-blender-rendering 수집한 광물을 보여 주는 128픽셀 아이콘과 24장 회전 이미지를 만들어 줘. 배경은 투명하고 중심은 움직이지 않아야 해.
```

## [Blender 씬 구성](../../skills/zuku-blender-scene-setup/SKILL.md)

Blender 게임 제작 파일을 시작하거나 여러 사람이 만든 파일을 합칠 때 길이 단위, 좌표 원점, 카메라, 컬렉션과 참조 자산의 기준을 맞춘다.

```text
$zuku-blender-scene-setup 여러 사람이 만드는 온실 탐험 게임의 기본 장면을 잡아 줘. 복도와 식물 파일을 합쳐도 크기와 바닥 높이가 맞게 해 줘.
```

## [환경 모듈 세트](../../skills/zuku-blender-environment-kits/SKILL.md)

Blender에서 길·벽·계단·방을 반복 조립하는 게임 환경 모듈 세트를 설계하거나 접합 틈과 충돌 경계, 반복 무늬를 고칠 때 쓴다.

```text
$zuku-blender-environment-kits 같은 벽과 모서리로 ㄱ자 복도와 작은 안뜰을 조립할 수 있는 석조 모듈을 설계해 줘. 문 앞은 이동을 방해하지 않아야 해.
```

## [스타일라이즈드 렌더](../../skills/zuku-blender-stylized-npr/SKILL.md)

Blender에서 게임용 셀 셰이딩, 단계형 명암, 외곽선 같은 비사실적 표현을 설계하고 플레이 카메라에서 선과 그림자의 흔들림을 줄일 때 쓴다.

```text
$zuku-blender-stylized-npr 종이로 접은 듯한 비행정에 세 단계 명암을 넣어 줘. 멀리서도 날개 방향은 보이고 좁은 창문은 선에 묻히지 않게 해 줘.
```

## [Blender 시뮬레이션](../../skills/zuku-blender-simulation/SKILL.md)

Blender에서 게임용 천·강체·파편 움직임을 물리 시뮬레이션으로 만들고 결과를 캐시한 뒤 키프레임이나 메시 시퀀스로 전달할 때 쓴다.

```text
$zuku-blender-simulation 수레가 멈출 때 상자가 쏟아지는 연출을 만들어 줘. 매번 같은 순간에 떨어지고 재시작하면 제자리로 돌아와야 해.
```

## [시간대 조명](../../skills/zuku-blender-time-of-day/SKILL.md)

Blender 게임 환경의 새벽·낮·저녁·밤 조명 상태를 설계하거나 시간 변화 중 그림자, 노출과 길찾기 표식이 갑자기 달라지는 문제를 고칠 때 쓴다.

```text
$zuku-blender-time-of-day 12분마다 하루가 바뀌는 등대 마을의 조명을 잡아 줘. 해 질 무렵에도 부두에서 계단을 찾을 수 있어야 해.
```

## [3D 날씨 효과](../../skills/zuku-blender-weather-fx/SKILL.md)

Blender 게임 장면에서 비·눈·안개·바람 효과를 조합해 기상 변화를 만들거나 실내 누수, 반복 무늬와 목표물 가림을 줄일 때 쓴다.

```text
$zuku-blender-weather-fx 산길에 눈보라가 몰려왔다 잦아들게 해 줘. 오두막 안에는 눈이 내리지 않고 길가 표식은 계속 보여야 해.
```

## [Blender 일괄 처리](../../skills/zuku-blender-pipeline-automation/SKILL.md)

Blender 게임 에셋 여러 개의 검사·이름 정리·변환·내보내기를 반복 실행할 수 있게 설계하고 누락, 중복 출력과 부분 실패를 관리할 때 쓴다.

```text
$zuku-blender-pipeline-automation 장비 모델 40개를 일괄 변환하는 절차를 만들어 줘. 같은 이름의 파일을 먼저 찾고 실패한 항목만 다시 처리할 수 있게 해 줘.
```

## [Blender 애드온](../../skills/zuku-blender-addon-development/SKILL.md)

Blender에서 반복하는 게임용 충돌체 생성이나 피벗 검사를 애드온으로 만들거나 애드온 등록과 실행 취소 오류를 고칠 때 쓴다.

```text
$zuku-blender-addon-development 선택한 게임 소품에 상자 충돌체를 붙이는 Blender 애드온을 설계해 줘. 중복 생성은 막고 한 번에 취소할 수 있게 해 줘.
```

## [Blender 영상 편집](../../skills/zuku-blender-video-editing/SKILL.md)

Blender 비디오 시퀀서에서 게임 플레이 캡처와 렌더 시퀀스를 편집해 짧은 소개 영상이나 동작 비교 영상을 만들고 프레임과 자막을 검수할 때 쓴다.

```text
$zuku-blender-video-editing 퍼즐 다리가 작동하는 플레이 캡처로 12초 소개 영상을 편집해 줘. 소리를 끈 상태에서도 해법과 결과를 이해할 수 있게 해 줘.
```

## [3D 제작 공정](../../skills/zuku-blender-workflow-recipes/SKILL.md)

Blender로 게임 자산을 처음부터 납품까지 제작할 때 소품·캐릭터·환경의 공정 순서, 단계별 산출물과 수정 시 다시 해야 할 범위를 정한다.

```text
$zuku-blender-workflow-recipes 협동 퍼즐 게임의 수문과 조작 캐릭터를 제작할 순서를 짜 줘. 축 위치가 바뀌었을 때 무엇을 다시 검사해야 하는지도 알려 줘.
```

## [Blender 작업 선택](../../skills/zuku-blender-core/SKILL.md)

게임 제작에 Blender를 쓰고 싶지만 어떤 작업이 필요한지 불분명하거나 모델·애니메이션·내보내기 중 어디서 문제가 생겼는지 먼저 좁힐 때 쓴다.

```text
$zuku-blender-core Blender에서 만든 배낭이 게임에 넣으면 눕고 어두워져. 모델을 새로 만들기 전에 각각 어디부터 확인해야 할지 정리해 줘.
```
