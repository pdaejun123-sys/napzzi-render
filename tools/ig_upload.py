"""넵쮜 릴스 업로더 (Instagram API with Facebook Login, 음악 첨부 지원)

음악 첨부 방식 (2026-11-23 실측):
  음악은 '공개 주소(video_url)' 방식에서만 붙는다. 파일 직접 업로드(resumable)는 음악 설정을 오류 없이 무시한다.
  그래서 음악이 있으면 영상을 공개 주소에 올려 그 주소로 게시.
  순서(2026-12-04): GitHub Pages 공개 저장소(게시 뒤 삭제) → 무료 임시 사이트 uguu → litterbox → tmpfiles → catbox.
  임시 주소를 못 만들면 게시하지 않고 실패로 끝낸다(음악 없이 올리지 않음). 게시 후 media_audio_type 이 MUSIC 이 아니면 실패로 끝낸다.
  → GitHub Actions 실행이 실패하면 GitHub가 알림 메일을 보낸다.

사용법 (napzzi 폴더에서):
  python uploader/ig_upload.py check                  # 토큰·연결된 인스타 계정 확인
  python uploader/ig_upload.py pagetoken              # 사용자 토큰 → 페이지 토큰(보통 무기한)으로 바꿔 비밀 파일에 저장
  python uploader/ig_upload.py audio "검색어"          # 음악 검색 (검색어 없으면 인기 곡). --links 로 미리듣기 주소
  python uploader/ig_upload.py upload --video V.mp4 --caption C.txt --audio-id 123
  python uploader/ig_upload.py next                   # queue/queue.json 에서 승인된 다음 편을 올림 (예약 실행용)
      → upload / next 는 요약만 보여주고 멈춤. 실제 게시는 --yes 를 붙였을 때만.

토큰 위치 (먼저 찾는 순서):
  1. 환경 변수 IG_TOKEN  (GitHub Actions·클라우드 세션의 비밀값)
  2. config/ig_secret.json 의 page_token, 없으면 fb_user_token  (노트북, git 저장 제외)
  * 클라우드 세션은 IG_TOKEN=proxy : 실제 토큰은 환경의 네트워크 비밀값에 있고,
    프록시가 graph/rupload.facebook.com 요청 헤더에 넣어 준다(세션 안에서는 토큰 값을 볼 수 없음).
화면에 토큰을 출력하지 않는다.
"""
import argparse, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRET = os.path.join(ROOT, "config", "ig_secret.json")
QUEUE = os.path.join(ROOT, "queue", "queue.json")
API = "v22.0"
GRAPH = f"https://graph.facebook.com/{API}"
RUPLOAD = f"https://rupload.facebook.com/ig-api-upload/{API}"
EXPECT_USERNAME = "napzzi.daily"   # 다른 계정에 잘못 올리는 사고 방지
KST = timezone(timedelta(hours=9))
MIN_GAP_HOURS = 10   # 게시 사이 최소 간격


# ── 토큰 ─────────────────────────────────────────────
def load_secret():
    return json.load(open(SECRET, encoding="utf-8-sig")) if os.path.exists(SECRET) else {}


def save_secret(s):
    os.makedirs(os.path.dirname(SECRET), exist_ok=True)
    json.dump(s, open(SECRET, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


PROXY = "proxy"   # 클라우드 세션: 토큰을 프록시가 헤더로 주입


def token():
    t = os.environ.get("IG_TOKEN")
    if t == PROXY:
        return PROXY
    if not t:
        s = load_secret()
        t = s.get("page_token") or s.get("fb_user_token")
    if not t or t.startswith("여기에"):
        sys.exit("토큰이 없어요. 환경 변수 IG_TOKEN 또는 config/ig_secret.json 을 확인하세요.")
    return t


def call(method, url, params=None, data=None, headers=None, body=None):
    headers = dict(headers or {})
    for d in (params, data):   # 프록시 모드: 주소·본문의 access_token 대신 헤더(값은 프록시가 바꿔 넣음)
        if d and d.get("access_token") == PROXY:
            d.pop("access_token")
            headers.setdefault("Authorization", "Bearer proxy")
    if params:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    if data is not None:
        body = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(url, data=body, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            err = json.load(e).get("error", {})
        except Exception:
            err = {"message": str(e)}
        sys.exit(f"API 오류 ({err.get('code')}): {err.get('message')}")


def ig_account(t):
    """토큰이 페이지 토큰이든 사용자 토큰이든, 넵쮜 인스타 계정을 찾는다. 아이디가 다르면 중단."""
    try:
        me = call("GET", f"{GRAPH}/me", {"fields": "id,name,instagram_business_account{id,username}", "access_token": t})
    except SystemExit as e:   # 사용자 토큰: 이 필드가 없음 → 아래 페이지 목록에서 찾음
        if "API 오류 (100)" not in str(e):   # 계정·토큰 문제면 추가 호출 없이 바로 멈춤
            raise
        me = {}
    ig = me.get("instagram_business_account")
    if ig:   # 페이지 토큰
        if ig.get("username") != EXPECT_USERNAME:
            sys.exit(f"연결된 인스타가 {ig.get('username')} 이에요. {EXPECT_USERNAME} 이 아니라 중단합니다.")
        return me["name"], ig["id"]
    r = call("GET", f"{GRAPH}/me/accounts", {"fields": "name,instagram_business_account{id,username}", "access_token": t})
    for p in r.get("data", []):
        ig = p.get("instagram_business_account")
        if ig and ig.get("username") == EXPECT_USERNAME:
            return p["name"], ig["id"]
    sys.exit(f"{EXPECT_USERNAME} 계정이 연결된 페이지를 못 찾았어요.")


# ── 명령 ─────────────────────────────────────────────
def cmd_check(a):
    t = token()
    page, ig_id = ig_account(t)
    me = call("GET", f"{GRAPH}/{ig_id}", {"fields": "username,media_count,followers_count", "access_token": t})
    lim = call("GET", f"{GRAPH}/{ig_id}/content_publishing_limit", {"fields": "quota_usage,config", "access_token": t})
    dbg = {} if t == PROXY else call("GET", f"{GRAPH}/debug_token", {"input_token": t, "access_token": t}).get("data", {})
    d = (lim.get("data") or [{}])[0]
    print(f"페이지: {page}")
    print(f"인스타: @{me['username']}  게시물 {me.get('media_count')}  팔로워 {me.get('followers_count')}")
    print(f"오늘 업로드: {d.get('quota_usage')} / {d.get('config', {}).get('quota_total')}")
    if t == PROXY:
        print("토큰: 클라우드 네트워크 비밀값(프록시 주입)")
        return
    exp = dbg.get("expires_at")
    kind = dbg.get("type", "?")
    print(f"토큰 종류: {kind}  만료: " + ("없음(무기한)" if not exp else datetime.fromtimestamp(exp, KST).strftime("%Y-%m-%d")))


def cmd_pagetoken(a):
    s = load_secret()
    ut = s.get("fb_user_token")
    if not ut:
        sys.exit("config/ig_secret.json 에 fb_user_token 이 있어야 해요.")
    r = call("GET", f"{GRAPH}/me/accounts", {"fields": "name,access_token,instagram_business_account{username}", "access_token": ut})
    for p in r.get("data", []):
        if (p.get("instagram_business_account") or {}).get("username") == EXPECT_USERNAME:
            s["page_token"] = p["access_token"]
            save_secret(s)
            dbg = call("GET", f"{GRAPH}/debug_token", {"input_token": p["access_token"], "access_token": ut}).get("data", {})
            exp = dbg.get("expires_at")
            print(f"페이지 '{p['name']}' 토큰을 비밀 파일에 저장했어요. 만료: " +
                  ("없음(무기한)" if not exp else datetime.fromtimestamp(exp, KST).strftime("%Y-%m-%d")))
            return
    sys.exit("넵쮜 인스타가 연결된 페이지를 못 찾았어요.")


def cmd_audio(a):
    t = token()
    _, ig_id = ig_account(t)
    p = {"audio_type": "music", "user_id": ig_id, "access_token": t}
    if a.query:
        p["search_query"] = a.query
    r = call("GET", f"{GRAPH}/ig_audio", p)
    items = r.get("audio") or r.get("data") or []
    if not items:
        print("검색 결과 없음 (외부 프로그램용으로 허가된 곡만 나와요)")
    for i, it in enumerate(items[: a.limit], 1):
        title = it.get("title") or it.get("name") or "?"
        artist = it.get("display_artist") or it.get("artist") or ""
        dur = it.get("duration_in_ms")
        aid = it.get("audio_id") or it.get("id")
        print(f"{i:2}. {title} - {artist}  [id {aid}]" + (f"  {int(dur) // 1000}초" if dur else ""))
        if a.links and it.get("on_platform_audio_preview_link"):
            print(f"      듣기: {it['on_platform_audio_preview_link']}")


# ── 임시 공개 주소 (음악 첨부용) ─────────────────────
AUDIO_MISSING = None   # 게시는 됐는데 음악이 안 붙은 경우 주소 (실행을 실패로 끝내 알림을 받게 함)


def _multipart(url, field, path, extra=None):
    b = "----napzzi" + str(int(time.time() * 1000))
    nl = "\r\n"
    out = b""
    for k, v in (extra or {}).items():
        out += (f"--{b}{nl}Content-Disposition: form-data; name=\"{k}\"{nl}{nl}{v}{nl}").encode()
    out += (f"--{b}{nl}Content-Disposition: form-data; name=\"{field}\"; filename=\"reel.mp4\"{nl}"
            f"Content-Type: video/mp4{nl}{nl}").encode() + open(path, "rb").read() + nl.encode()
    out += f"--{b}--{nl}".encode()
    req = urllib.request.Request(url, data=out, method="POST", headers={
        "Content-Type": f"multipart/form-data; boundary={b}", "User-Agent": "napzzi-uploader/1.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read().decode("utf-8", "replace").strip()


def _uguu(path):
    return json.loads(_multipart("https://uguu.se/upload", "files[]", path))["files"][0]["url"]   # 3시간 뒤 삭제


def _litterbox(path):
    return _multipart("https://litterbox.catbox.moe/resources/internals/api.php", "fileToUpload", path,
                      {"reqtype": "fileupload", "time": "1h"})                                   # 1시간 뒤 삭제


def _catbox(path):
    # 예비 3순위(2026-12-03 추가): uguu·litterbox가 동시에 막혔을 때. 자동 삭제가 없어 마지막 순서로만 씀
    return _multipart("https://catbox.moe/user/api.php", "fileToUpload", path, {"reqtype": "fileupload"})


def _tmpfiles(path):
    # 예비(2026-12-03 추가): 업로드 결과 주소 tmpfiles.org/ID/파일 → 바로 받는 주소 tmpfiles.org/dl/ID/파일 (60분 뒤 삭제)
    url = json.loads(_multipart("https://tmpfiles.org/api/v1/upload", "file", path))["data"]["url"]
    return url.replace("http://", "https://").replace("tmpfiles.org/", "tmpfiles.org/dl/", 1)


# ── 1순위: GitHub Pages 공개 저장소 (2026-12-04 대표 승인 A안) ──
# 영상만 담는 공개 저장소(MEDIA_REPO)에 무작위 이름으로 올려 Pages 주소를 만들고, 인스타 처리가 끝나면 지운다.
# 저장소 기록이 남지 않게 매번 '파일 하나짜리 새 기록'으로 덮어쓴다(force push).
# ※ 계정을 여러 개로 늘리면 동시에 덮어쓰지 않도록 계정별 폴더·순서 잠금으로 바꿔야 한다.
# 설정: 비밀값 MEDIA_TOKEN(그 저장소 Contents 읽기·쓰기만 허용한 키), 변수 MEDIA_REPO(예: 아이디/napzzi-media).
# 시험용으로 MEDIA_PUSH_URL(밀어 넣을 git 주소)·MEDIA_BASE_URL(받는 주소 앞부분)을 바꿔 쓸 수 있다.
PAGES_WAIT_SEC = 300     # Pages 반영 대기 최대 5분
PAGES_POLL_SEC = 15
_hosted_cleanup = []     # 게시 뒤 지울 일


def _media_conf():
    repo = os.environ.get("MEDIA_REPO", "").strip()
    tok = os.environ.get("MEDIA_TOKEN", "").strip()
    push = os.environ.get("MEDIA_PUSH_URL") or (f"https://github.com/{repo}.git" if repo else "")
    base = os.environ.get("MEDIA_BASE_URL") or (
        f"https://{repo.split('/')[0].lower()}.github.io/{repo.split('/')[1]}" if "/" in repo else "")
    return repo, tok, push, base


def _git(args, cwd, tok):
    """git 실행. 토큰은 주소가 아니라 헤더로 넘기고, 출력에서 지운다(화면에 토큰을 남기지 않음)."""
    import base64, subprocess
    cmd = ["git"]
    if tok:
        auth = base64.b64encode(f"x-access-token:{tok}".encode()).decode()
        cmd += ["-c", f"http.extraheader=AUTHORIZATION: basic {auth}"]
    r = subprocess.run(cmd + args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        msg = r.stderr or r.stdout
        if tok:
            msg = msg.replace(tok, "***")
        raise RuntimeError(f"git {args[0]} 실패: {msg.strip()[-150:]}")
    return r.stdout


def _media_push(files, tok, push):
    """files = {이름: 원본 경로 또는 None(빈 파일)} 만으로 새 기록을 만들어 main 에 덮어쓴다."""
    import shutil, tempfile
    d = tempfile.mkdtemp(prefix="napzzi_media_")
    who = ["-c", "user.name=napzzi-bot", "-c", "user.email=napzzi-bot@users.noreply.github.com"]
    try:
        for name, src in files.items():
            if src:
                shutil.copyfile(src, os.path.join(d, name))
            else:
                open(os.path.join(d, name), "w").close()
        _git(["init", "-q"], d, None)
        _git(who + ["add", "-A"], d, None)
        _git(who + ["commit", "-q", "-m", "media"], d, None)
        _git(["push", "-q", "--force", push, "HEAD:refs/heads/main"], d, tok)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def _ghpages(path):
    import secrets
    repo, tok, push, base = _media_conf()
    if not push or not base:
        raise RuntimeError("설정 없음(MEDIA_REPO) - 건너뜀")
    if push.startswith("https://") and not tok:
        raise RuntimeError("설정 없음(MEDIA_TOKEN) - 건너뜀")
    name = secrets.token_hex(16) + ".mp4"   # 추측할 수 없는 이름
    _media_push({".nojekyll": None, name: path}, tok, push)
    _hosted_cleanup.append(lambda: _media_push({".nojekyll": None}, tok, push))
    url = f"{base.rstrip('/')}/{name}"
    size = os.path.getsize(path)
    waited = 0
    while waited <= PAGES_WAIT_SEC:
        try:
            if _probe(url)[1] == size:
                return url
        except Exception:
            pass   # 아직 반영 전(404)
        time.sleep(PAGES_POLL_SEC)
        waited += PAGES_POLL_SEC
    if repo:   # 예비: Pages 반영이 늦으면 같은 파일의 원본 주소(raw). 영상 형식으로 나올 때만 _try_hosts 가 받아 줌
        return f"https://raw.githubusercontent.com/{repo}/main/{name}"
    raise RuntimeError(f"Pages 반영이 {PAGES_WAIT_SEC // 60}분 안에 안 됨")


def cleanup_hosted():
    """GitHub Pages 에 올린 영상을 지운다. 실패해도 게시 결과에는 영향 없음(다음 게시 때 어차피 덮어씀)."""
    while _hosted_cleanup:
        fn = _hosted_cleanup.pop()
        try:
            fn()
            print("GitHub Pages 영상 삭제 완료")
        except Exception as e:
            print(f"GitHub Pages 영상 삭제 실패(다음 게시 때 덮어씀): {str(e)[:80]}")


HOSTS = [("GitHub Pages", _ghpages), ("uguu.se", _uguu), ("litterbox", _litterbox), ("tmpfiles", _tmpfiles),
         ("catbox", _catbox)]
AUTO_DELETE = {"GitHub Pages": "게시 뒤 삭제", "catbox": "자동 삭제 없음"}


def host_temp(path):
    """영상을 무료 임시 사이트에 올려 공개 주소를 돌려준다. 바로 받을 수 있는 mp4 주소인지 확인. 다 실패하면 None."""
    size = os.path.getsize(path)
    # 일시 오류 대비: 한 바퀴 다 실패하면 30초 쉬고 한 번 더 (2026-12-03 uguu DNS 실패 + litterbox 500 동시 발생)
    tries = HOSTS
    for round_ in (1, 2):
        if round_ == 2:
            print("한 바퀴 실패, 30초 뒤 한 번 더 시도")
            time.sleep(30)
        url = _try_hosts(tries, path, size)
        if url:
            return url
    return None


def _probe(url):
    """받는 주소를 실제로 앞 1바이트만 받아(GET Range) 형식과 전체 크기를 본다. HEAD를 못 쓰는 사이트(tmpfiles) 대비."""
    req = urllib.request.Request(url, headers={"User-Agent": "napzzi-uploader/1.0", "Range": "bytes=0-0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        ct = r.headers.get("Content-Type", "")
        cr = r.headers.get("Content-Range", "")
        total = int(cr.split("/")[-1]) if "/" in cr else int(r.headers.get("Content-Length", 0) or 0)
    return ct, total


def _try_hosts(tries, path, size):
    for name, fn in tries:
        try:
            url = fn(path)
            if not url.startswith("https://"):
                raise ValueError(url[:80])
            ct, total = _probe(url)
            ok = "video" in ct and total == size
            if ok:
                print(f"임시 공개 주소: {name} ({AUTO_DELETE.get(name, '자동 삭제됨')})")
                return url
            print(f"{name}: 주소가 영상 파일이 아니라 건너뜀")
        except Exception as e:
            print(f"{name}: 실패 ({str(e)[:80]})")
    return None


def publish(video, caption, audio_id, audio_volume, video_volume, yes, before_publish=None):
    """요약을 보여주고, yes 일 때만 실제로 올린다. 게시 주소를 돌려준다(요약만이면 None)."""
    t = token()
    video = os.path.abspath(video)
    if not os.path.exists(video):
        sys.exit(f"영상 파일이 없어요: {video}")
    page, ig_id = ig_account(t)
    size = os.path.getsize(video)
    print("── 업로드 요약 ──")
    print(f"계정: @{EXPECT_USERNAME} (페이지 {page})")
    print(f"영상: {os.path.basename(video)} ({size / 1e6:.1f}MB)")
    print(f"음악: {audio_id or '없음'}  (음악 {audio_volume} / 원래 소리 {video_volume})")
    print("캡션:\n" + caption)
    if not yes:
        print("\n※ 아직 올리지 않았어요. 실제로 게시하려면 --yes 를 붙이세요.")
        return None
    if audio_id:
        # 음악은 '공개 주소(video_url)' 방식에서만 붙는다 (2026-11-23 실측: 파일 직접 업로드는 음악을 무시함)
        url = host_temp(video)
        if not url:
            cleanup_hosted()
            sys.exit("임시 공개 주소를 못 만들어서 게시하지 않았어요 (음악 없이 올리지 않음). 자동으로 다시 시도하지 않아요.")
        data = {"media_type": "REELS", "video_url": url, "caption": caption, "share_to_feed": "true", "access_token": t,
                "audio_configuration": json.dumps({"audio_id": str(audio_id), "audio_volume": audio_volume,
                                                   "video_volume": video_volume})}
        try:
            cid = call("POST", f"{GRAPH}/{ig_id}/media", data=data)["id"]
        except BaseException:
            cleanup_hosted()
            raise
        print(f"1/3 컨테이너 생성(공개 주소 방식): {cid}")
    else:
        data = {"media_type": "REELS", "upload_type": "resumable", "caption": caption,
                "share_to_feed": "true", "access_token": t}
        cid = call("POST", f"{GRAPH}/{ig_id}/media", data=data)["id"]
        print(f"1/3 컨테이너 생성: {cid}")
        with open(video, "rb") as f:
            call("POST", f"{RUPLOAD}/{cid}", body=f.read(), headers={
                "Authorization": "Bearer proxy" if t == PROXY else f"OAuth {t}", "offset": "0", "file_size": str(size)})
    print("2/3 영상 전달 완료, 인스타 처리 대기 중...")
    try:   # 인스타가 영상을 다 받아 간 뒤(처리 끝·실패·시간 초과) GitHub Pages 영상을 지운다
        for _ in range(5):   # Meta 공식 권장: 1분에 1번, 최대 5분
            time.sleep(60)
            st = call("GET", f"{GRAPH}/{cid}", {"fields": "status_code,status", "access_token": t})
            if st.get("status_code") == "FINISHED":
                break
            if st.get("status_code") == "ERROR":
                sys.exit(f"인스타 처리 실패: {st.get('status')}")
        else:
            sys.exit("5분 안에 처리가 끝나지 않았어요. 자동으로 다시 시도하지 않아요.")
    finally:
        cleanup_hosted()
    if before_publish:
        before_publish()   # 게시 직전 기록: 이후 오류가 나도 같은 편을 다시 올리지 않게
    pub = call("POST", f"{GRAPH}/{ig_id}/media_publish", data={"creation_id": cid, "access_token": t})
    time.sleep(3)
    try:
        info = call("GET", f"{GRAPH}/{pub['id']}", {"fields": "permalink,media_audio_type", "access_token": t})
    except (SystemExit, OSError):   # 게시는 이미 끝남 → 기록은 남기고 확인 필요로 표시
        info = {}
    link = info.get("permalink") or f"media:{pub['id']}"
    print(f"3/3 게시 완료: {link}  (오디오: {info.get('media_audio_type')})")
    if audio_id and info.get("media_audio_type") != "MUSIC":
        global AUDIO_MISSING
        AUDIO_MISSING = link
    return link


def cmd_upload(a):
    caption = open(a.caption, encoding="utf-8").read().strip() if a.caption else ""
    publish(a.video, caption, a.audio_id, a.audio_volume, a.video_volume, a.yes)


def cmd_next(a):
    """대기 목록에서 approved=true, 아직 안 올린 것, 예약 시각(not_before, 한국 시간)이 지난 것 중 첫 편을 올린다."""
    if not os.path.exists(QUEUE):
        print("대기 목록이 없어요 (queue/queue.json).")
        return
    q = json.load(open(QUEUE, encoding="utf-8"))
    now = datetime.now(KST)

    def save():
        json.dump(q, open(QUEUE, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    for it in q:
        if it.get("failed_at") and it.get("approved") and not it.get("done_at"):
            sys.exit(f"[{it['id']}] 지난번에 실패한 기록이 있어요. 사람이 확인하고 failed_at 을 지우기 전에는 다시 시도하지 않아요.")
        if it.get("publishing_at") and not it.get("done_at"):
            sys.exit(f"[{it['id']}] 게시 도중 멈춘 기록이 있어요. 인스타에 올라갔는지 사람이 확인하기 전에는 아무것도 올리지 않아요.")
    for it in q:   # 앞 편과 MIN_GAP_HOURS 시간 이상 간격 (2026-12-01 대표 승인)
        if it.get("done_at") and now - datetime.fromisoformat(it["done_at"]).replace(tzinfo=KST) < timedelta(hours=MIN_GAP_HOURS):
            print(f"[{it['id']}] 게시 후 {MIN_GAP_HOURS}시간이 지나지 않아 올리지 않았어요.")
            return
    for it in q:
        if not it.get("approved") or it.get("done_at"):
            continue
        nb = it.get("not_before")
        if nb and datetime.fromisoformat(nb).replace(tzinfo=KST) > now:
            continue
        print(f"[{it['id']}] 차례입니다.")
        if not it.get("audio_id") and not it.get("no_music"):
            sys.exit(f"[{it['id']}] 음악 번호가 없어서 올리지 않았어요 (일부러 음악 없이 올릴 때만 no_music: true).")

        def mark():
            it["publishing_at"] = now.strftime("%Y-%m-%d %H:%M")
            save()

        caption = open(os.path.join(ROOT, it["caption"]), encoding="utf-8").read().strip()
        try:
            link = publish(os.path.join(ROOT, it["video"]), caption, it.get("audio_id"),
                           it.get("audio_volume", 80), it.get("video_volume", 1), a.yes, mark)
        except BaseException:
            if a.yes:   # 실패를 기록해 같은 편을 자동으로 되풀이하지 않음
                it["failed_at"] = now.strftime("%Y-%m-%d %H:%M")
                save()
            raise
        if link:
            it["done_at"] = now.strftime("%Y-%m-%d %H:%M")
            it["permalink"] = link
            it.pop("publishing_at", None)
            save()
        return
    print("지금 올릴 승인된 편이 없어요.")


def cmd_hosttest(a):
    """임시 사이트 점검: 각 사이트에 영상을 올리고 받는 주소가 mp4로 열리는지만 본다. Meta(인스타)에는 접속하지 않음."""
    size = os.path.getsize(a.video)
    for name, fn in HOSTS:
        try:
            url = fn(a.video)
            ct, ln = _probe(url)
            ok = "video" in ct and ln == size
            print(f"{name}: {'OK' if ok else '안 맞음'} (형식 {ct}, 크기 {ln}/{size}, 주소 {url[:60]})")
        except Exception as e:
            print(f"{name}: 실패 ({str(e)[:100]})")
        cleanup_hosted()


def main():
    ap = argparse.ArgumentParser(description="넵쮜 릴스 업로더")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check").set_defaults(f=cmd_check)
    sub.add_parser("pagetoken").set_defaults(f=cmd_pagetoken)
    p = sub.add_parser("audio"); p.add_argument("query", nargs="?"); p.add_argument("--limit", type=int, default=15)
    p.add_argument("--links", action="store_true"); p.set_defaults(f=cmd_audio)
    p = sub.add_parser("upload")
    p.add_argument("--video", required=True); p.add_argument("--caption")
    p.add_argument("--audio-id"); p.add_argument("--audio-volume", type=int, default=80)
    p.add_argument("--video-volume", type=int, default=1)
    p.add_argument("--yes", action="store_true"); p.set_defaults(f=cmd_upload)
    p = sub.add_parser("hosttest"); p.add_argument("--video", default="release/napzzi_ep21_ai.mp4"); p.set_defaults(f=cmd_hosttest)
    p = sub.add_parser("next"); p.add_argument("--yes", action="store_true"); p.set_defaults(f=cmd_next)
    a = ap.parse_args()
    a.f(a)
    if AUDIO_MISSING:
        sys.exit(f"게시는 됐지만 음악이 붙지 않았어요: {AUDIO_MISSING} — 확인이 필요해요.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
