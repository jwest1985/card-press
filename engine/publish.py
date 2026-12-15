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
import checks  # noqa: E402
import fresh
import unique  # noqa: E402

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
    # MANDATORY TRIPLE CHECK (user rule, Dec 14, forever): no pin goes out unless all three checks are recorded at its current version
    #   auto  = every automatic check in build.py passed
    #   read  = the pin image was read like a human: the hook works, every line is plain, proper English, nothing covered or cut off
    #   match = picture, headline, subline, title, description, alt text and product page all say the same thing
    missing = []
    for q in week["pins"]:
        if checks.is_posted(q):   # by the clock in Toronto time: overnight pins are checked like any other
            continue
        c, v = q.get("checks", {}), q.get("v", 1)
        gaps = [k for k in ("auto", "read", "match") if c.get(k) != v]
        if gaps:
            missing.append(f"{q['id']} ({'/'.join(gaps)})")
    if missing:
        sys.exit("Triple check not complete, nothing published: " + ", ".join(missing))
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
        v = p.get("v", 1)
        name = f"{week['week']}-{p['id']}.png" if v == 1 else f"{week['week']}-{p['id']}-v{v}.png"  # never overwrite an old image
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
    prints = {p["id"]: fresh.fingerprint(os.path.join(out, f"{p['id']}.png")) for p in week["pins"]}
    fresh.record(week, prints)
    unique.record(week, prints, out)   # every design goes in the register for good
    cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
    plan = []
    for p in week["pins"]:
        if p.get("buffer_id"):
            if p.get("v", 1) > 1 and p.get("swapped_v") != p["v"]:   # redesigned: swap the image in the existing Buffer post
                plan.append({"id": p["id"], "edit": p["buffer_id"], "image": p["image_url"], "alt": p["alt"],
                             "title": p["title"], "link": p["link"], "board": cfg["boards"].get(p["board"], p["board"]),
                             "dueAt": due_at(p["when"], cfg["timezone"])})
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
