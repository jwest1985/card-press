"""After you approve a week: put its pin images on the repo's `images` branch (links that never expire)
and print the list of posts to schedule in Buffer.

python engine/publish.py weeks/2026-12-07.json

Refuses to run unless the week is marked "approved": true and its last build had no failures.
Images are only ever added, never removed, so pins already in Buffer always keep their picture.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, HERE if 'HERE' in dir() else os.path.dirname(os.path.abspath(__file__)))
import fresh  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def git(*args, cwd):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def repo_slug():
    url = git("remote", "get-url", "origin", cwd=ROOT)
    slug = url.split("github.com/")[-1].removesuffix(".git")
    return slug


def due_at(when, tz):
    """'2026-12-08 19:40' in the account time zone -> ISO 8601 with the right UTC offset, for Buffer customScheduled."""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    return datetime.fromisoformat(when).replace(tzinfo=ZoneInfo(tz)).isoformat()


def main(path):
    week = json.load(open(path, encoding="utf-8"))
    out = os.path.join(ROOT, "out", week["week"])
    report = json.load(open(os.path.join(out, "report.json"), encoding="utf-8"))
    fails = [i for i in report["issues"] if i["level"] == "fail"]
    if not week.get("approved"):
        sys.exit("This week isn't approved yet: set \"approved\": true once you've OK'd the review page.")
    if fails:
        sys.exit(f"The last build had {len(fails)} failed check(s); fix them and run build.py again.")
    slug = repo_slug()
    tmp = tempfile.mkdtemp()
    origin = git("remote", "get-url", "origin", cwd=ROOT)
    try:
        git("clone", "-q", "--depth", "1", "--branch", "images", origin, tmp, cwd=ROOT)
    except subprocess.CalledProcessError:  # first time: start the images branch
        git("init", "-q", cwd=tmp); git("checkout", "-q", "-b", "images", cwd=tmp)
        git("remote", "add", "origin", origin, cwd=tmp)
    added = []
    for p in week["pins"]:
        name = f"{week['week']}-{p['id']}.png"
        dest = os.path.join(tmp, name)
        if os.path.exists(dest):
            print("already published:", name)
        else:
            shutil.copy(os.path.join(out, f"{p['id']}.png"), dest)
            added.append(name)
        p["image_url"] = f"https://raw.githubusercontent.com/{slug}/images/{name}"
    if added:
        git("add", *added, cwd=tmp)
        git("-c", "user.name=pin-bot", "-c", "user.email=pin-bot@users.noreply.github.com", "commit", "-qm",
            f"images for {week['week']}\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_011j9kNW2u9igwmonLJQtpQR", cwd=tmp)
        git("push", "-q", "origin", "images", cwd=tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(week, f, indent=1, ensure_ascii=False)
    print(f"published {len(added)} new image(s)")
    # remember these pins so every future pin is checked against them
    fresh.record(week, {p["id"]: fresh.fingerprint(os.path.join(out, f"{p['id']}.png")) for p in week["pins"]})
    cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
    plan = []
    for p in week["pins"]:
        if p.get("buffer_id"):
            continue
        plan.append({"id": p["id"], "channel": cfg["buffer"]["pinterest_channel"], "image": p["image_url"], "alt": p["alt"],
                     "title": p["title"], "text": p["description"], "link": p["link"],
                     "board": cfg["boards"].get(p["board"], p["board"]), "dueAt": due_at(p["when"], cfg["timezone"])})
    for t in week.get("threads", []):
        if not t.get("buffer_id"):
            plan.append({"id": t["id"], "channel": cfg["buffer"]["threads_channel"], "text": t["text"]})
    print(json.dumps(plan, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1])
