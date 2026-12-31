# Slide & Script

**Two independent Codex skills for offline HTML slides and timed speaker scripts.** Korean-first, with a shared editable JSON plan. Build either file on its own.

**발표 화면과 발표자 대본을 따로 만드는 Codex 스킬 두 개**입니다. 발표자료에 대본을 포함하지 않습니다. HTML은 로컬 브라우저에서 열 수 있습니다.

![세 가지 디자인의 예시](examples/themes.png)

| 스킬 | 주요 기능 |
|---|---|
| [slide-craft](skills/slide-craft/SKILL.md) | 제작 전 디자인 확인, 세 가지 스타일 미리보기, 16:9 슬라이드, 단계별 표시, 동적 시각화와 발표 제어 |
| [script-craft](skills/script-craft/SKILL.md) | 설명형 구어체 대본, 강조와 장면 메모, 장별 시간 배분, 실제 연습 기록과 JSON 내보내기 |

## 시작하기

Python 3.10 이상에서 저장소 루트를 열고 실행합니다. 개인 Codex 스킬 폴더에 복사하며 이미 설치된 같은 이름의 폴더는 덮어쓰지 않습니다.

~~~sh
python tools/install.py
~~~

하나만 설치하려면 `--only slide-craft` 또는 `--only script-craft`를 추가합니다. 기본 설치 위치는 `$CODEX_HOME/skills`이며 환경 변수가 없으면 `~/.codex/skills`입니다. 현재 세션에 이름이 보이지 않으면 새 세션에서 확인하세요.

## 요청 예시

> $script-craft 이 자료로 비전공자 대상 7분 발표 대본과 연습 페이지를 만들어줘. 지정한 첫 문장은 그대로 써줘.

> $slide-craft 확정된 대본에 맞춰 세 가지 시안을 보여줘. 설명과 결과 페이지도 같이 비교하고 싶어.

> $slide-craft Lab Classic으로 제작해줘. 두 조건은 같은 시간축에서 재생하고 차이가 큰 순간에 멈출 수 있게 해줘.

두 스킬은 미리 결정된 사항을 유지하고 모호한 선택은 사용자에게 묻습니다. 대본과 자료를 함께 만들 때는 변경된 장의 ID를 기준으로 양쪽 내용을 확인합니다.

## 예제를 직접 실행하기

[버스 위치 예제](examples/talk.json)는 가상의 상황을 설명합니다. 저장소를 내려받아 [발표 화면](examples/deck.html)과 [연습 대본](examples/script.html)을 각각 브라우저에서 여세요. GitHub 파일 보기에서는 HTML 코드가 표시됩니다.

~~~sh
python skills/slide-craft/scripts/build.py examples/talk.json work/deck.html
python skills/slide-craft/scripts/build.py examples/talk.json work/previews --preview
python skills/script-craft/scripts/build.py examples/talk.json work/script.html
~~~

빌더는 지정한 출력 파일을 갱신합니다. 새 발표는 별도 폴더에 원본을 복사해 작성하세요. 입력 작성법은 [발표자료](skills/slide-craft/references/authoring.md)와 [대본](skills/script-craft/references/narration.md)을 참고하세요.

- **발표 화면**에서 방향키와 Space로 진행하고 G로 전체 목록, L로 포인터, P로 정지, R로 다시 보기, F로 전체 화면을 제어합니다.
- **연습 대본**에서 시작을 누른 뒤 화살표나 장 선택으로 페이지를 전환합니다. 스크롤만으로는 측정 중인 장이 바뀌지 않습니다. 기록은 해당 브라우저에 저장하며 필요하면 파일로 내려받을 수 있습니다.
- **폰트**는 기기의 Pretendard와 시스템 글꼴을 사용합니다. 발표자료에는 배포 권한이 있는 WOFF2 파일을 직접 넣을 수 있습니다.

## 선택 검증

Chrome과 Python Playwright를 사용하는 검사입니다. HTML 생성에는 필요하지 않습니다.

~~~sh
python -m pip install playwright
python tools/check.py examples/talk.json --deck examples/deck.html --script examples/script.html --shots checks
~~~

한쪽 파일만 지정해도 됩니다. ID, 순서, 제목, 주요 영역의 넘침·겹침, 외부 요청, 대사와 배분 시간 등을 확인합니다. 시각적 완성도, 수치 근거와 장면의 의미는 캡처와 원문으로 별도 확인하세요.

## 공유 전 확인

계획 파일에 대본과 메모가 함께 있을 수 있습니다. 청중에게는 완성된 발표 HTML만 전달하세요. 장면 HTML과 CSS는 신뢰할 수 있는 파일만 사용하세요. 직접 삽입한 코드나 미디어에 민감한 정보와 외부 의존성이 없는지 확인하세요. 예제에는 외부 테마 코드, 개인 연구 데이터 및 서체 파일을 포함하지 않았습니다.
