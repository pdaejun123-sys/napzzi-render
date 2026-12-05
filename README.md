# napzzi-render

신입 넵쮜 릴스툰 렌더 엔진. GitHub Actions에서 `넵쮜 렌더`를 실행하면 영상·콘티 사진을 `out` 브랜치에 올립니다.

- 글꼴: Jua (SIL Open Font License 1.1, Google Fonts)
- 캐릭터·코드 © napzzi.daily. 무단 사용 금지.

## 곡 고르기 (`tools/pick_song.py`)
인스타 허가 곡 목록에서 LRCLIB 가사 시간으로 반전 시점(기본 6.0~9.5초)에 노래가 들어오는 곡을 먼저 고릅니다.
가사 시간이 없는 곡도 버리지 않고 `synced=false`로 내보냅니다(곡 제한 없음). 인스타 곡 파일은 받지 않습니다.
