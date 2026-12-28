<!-- BEGIN ZUKU OFFICIAL BRAND -->
<!-- markdownlint-disable MD033 MD041 -->
<p align="center">
  <a href="https://zuku.kr/">
    <picture>
      <source media="(prefers-color-scheme: dark)"
        srcset="docs/branding/zuku-logo-dark.png">
      <img src="docs/branding/zuku-logo-light.png"
        alt="ZUKU" width="320">
    </picture>
  </a>
</p>
<p align="center">ZUKU - 내가 불러 일으키는 새로운 창작.</p>
<!-- markdownlint-enable MD033 MD041 -->
<!-- END ZUKU OFFICIAL BRAND -->

<!-- markdownlint-disable MD013 MD033 -->
<p align="center">
  <a href="https://zuku.kr/w/updates"><img alt="ZUKU engine: Shizuku III" src="https://img.shields.io/badge/ZUKU-Shizuku%20III-00BCF2"></a>
  <img alt="CoreEngine XP" src="https://img.shields.io/badge/CoreEngine-XP-EC008C">
  <a href="CHANGELOG.md"><img alt="Version v27.26122802" src="https://img.shields.io/badge/version-v27.26122802-FFD600"></a>
</p>
<p align="center">
  <a href="https://zuku.kr/">ZUKU</a> ·
  <a href="https://docs.zuzunza.com/en/">Developer docs</a> ·
  <a href="https://zuku.kr/w/updates">Updates</a> ·
  <a href="https://github.com/zukuapp/.github/blob/main/docs/repository-map.en.md">Repositories</a>
</p>
<!-- markdownlint-enable MD013 MD033 -->

# ZUKU 게임 제작 스킬

만들고 싶은 게임을 고르고, 예시 요청을 복사해 시작하세요. **380개 스킬**을 **22개 주제**로 나눴습니다. 설치 없이도 각 문서에서 작업 순서와 검증 방법을 볼 수 있어요.

**[전체 스킬 찾아보기](docs/index.md)** · [압축 파일](https://github.com/zukuapp/zuku-agent-skills/releases/latest) · [ZUKU 플러그인](https://github.com/zukuapp/zuku-game-maker) · [자료 출처](docs/credits.md)

| 하고 싶은 일 | 여기서 시작하세요 |
| --- | --- |
| 첫 게임을 만들고 끝까지 플레이하기 | [한 판 설계](skills/zuku-game-development/SKILL.md) · [제작 순서](docs/topics/workshop.md) · [장르 33개](docs/topics/craft.md) |
| 캐릭터가 발판을 그냥 통과하는 문제 고치기 | [블록 코딩 26개](docs/topics/block.md) · [점프 거리 측정](skills/zuku-play-measure-jumps/SKILL.md) |
| RPG의 장비와 성장을 저장하기 | [인벤토리 검사](skills/zuku-play-protect-inventory/SKILL.md) · [저장과 데이터](docs/topics/systems.md) |
| 3D 게임의 동작과 조명 살리기 | [Blender](docs/topics/blender.md) · [재질과 공간](docs/topics/world.md) · [카메라와 최적화](docs/topics/camera.md) |
| 게임 만들기부터 파일 검사까지 | [ZUKU CLI](skills/zuku-cli/SKILL.md) · [로컬 AIST와 내보내기](skills/zuku-cli/references/commands.md) |
| 내 게임을 ZUKU에 올리기 | [포장과 게시](skills/zuku-zwf/SKILL.md) · [입력과 접근성](docs/topics/publish.md) |

### 한 번 써 보기

```text
$zuku-play-measure-jumps 도토리를 배달하는 다람쥐가 첫 발판에 못 닿아.
먼저 지금 속도에서 점프 거리를 재고, 첫 세 발판만 맞춰 줘.
수정 전후 수치와 터치로 직접 확인한 구간을 구분해 줘.
```

스킬을 읽을 수 없는 서비스에서는 위 문장 앞의 스킬 이름을 빼고, 연결된 문서와 함께 요청하세요. 개인 파일이나 토큰은 예시에 넣지 마세요.

### 필요한 것만 설치하기

[최신 묶음](https://github.com/zukuapp/zuku-agent-skills/releases/latest)을 풀고 `README.md`가 있는 폴더에서 실행하세요. 도구에는 Python 3.10 이상이 필요합니다. Windows에서는 `python3` 대신 `py -3`을 쓸 수 있어요.

```sh
python3 scripts/catalog.py install zuku-cli --dest "~/.codex/skills"
python3 scripts/catalog.py sets
python3 scripts/catalog.py search 점프
python3 scripts/catalog.py search --topic block
python3 scripts/catalog.py show zuku-play-measure-jumps
python3 scripts/catalog.py install --set first --dest "~/.codex/skills"
python3 scripts/catalog.py install zuku-play-measure-jumps --dest "~/.codex/skills"
```

- 묶음 이름은 `first`, `rpg`, `3d`, `block`, `publish`입니다. `sets`로 구성을 먼저 확인하세요. 묶음 사이에 공통 스킬이 있을 수 있어요.
- 검색과 설치는 인터넷을 쓰지 않습니다. 같은 이름의 폴더가 하나라도 있으면 복사를 시작하지 않아요. 기존 폴더를 직접 확인하고 새로 필요한 이름만 골라 주세요. 제거할 때는 설치한 폴더만 별도로 옮기고 에이전트를 다시 여세요.
- 수동 설치는 원하는 `skills/이름` 폴더 전체를 복사하면 됩니다. 문서와 함께 제공되는 자료와 도구도 보존하세요.
- 스킬은 절차와 검사 방법을 알려줍니다. 엔진, 에셋, 유료 서비스 이용권과 계정은 각자 준비합니다. 계정 연결과 업로드는 사용자가 선택한 때만 진행합니다.
- `zuku-cli`는 Python 3.10 이상과 Node.js 22.15 이상이 필요합니다. 처음에만 공식 CLI를 내려받습니다.
- `zuku-cli`와 `zuku-zwf`는 [ZUKU 플러그인 1.3.1](https://github.com/zukuapp/zuku-game-maker/releases/tag/v1.3.1)에도 들어 있어요. 이미 이 플러그인을 설치했다면 해당 스킬을 중복 설치할 필요가 없습니다.

## ZUKU API and game skills

## Overview

[ZUKU CLI](skills/zuku-cli/SKILL.md) covers local development, AIST, game packaging, device approval and optional publishing. Its setup command downloads and verifies the official CLI. Use Python 3.10+ and Node.js 22.15+.

Browse [380 Agent Skills by topic](docs/index.md) or search with `python3 scripts/catalog.py search --topic godot`. The new walkthroughs and example prompts are in Korean. The following three integration guides are in English.

| Skill | Use |
| --- | --- |
| [zuku-public-api](skills/zuku-public-api/SKILL.md) | Public v1 content reads, response/error handling, package manifests, content-scoped Cloud contracts |
| [zuku-game-integration](skills/zuku-game-integration/SKILL.md) | Ren'Py, Phaser, PixiJS, Godot and Ruffle exports, relative assets, sandbox playback, package versus publication evidence |
| [zuku-game-accessibility](skills/zuku-game-accessibility/SKILL.md) | Responsive presentation, readable text, keyboard/touch controls, reduced motion, semantic transcript design |

## Requirements

- An agent that loads skills from a skills directory (for example, Codex).
- Python 3.10+ for the catalog and validation scripts. The scripts use only the standard library.

## Install

1. Copy the required `skills/<name>` folders to the agent's skills directory. The Codex default is `~/.codex/skills/`.
2. If the Codex skill installer is present, run:

   ```text
   $skill-installer install zuku-public-api, zuku-game-integration and zuku-game-accessibility from zukuapp/zuku-agent-skills
   ```

3. Restart your agent and confirm it recognizes the skill. In Codex, type `$` followed by its name.

## Usage

The following command reads one public game record and needs no credentials:

```sh
python3 skills/zuku-public-api/scripts/check_public_content.py cnt_e03f90d34e1a4fd59c55f5582948af1d
```

Example response `{"status":200,"id":"cnt_...","category":"jump","type":"game","title":"..."}`.

See [ZUKU API docs](https://docs.zuzunza.com/en/authentication/). Live docs and the project's pinned engine version take precedence over the examples.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Report documentation drift with the observed public endpoint and a redacted response shape. Do not submit credentials or private records.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

Original skills and helper code are licensed under Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
