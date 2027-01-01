#!/usr/bin/env python3
"""One run for the Hermes cron on the VPS: refresh stats, review PRs, find new projects.

Replaces the old GitHub Actions workflows (self-hosted, no Actions minutes):

  * scripts/update_pulse.py   -> refresh README stats + fresh list, commit and push if changed
  * scripts/blood_bot.py      -> review open PRs, find new Blood projects (Telegram report if configured)
  * weekly (Monday)           -> check every link in every README

Environment: GITHUB_TOKEN (or GH_TOKEN); optional TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID.

    python3 scripts/cron_daily.py [--all-links]
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import json
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable or "python3"


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, **kw)


def git(*args: str) -> subprocess.CompletedProcess:
    return run(["git", *args])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--all-links", action="store_true", help="run the link check regardless of weekday")
    args = ap.parse_args()

    git("pull", "--ff-only", "--quiet")
    report: list[str] = []
    now = dt.datetime.now()

    # 1) stats: once a day (the 00:00 run), so the repo does not get four commits a day
    if now.hour == 0 or args.all_links:
        r = run([PY, "scripts/update_pulse.py"])
    if now.hour == 0 and git("diff", "--quiet").returncode != 0:
        git("add", *[f for f in os.listdir(ROOT) if f.startswith("README") and f.endswith(".md")])
        c = git("commit", "-m", "🔧 chore(stats): refresh the ecosystem pulse and fresh list")
        p = git("push", "--quiet")
        sha = git("rev-parse", "--short", "HEAD").stdout.strip()
        report.append(f"📊 stats refreshed and pushed ({sha}) push_rc={p.returncode}")

    # 2) PR review (+ auto-merge clean PRs)
    r = run([PY, "scripts/blood_bot.py", "review-pr", "--auto-merge", "--json", "--no-notify"])
    try:
        data = json.loads(r.stdout[r.stdout.index("{"):])
    except Exception:
        data = {}
        report.append("⚠️ review-pr: " + (r.stdout or r.stderr).strip()[:400])
    for rv in data.get("pr_reviews", []):
        if rv.get("verdict") not in ("skipped",):
            report.append(f"🔎 PR #{rv['number']}: {rv.get('verdict')} (commented={rv.get('commented')}) " + "; ".join(rv.get("problems", [])[:3]))

    # 2b) issue suggestions (auto-add valid ones, commit+push handled inside bot)
    r = run([PY, "scripts/blood_bot.py", "review-issues", "--auto-add", "--json", "--no-notify"])
    try:
        data = json.loads(r.stdout[r.stdout.index("{"):])
    except Exception:
        data = {}
        report.append("⚠️ review-issues: " + (r.stdout or r.stderr).strip()[:400])
    for rv in data.get("issue_reviews", []):
        if rv.get("verdict") not in ("skipped",):
            report.append(f"🧾 issue #{rv['number']}: {rv.get('verdict')} (commented={rv.get('commented')}) " + "; ".join(rv.get("problems", [])[:3]))

    # 3) new projects
    r = run([PY, "scripts/blood_bot.py", "find-new", "--json", "--no-notify"])
    try:
        data = json.loads(r.stdout[r.stdout.index("{"):])
    except Exception:
        data = {}
        report.append("⚠️ find-new: " + (r.stdout or r.stderr).strip()[:400])
    newp = data.get("new_projects", [])
    if newp:
        report.append(f"🩸 new Blood projects not in the list yet ({len(newp)}):")
        report += [f"- {c['name']} ({c['stars']}★) — {c['desc'][:90]}" for c in newp]

    # 4) links, once a week
    if args.all_links or (now.weekday() == 0 and now.hour < 8):
        r = run([PY, "scripts/blood_bot.py", "check-links", "--json", "--no-notify"])
        try:
            data = json.loads(r.stdout[r.stdout.index("{"):])
        except Exception:
            data = {}
            report.append("⚠️ check-links: " + (r.stdout or r.stderr).strip()[:400])
        links = data.get("links", {})
        if links:
            report.append(f"🔗 links checked: {links.get('checked')}, failed: {len(links.get('failed', []))}")
            report += [f"- {b['code']} {b['url']}" for b in links.get("failed", [])[:10]]

    # silent run when nothing needs attention (hermes treats empty stdout as no message)
    if report:
        print("🩸 awesome-blood maintenance")
        print("\n".join(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
