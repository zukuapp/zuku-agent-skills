# 공식 CLI 명령 찾기

예시의 인수 앞에 `python3 -IBS "$CLI"`를 붙인다. `CLI`는 이 스킬 안의 `scripts/cli.py`다. Windows PowerShell에서는 `$CLI = "C:\...\zuku-cli\scripts\cli.py"`로 지정하고 `py -3 -IBS "$CLI" version --json`처럼 실행한다. 사용자 컴퓨터에서 실행할 명령과 실제로 확인한 결과를 구분한다.

## 설치와 진단

| 할 일 | 인수 | 확인할 것 |
| --- | --- | --- |
| 준비 | `setup` | 공식 [배포 메타데이터](https://git.zuku.kr/cli/npm/@zuku%2fcli)의 0.4.2. 고정된 SHA-512와 추출한 파일 목록·내용을 검사한다. |
| 버전·목록 | `version --json`, `help --json` | `cli_version`과 런타임 버전을 구별한다. 인수가 없으면 도움말만 본다. |
| 이 기기 점검 | `status --json`, `diagnostics --json`, `doctor --no-start --json` | 민감한 경로를 가리고 프로젝트·Core·계정·모델을 나눠 판정한다. |
| 서버 응답 확인 | `diagnostics --check-api --json` | 네트워크 사용이 허용된 환경에서만 실행한다. |
| 자동 완성 보기 | `completion bash`, `completion zsh`, `completion fish` | 내용을 보여 준다. 사용자 셸의 시작 파일은 자동 수정하지 않는다. |

설치는 `~/.zuku-cli-skill/0.4.2`에 한정한다. 일반 npm 저장소나 시스템의 `zuku`가 다른 제품일 수 있다. 전역 관리자 권한이 필요 없다. 무결성 오류가 나면 중단하고 기존 설치를 보존한 채 다른 이름으로 옮기도록 안내한다. 검사를 끄지 않는다. 제거하려면 계정 연결을 먼저 해제하고 이 버전 캐시와 설치한 스킬 폴더만 지운다. 프로젝트와 영수증은 별도다.

## HTML5 프로젝트

- `create sky-jump`는 새 폴더와 `zukujs.json`, `src/index.html`, `src/game.js`를 만든다. 이름은 영문 소문자·숫자로 시작하고 그 뒤에 `-`, `_`도 가능하다. 최대 64자다. 한국어 제목은 `title`에 쓴다.
- 진입 파일은 `source` 바로 아래 `index.html` 또는 `index.htm`이다. 실행에 필요한 상대 경로 자산만 넣는다. 광범위한 홈 폴더·의존성·원본 백업은 제외한다. 실제 지원 기기와 등급을 확인한 뒤 메타데이터에 반영한다.
- `validate sky-jump --json` 후 `package sky-jump --format zwf --output sky-jump-v2.zwf --json`을 쓴다. ZIP이 필요하면 형식과 확장자를 모두 `zip`으로 바꾼다. 기본 경로는 `dist/이름-버전.형식`이다. 마지막으로 `validate sky-jump-v2.zwf --json`을 실행한다.
- `PROJECT_EXISTS`, `OUTPUT_EXISTS`에는 새 경로를 쓴다. `PROJECT_INVALID`에는 첫 진단의 파일 경로와 코드를 확인한다. `PATH_UNSAFE`에는 링크와 외부 참조를 제거한 사본을 만든다. `PROJECT_CHANGED`에는 편집 작업을 종료하고 동일한 파일로 다시 빌드한다.
- `validate`는 패키지를 실제로 실행하지 않는다. 이름 대소문자·상대 경로·비동기 로딩을 재생 화면에서 확인한다. 기존 ZIP을 받아 포장할 때도 아래 `jump-zwf`를 쓸 수 있다.

## AIST 내보내기

로그인과 모델 사용 없이 실행할 수 있는 예제다. 결과물의 `provider`가 `offline-example`이면 모델이 생성했다고 말하지 않는다.

```sh
python3 -IBS "$CLI" aist demo --out starlight --json
python3 -IBS "$CLI" validate starlight/dist/jump.zip --json
python3 -IBS "$CLI" jump-zwf starlight/dist/jump.zip starlight.zwf "별빛 수집가"
python3 -IBS "$CLI" validate starlight.zwf --json
```

`jump-zwf`는 이 스킬의 `scripts/jump.mjs`로 공식 CLI의 ZWF2 코덱을 호출한다. 입력 ZIP은 일반 파일로 100MiB 이하여야 하며 출력 위치의 상위 폴더가 있어야 한다. ZIP 바이트를 그대로 보존하고 변환물과 원본의 해시를 돌려준다. 기존 출력은 교체하지 않는다. 일부 파일 시스템은 하드 링크를 지원하지 않으므로 그 경우 로컬 디스크의 새 폴더를 쓴다.

- `aist web --no-open`은 같은 기기에서 여는 화면이다. 터미널과 브라우저의 번호가 일치할 때만 사용자가 연결을 허용한다. `studio`는 기존 Studio 연결용이다. 외부에 포트를 공개하지 않는다. 사용 후 Ctrl+C로 종료한다.
- `aist status`와 `aist models`로 실제 상태와 제공 범위를 확인한다. `login chatgpt`, `logout chatgpt`는 로컬 AIST의 계정 경로다. 사용자 본인의 기기와 공식 승인 화면에서만 진행한다. 이 연결이 ZUKU 계정 로그인이나 API 크레딧을 대신하지 않는다. 호스트가 지원하지 않으면 오프라인 워크플로를 유지한다.
- 사용자가 해당 제공자와 비용 사용을 허용했을 때만 `aist create "게임 설명" --model 실제ID --out 새폴더 --use-chatgpt-plan`을 실행한다. 웹에서 받은 모델명을 임의로 넣지 않는다. CLI의 별도 실험용 로그인과 생성 권한 확장은 이 스킬에서 열지 않는다.

## 기존 Agent Core 및 ZukuJS

| 작업 | 명령 | 주의 |
| --- | --- | --- |
| 새 게임·유지보수 | `init "설명" --name sky-jump`, `chat "메시지"` | 사용을 승인한 모델만 쓴다. 생성은 빈 폴더, 수정은 해당 프로젝트에서 실행한다. |
| 개발 반복 | `agent "게임 설명" --draft`, `agent --resume 실행ID --draft` | 중단 이력과 현재 파일부터 확인한다. 계정 작업이 필요하면 범위를 확인한다. |
| 검사와 실행 | `test`, `build`, `run --once`, `run --port 번호` | Core가 지원하는 프로젝트에만 쓴다. 일반 HTML5에는 위의 직접 검사를 쓴다. |
| 제공자 | `provider list`, `provider show ID`, `provider use ID` | `add`, `configure`, `remove`, `enable`, `disable`은 설정 변경 요청에만 사용한다. |
| 모델 | `model current`, `model list`, `model info ID`, `model refresh`, `model use 제공자/모델` | 가용성을 먼저 확인한다. 유료 서비스로 자동 전환하지 않는다. |
| 공급자 연결 | `auth list`, `auth login --provider ID`, `auth logout --provider ID` | 계정 소유자가 자기 터미널에서 입력한다. 비밀값을 인수에 쓰지 않는다. |
| 웹 프레임워크 | `dev`, `build`, `start`, `info`, `analyze`, `typegen`, `telemetry`, `upgrade` | 프로젝트에 설치된 ZukuJS에 위임한다. 신뢰할 수 있는 프로젝트에서만 실행한다. 업데이트와 원격 측정 변경은 별도 요청에 한한다. |

`CORE_PROTOCOL_GAP` 등 호환 문제가 있으면 설치 버전과 프로젝트 기록부터 확인한다. 권한을 넓히거나 작업 폴더를 초기화하지 않는다. `upload`와 `deploy`는 [승인 후 전용 명령](publishing.md)만 사용한다.
