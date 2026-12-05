"""승인 요청(이슈)과 승인 처리. GitHub Actions 안에서만 쓴다. GH_TOKEN, GITHUB_REPOSITORY 환경변수 필요.

  python tools/approval.py request <EP>          # auto-ep<EP> 결과로 승인 요청 이슈 만들기
  python tools/approval.py comment               # 이슈 댓글 처리 (승인 / 다시 + 고칠 점 / 취소)
  python tools/approval.py inbox <파일...>       # Claude 대화에서 올린 inbox/epN.txt 처리
"""
import json, os, re, subprocess, sys, urllib.request
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
REPO = os.environ.get("GITHUB_REPOSITORY", "pdaejun123-sys/napzzi-render")
TOK = os.environ.get("GH_TOKEN", "")
RAW = f"https://raw.githubusercontent.com/{REPO}"
OK = re.compile(r"^\s*(승인|ㅇㅇ|ㅇㅋ|ok|오케이|올려|ㄱㄱ|좋아)", re.I)
REDO = re.compile(r"^\s*(다시|수정|고쳐)", re.I)
CANCEL = re.compile(r"^\s*(취소|멈춰|보류)", re.I)


def api(method, path, body=None):
    req = urllib.request.Request(f"https://api.github.com/repos/{REPO}{path}", method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": f"Bearer {TOK}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        t = r.read()
        return json.loads(t) if t else {}


def raw(branch, name):
    if os.path.exists(os.path.join("out", name)) and os.environ.get("USE_LOCAL_OUT"):
        return open(os.path.join("out", name), encoding="utf-8").read()  # 방금 만든 결과(원격 캐시 피함)
    with urllib.request.urlopen(f"{RAW}/{branch}/{name}", timeout=30) as r:
        return r.read().decode("utf-8")


def next_slot(now=None):
    """승인 시각 기준 다음 게시 시각(18:30, 2026-12-05 12시에서 변경). 18:00 전이면 오늘, 아니면 내일. not_before는 18:20."""
    now = now or datetime.now(KST)
    day = now.date() if now.hour * 60 + now.minute < 18 * 60 else now.date() + timedelta(days=1)
    return f"{day.isoformat()} 18:20"


def request(ep):
    br = f"auto-ep{ep}"
    meta = json.loads(raw(br, "meta.json"))
    plan = raw(br, "plan.md")
    three = "\n".join(l for l in plan.splitlines() if l.startswith(("- 콘티:", "- 캡션:", "- 노래:")))
    body = (f"![콘티]({RAW}/{br}/ep{ep}_stills.png)\n\n{three}\n\n"
            f"[영상 보기](https://github.com/{REPO}/raw/{br}/{meta['video']})\n\n---\n"
            "댓글로 답해 주세요.\n- **승인** (또는 ㅇㅇ, 올려) → 다음 18시 30분 게시 대기\n"
            "- **다시 + 고칠 점** (예: 다시 팀장님 표정 더 웃게) → 고쳐서 새로 만듦\n- **취소** → 이 편 버림")
    for it in api("GET", "/issues?state=open&labels=approval&per_page=50"):
        if it["title"].startswith(f"[승인 요청] EP{ep} "):
            api("PATCH", f"/issues/{it['number']}", {"state": "closed"})  # 같은 편 예전 요청은 닫음
    r = api("POST", "/issues", {"title": f"[승인 요청] EP{ep} {meta['title']}", "body": body, "labels": ["approval"]})
    print("승인 요청:", r["html_url"])


def git(*a):
    subprocess.run(["git", *a], check=True)


def find_issue(ep):
    for it in api("GET", "/issues?state=open&labels=approval&per_page=50"):
        if it["title"].startswith(f"[승인 요청] EP{ep} "):
            return it["number"]
    return None


def say(n, body, close=False):
    print(body)
    if n is None:
        return
    api("POST", f"/issues/{n}/comments", {"body": body})
    if close:
        api("PATCH", f"/issues/{n}", {"state": "closed"})


def handle(ep, text, n, via=""):
    """승인 / 다시 + 고칠 점 / 취소 처리. n = 승인 요청 이슈 번호(없으면 None)."""
    br = f"auto-ep{ep}"
    if OK.match(text):
        if os.path.exists(f"approved/ep{ep}.json"):
            say(n, "이미 승인된 편이에요.", close=True)
            return
        meta = json.loads(raw(br, "meta.json"))
        slot = next_slot()
        rec = {"id": f"EP{ep}", "ep": ep, "branch": br, "video": meta["video"], "caption_file": "caption.txt",
               "audio_id": str(meta["audio_id"]), "song": meta.get("song"), "title": meta["title"],
               "not_before": slot, "approved_at": datetime.now(KST).strftime("%Y-%m-%d %H:%M")}
        os.makedirs("approved", exist_ok=True)
        json.dump(rec, open(f"approved/ep{ep}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        open("docs/used_topics.md", "a", encoding="utf-8").write(f"- {meta['title']}\n")
        open("docs/used_songs.txt", "a", encoding="utf-8").write(f"{meta['audio_id']}\n")
        last = int(open("docs/last_ep.txt").read().strip() or 0)
        open("docs/last_ep.txt", "w").write(f"{max(last, ep)}\n")
        git("add", "approved", "docs")
        git("commit", "-q", "-m", f"EP{ep} 승인{via}")
        git("pull", "-q", "--rebase", "origin", "main")
        git("push", "-q", "origin", "HEAD:main")
        say(n, f"승인됨{via}. **{slot[:10]} 18시 30분**에 게시됩니다. 멈추려면 '취소'라고 답해 주세요.", close=True)
    elif CANCEL.match(text):
        if os.path.exists(f"approved/ep{ep}.json"):
            os.remove(f"approved/ep{ep}.json")
            git("add", "-A", "approved")
            git("commit", "-q", "-m", f"EP{ep} 승인 취소{via}")
            git("pull", "-q", "--rebase", "origin", "main")
            git("push", "-q", "origin", "HEAD:main")
        say(n, f"취소했어요{via}. 이 편은 올라가지 않습니다.", close=True)
    elif REDO.match(text):
        fb = REDO.sub("", text, count=1).strip() or "전체적으로 더 다듬기"
        api("POST", "/actions/workflows/auto-episode.yml/dispatches",
            {"ref": "main", "inputs": {"ep": str(ep), "feedback": fb[:500]}})
        say(n, f"고쳐서 다시 만들게요{via}: \"{fb[:200]}\" (5~10분 뒤 새 승인 요청이 옵니다)")
    else:
        print("명령이 아닌 내용 → 무시")


def comment():
    ev = json.load(open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8"))
    issue, c = ev["issue"], ev["comment"]
    m = re.match(r"\[승인 요청\] EP(\d+) ", issue["title"])
    if not m or c["user"]["login"] != REPO.split("/")[0]:
        print("대표 댓글이 아니거나 승인 요청 이슈가 아님 → 무시")
        return
    handle(int(m[1]), c["body"].strip(), issue["number"])


def inbox(files):
    """Claude 대화에서 올린 답장 파일(inbox/epN.txt, 내용 = 승인 / 다시 ... / 취소) 처리. INBOX_SHA = 올린 커밋."""
    if not files:  # 워크플로에서는 push 이벤트의 커밋 목록에서 찾는다
        ev = json.load(open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8"))
        files = sorted({f for c in ev.get("commits", []) for f in c.get("added", []) + c.get("modified", [])})
        print("답장 파일:", [f for f in files if f.startswith("inbox/ep")])
    for f in files:
        m = re.search(r"inbox/ep(\d+)\.txt$", f)
        if not m:
            continue
        ep = int(m[1])
        text = subprocess.run(["git", "show", f"{os.environ['INBOX_SHA']}:{f}"], capture_output=True,
                              text=True, encoding="utf-8").stdout
        text = "\n".join(l for l in text.splitlines() if not l.startswith("#")).strip()  # '# 시각' 줄은 무시
        if not text:
            continue
        print(f"EP{ep}: {text[:80]}")
        handle(ep, text, find_issue(ep), via=" (Claude에서 답함)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    {"request": lambda: request(int(sys.argv[2])), "comment": comment,
     "inbox": lambda: inbox(sys.argv[2:])}[sys.argv[1]]()
