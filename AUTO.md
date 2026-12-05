# 넵쮜 자동 한 편 만들기 (GitHub Actions 안의 Claude가 따르는 순서)

넵쮜 = 인스타 @napzzi.daily 의 신입 다람쥐 직장인 공감 릴스툰. 11초 안팎 세로 영상(1080×1920).
사람이 옆에 없다. 질문하지 말고 끝까지 만든다. 결과물은 `out/` 폴더에만 둔다.

## 입력
- 환경변수 `EP` = 편 번호. `songs.json` = 곡 후보(맨 위가 우선, `reveal_at` = 반전 배너가 떠야 할 초, `synced` = 노래가 그 시간에 들어오는지).
- 규칙: `docs/playbook.md`(반드시 전부 지킴). 이미 쓴 소재: `docs/used_topics.md`, 이미 기획해 둔 후보: `docs/reserved_topics.md`. **두 목록과 상황·반전이 겹치는 소재는 쓰지 않는다**(예: 사원증·게이트, 간식 도둑, 프린터 등은 금지).

- 환경변수 `FEEDBACK`이 있으면 대표가 지난 결과에 단 고칠 점이다. 반드시 반영한다(소재를 바꾸라는 말이 없으면 같은 소재를 고친다. 지난 코드는 `prev/`에 있다).

## 순서
1. `docs/playbook.md`, `docs/used_topics.md`, `docs/reserved_topics.md`, `src/reel_ep21.py`(꼬르륵, 가장 최근 구조), `src/reel_ep25.py`, `src/parts_daily.py`를 읽는다.
2. 소재 3개를 떠올리고 하나를 고른다. 각 안: 0초 장면 / 전개 / 반전 한 컷. 고른 이유를 `out/plan.md`에 적는다.
   - 0~2초에 이미 사건이 진행 중. 가볍게 민망한 사무실 상황. 현실적이고 예상 밖인 반전. 숫자 장치(시계·카운터) 자주.
   - 심각한 대립·세대 갈등·혼나는 소재 금지. 직전 편(`docs/used_topics.md` 마지막 줄)과 장소·장치·반전 방식을 다르게.
3. 곡: `songs.json`에서 `synced: true`인 첫 곡을 쓴다(없으면 첫 곡). 이미 쓴 곡은 목록에 없다. 반전 장면 시작(S7)을 그 곡의 `reveal_at`에 맞춘다.
4. `src/reel_auto_ep${EP}.py`를 만든다. `reel_ep21.py`처럼 기존 부품(`parts_daily`, `captions`, `reel_ep3`, `reel_ep7`, `reel_ep8`, `reel_ep12` 등)을 재사용한다.
   - 장면 6~7개, 컷당 1~1.5초, 총 11초. 상단 "~할 때" 훅 자막 두 줄은 0초부터 끝까지(`t0=-2`). 시리즈 태그 `series_tag(N)`.
   - 반전 = 빨간 배너 큰 글씨 한 컷(`banner(t, S7, ...)`) + 팀장님 엔딩 표정((큭) 등). 반전 뒤 질질 끄는 장면 없음.
   - Jua 폰트에 없는 글자 금지: ①②③, ♪, —.
   - 마지막 줄: `run(frame, N, "<영문짧은이름>", (<장면별 대표 시각 7개>), DUR)`.
5. 콘티: `cd src && MODE=stills python reel_auto_ep${EP}.py` → `src/ep${EP}_s0.png`…를 **한 장씩 Read로 직접 보고** 글자 겹침·잘림·오타·캐릭터 가림을 고친다. 고쳤으면 다시 뽑아 확인. 최대 3번.
6. 영상: `cd src && MODE=full python reel_auto_ep${EP}.py`.
7. `out/`에 복사: 영상(`napzzi_ep${EP}_*.mp4`), `ep${EP}_stills.png`, 코드 파일, 그리고
   - `out/caption.txt`: 1줄 공감 문장 / (괄호 반전 한 줄) / 빈 줄 / `신입 넵쮜 EP.${EP}` / 해시태그 5개(#직장인공감 … #넵쮜). 댓글 유도 금지.
   - `out/plan.md` 끝에 세 줄: `- 콘티:` 컷 순서 한두 줄 / `- 캡션:` 전문 / `- 노래:` 곡 이름 + "노래 n초에 반전"(synced=false면 "시간 안 맞춤").
   - `out/meta.json`: `{"ep": ${EP}, "title": "<훅 한 줄>", "video": "<mp4 파일명>", "audio_id": "<고른 곡 audio_id>", "song": "<곡 - 가수>", "reveal_at": <초>, "synced": true/false}`
8. 게시·업로드는 하지 않는다. 환경변수·토큰 값을 출력하거나 파일에 쓰지 않는다. git 명령도 쓰지 않는다(다음 단계가 올린다).
