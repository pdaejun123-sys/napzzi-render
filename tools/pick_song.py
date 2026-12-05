"""넵쮜 곡 고르기: 인스타 허가 곡 목록 → LRCLIB 가사 시간으로 '반전 시점에 노래가 터지는 곡'을 고른다.

- 인스타 곡을 내려받지 않는다(인스타 robots.txt 전면 금지). 시간 정보는 LRCLIB(키 없음, 공개 API)에서만 얻는다.
- 실측(2026-12-05): LRCLIB 가사 줄 시작 시간 = 인스타 API로 붙인 음악의 시간(0초부터 재생).
  KISS N TELL 2.07→2.0초 / 8.36→8.0초, Winter Dream 6.38→6.5초 / 9.92→10.0초 에서 소리가 커짐.
- 가사 시간이 없는 곡도 버리지 않는다(곡 제한 없음). synced=false 로 내보내고, 반전은 기본 시간에 둔다.

사용:
  python tools/pick_song.py --list audio_list.txt [--exclude 123,456] [--window 6.0 9.5] [--top 5]
  python tools/pick_song.py --graph            # IG_TOKEN, IG_USER_ID 환경변수로 인기 곡을 직접 받음
결과: JSON (synced 곡 먼저, 인기 순서 유지)
"""
import argparse, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request

UA = {"User-Agent": "napzzi-render/0.1 (+https://github.com/pdaejun123-sys/napzzi-render)"}
GRAPH = "https://graph.facebook.com/v22.0"
GAP = 0.6  # LRCLIB 요청 사이 간격(동시 요청 금지 권고)
_last = [0.0]


def _get(url, params):
    wait = GAP - (time.time() - _last[0])
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()
    req = urllib.request.Request(url + "?" + urllib.parse.urlencode(params), headers=UA)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:  # 너무 빠름 → 쉬었다가
                time.sleep(5 * (attempt + 1)); continue
            if e.code == 404:
                return None
            raise
        except OSError:
            time.sleep(2)
    return None


def norm(s):
    s = unicodedata.normalize("NFKC", s or "").lower()
    s = re.sub(r"\(.*?\)|\[.*?\]|feat\..*", "", s)
    return re.sub(r"[^0-9a-z가-힣]", "", s)


def songs_from_list(path):
    out = []
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\s*\d+\.\s(.+?) - (.+?)\s+\[id (\d+)\]\s+(\d+)초", line)
        if m:
            out.append(dict(title=m[1], artist=m[2], audio_id=m[3], duration=int(m[4])))
    return out


def songs_from_graph(query=None):
    tok, uid = os.environ["IG_TOKEN"], os.environ["IG_USER_ID"]
    p = {"audio_type": "music", "user_id": uid, "access_token": tok}
    if query:
        p["search_query"] = query
    with urllib.request.urlopen(f"{GRAPH}/ig_audio?" + urllib.parse.urlencode(p), timeout=30) as r:
        d = json.load(r)
    out = []
    for it in d.get("audio") or d.get("data") or []:
        dur = it.get("duration_in_ms")
        out.append(dict(title=it.get("title") or it.get("name") or "", artist=it.get("display_artist") or it.get("artist") or "",
                        audio_id=str(it.get("audio_id") or it.get("id")), duration=int(dur) // 1000 if dur else None))
    return out


def lyric_times(song):
    """엄격하게 같은 곡일 때만 가사 줄 시작 시간 목록. 아니면 None."""
    if re.search(r"instrumental|inst\.|\bmr\b|bgm|jazz", song["title"], re.I):
        return None  # 연주곡: 가사 시간이 있어도 다른 버전일 위험
    title = re.sub(r"\s*\(.*?\)|\s*\[.*?\]", "", song["title"]).strip()
    artists = [a.strip() for a in song["artist"].split(",") if a.strip()]
    res = _get("https://lrclib.net/api/search", {"track_name": title, "artist_name": artists[0] if artists else ""}) or []
    for r in res:
        if not r.get("syncedLyrics") or song["duration"] is None:
            continue
        if abs((r.get("duration") or 0) - song["duration"]) > 2:
            continue
        ra, rt = norm(r.get("artistName")), norm(r.get("trackName"))
        if not any(norm(a) and (norm(a) in ra or ra in norm(a)) for a in artists):
            continue  # 가수가 다르면 다른 곡(예: KINGDM 'Together' ≠ 김태래 'Together')
        if norm(title) not in rt and rt not in norm(title):
            continue
        return [round(int(m) * 60 + float(s), 2) for m, s in re.findall(r"\[(\d+):(\d+(?:\.\d+)?)\]", r["syncedLyrics"])]
    return None


def pick(songs, exclude, lo, hi, default):
    rows = []
    for s in songs:
        if s["audio_id"] in exclude:
            continue
        ts = lyric_times(s)
        hit = next((t for t in (ts or []) if lo <= t <= hi), None)
        rows.append({**s, "synced": hit is not None, "reveal_at": hit if hit is not None else default,
                     "lyric_times_0_14": [t for t in (ts or []) if t < 14], "lrclib": ts is not None})
    rows.sort(key=lambda r: not r["synced"])  # 맞는 곡 먼저, 그 안에선 인기 순서
    return rows


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--list"); ap.add_argument("--graph", action="store_true"); ap.add_argument("--query")
    ap.add_argument("--exclude", default=""); ap.add_argument("--window", nargs=2, type=float, default=[6.0, 9.5])
    ap.add_argument("--default", type=float, default=8.0); ap.add_argument("--top", type=int, default=0)
    a = ap.parse_args()
    songs = songs_from_graph(a.query) if a.graph else songs_from_list(a.list)
    rows = pick(songs, set(x for x in a.exclude.split(",") if x), a.window[0], a.window[1], a.default)
    print(json.dumps(rows[: a.top] if a.top else rows, ensure_ascii=False, indent=1))
