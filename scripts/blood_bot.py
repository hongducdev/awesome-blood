#!/usr/bin/env python3
"""Awesome Blood maintenance bot.

Two jobs, both idempotent and safe to run from cron:

  find-new   Search GitHub for Blood projects that are not in the list yet.
  review-pr  Review new pull requests: is the proposed project already listed?

Auth: GITHUB_TOKEN (or GH_TOKEN) in the environment, scopes: public_repo (or repo).
      Optional: TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID to also send the report.
      Optional: GITHUB_REPOSITORY (defaults to hongducdev/awesome-blood).

Usage:
    python3 scripts/blood_bot.py find-new [--days 7] [--limit 15] [--dry-run]
    python3 scripts/blood_bot.py review-pr [--dry-run]
    python3 scripts/blood_bot.py all [--dry-run]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

def _load_dotenv() -> None:
    """Pick up KEY=VALUE pairs from <repo>/.env so cron runs need no exported environment."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_load_dotenv()

REPO_SLUG = os.environ.get("GITHUB_REPOSITORY", "hongducdev/awesome-blood")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
API = "https://api.github.com"
MARKER = "<!-- awesome-blood-bot -->"
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "bot-state.json")

ENTRY_RE = re.compile(r"^\s*[-*] \[(?P<name>[^\]]+)\]\((?P<url>https?://[^)\s]+)\)\s*[-–—]\s*(?P<desc>.+?)\s*$")
URL_RE = re.compile(r"https?://[^\s)\]>\"']+")


# ---------------------------------------------------------------- GitHub API
def api(path: str, method: str = "GET", payload: dict | None = None, accept: str | None = None, _retry: int = 3):
    url = path if path.startswith("http") else API + path
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"Accept": accept or "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    for attempt in range(_retry):
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                body = r.read().decode("utf-8", "replace")
                return json.loads(body) if body.strip() else {}
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and attempt < _retry - 1:
                time.sleep(5 * (attempt + 1))
                continue
            detail = e.read().decode("utf-8", "replace")[:300]
            return {"__error__": f"{e.code} {e.reason}: {detail}"}
        except Exception as e:  # network hiccup
            if attempt < _retry - 1:
                time.sleep(3)
                continue
            return {"__error__": repr(e)}
    return {"__error__": "retries exhausted"}


# ---------------------------------------------------------------- list state
def load_readmes() -> dict[str, str]:
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    out = {}
    for name in sorted(os.listdir(root)):
        if name.startswith("README") and name.endswith(".md"):
            with open(os.path.join(root, name), encoding="utf-8") as f:
                out[name] = f.read()
    return out


def known_urls(readmes: dict[str, str]) -> set[str]:
    urls = set()
    for text in readmes.values():
        for u in URL_RE.findall(text):
            urls.add(u.rstrip("/").lower())
    return urls


def norm(url: str) -> str:
    return url.rstrip("/").lower()


def load_state() -> dict:
    try:
        with open(STATE_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(state: dict) -> None:
    try:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=1, sort_keys=True)
    except Exception as e:
        print(f"[warn] cannot write state: {e}", file=sys.stderr)


# ---------------------------------------------------------------- job: find-new
BLOOD_WATCH_SRC = "https://raw.githubusercontent.com/anomalyco/blood-watch/main/data/latest.json"


def _get_json(url: str, timeout: int = 60):
    req = urllib.request.Request(url, headers={"User-Agent": "awesome-blood-bot"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def _looks_like_blood(desc: str, topics: list[str]) -> bool:
    t = {x.lower() for x in topics}
    if "blood" in t or "blood-lang" in t or "bloodlang" in t:
        return True
    d = desc.lower()
    return bool(re.search(r"\bblood\b", d)) and any(k in d for k in ("language", "lang", "written", "written in", "rewritten", "port", "rewrite"))


def find_new(days: int, limit: int, dry_run: bool) -> list[dict]:
    """Candidates come from two sources: the blood-watch tracker (authoritative: it scans
    .blood files) and GitHub repos tagged with the Blood topics."""
    now = dt.datetime.now(dt.timezone.utc)
    cutoff = now - dt.timedelta(days=days)
    since = cutoff.strftime("%Y-%m-%d")
    seen: dict[str, dict] = {}

    # 1) blood-watch: every public repo that contains .blood files
    try:
        bw = _get_json(BLOOD_WATCH_SRC)
        for r in bw.get("repos", []):
            if r.get("group") == "core" or r.get("archived"):
                continue
            desc = (r.get("description") or "").strip()
            if not desc or (r.get("stars") or 0) < 3:
                continue
            if "blood" not in desc.lower() and (r.get("bloodShare") or 0) < 0.5:
                continue
            try:
                created = dt.datetime.fromisoformat(r["createdAt"].replace("Z", "+00:00"))
            except Exception:
                continue
            if created < cutoff:
                continue
            name = r["name"]
            seen[name] = {"full_name": name, "stargazers_count": r.get("stars", 0),
                          "html_url": f"https://github.com/{name}", "description": desc,
                          "created_at": r["createdAt"], "topics": [], "archived": False, "fork": False,
                          "_source": "blood-watch"}
    except Exception as e:
        print(f"[warn] blood-watch fetch failed: {e}", file=sys.stderr)

    # 2) GitHub search on the Blood topics, for repos created inside the window
    for q in (f"topic:blood-lang created:>{since}", f"topic:blood created:>{since}"):
        res = api("/search/repositories?q=" + urllib.parse.quote(q) + "&sort=stars&order=desc&per_page=30")
        if "__error__" in res:
            print(f"[warn] search failed ({q}): {res['__error__']}", file=sys.stderr)
            continue
        for r in res.get("items", []):
            if r.get("archived") or r.get("fork"):
                continue
            if not _looks_like_blood(r.get("description") or "", r.get("topics") or []):
                continue
            seen.setdefault(r["full_name"], {**r, "_source": "github-search"})

    urls = known_urls(load_readmes())
    state = load_state()
    already_reported = set(state.get("reported", []))

    cands = [r for name, r in seen.items()
             if norm(r["html_url"]) not in urls and name not in already_reported]
    cands.sort(key=lambda r: -(r.get("stargazers_count") or 0))
    cands = cands[:limit]

    if cands and not dry_run:
        state["reported"] = sorted(already_reported | {r["full_name"] for r in cands})
        state["last_find_new"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        save_state(state)
    return [
        {"name": r["full_name"], "stars": r.get("stargazers_count") or 0, "url": r["html_url"],
         "desc": (r.get("description") or "").strip()[:160], "created": (r.get("created_at") or "")[:10],
         "source": r.get("_source", "?")}
        for r in cands
    ]


# ---------------------------------------------------------------- job: review-pr
def has_blood_code(full_name: str) -> tuple[bool, str]:
    repo = api(f"/repos/{full_name}")
    if "__error__" in repo:
        return False, f"repository is not reachable ({repo['__error__'][:60]})"
    branch = repo.get("default_branch") or "main"
    tree = api(f"/repos/{full_name}/git/trees/{branch}?recursive=1")
    if "__error__" in tree:
        return True, "could not read the file tree, skipped the .blood check"
    files = tree.get("tree") or []
    blood = [f for f in files if f.get("path", "").lower().endswith(".blood")]
    if blood:
        return True, f"{len(blood)} file .blood"
    return False, "no .blood files found"


def maybe_merge_pr(number: int, dry_run: bool) -> tuple[bool, str]:
    if dry_run:
        return True, "dry-run"
    res = api(f"/repos/{REPO_SLUG}/pulls/{number}/merge", method="PUT",
              payload={"merge_method": "squash"})
    if "__error__" in res:
        return False, str(res["__error__"])[:200]
    sha = res.get("sha") or "merged"
    return True, str(sha)[:12]


def review_pr(number: int, pr: dict, readmes: dict[str, str], dry_run: bool, auto_merge: bool = False) -> dict:
    repo = REPO_SLUG
    files = api(f"/repos/{repo}/pulls/{number}/files?per_page=100")
    if "__error__" in files:
        return {"number": number, "ok": False, "note": f"could not read the PR files ({files['__error__'][:60]})"}

    urls = known_urls(readmes)
    added: list[tuple[str, str, str, str]] = []  # (path, name, url, desc)
    for f in files:
        patch = f.get("patch") or ""
        for line in patch.splitlines():
            if not line.startswith("+") or line.startswith("+++"):
                continue
            m = ENTRY_RE.match(line[1:])
            if m:
                added.append((f.get("filename", "?"), m.group("name"), m.group("url"), m.group("desc")))

    if not added:
        body = (f"{MARKER}\n### 🤖 bot review\n\n"
                "This PR does not add any `- [name](url) - description` entry line, so the bot has nothing to check. "
                "If it is a typo or link fix, ignore this comment.")
        verdict = "no-entry"
        problems: list[str] = []
    else:
        problems = []
        notes = []
        for path, name, url, desc in added:
            if norm(url) in urls:
                problems.append(f"❌ `{url}` **is already in the list** — do not add it again.")
                continue
            if url.startswith("https://github.com/") and url.rstrip("/").count("/") == 4:
                full = "/".join(url.rstrip("/").split("/")[-2:])
                ok, note = has_blood_code(full)
                notes.append(f"`{full}`: {'✅' if ok else '⚠️'} {note}")
                if not ok:
                    problems.append(f"⚠️ `{full}` has no `.blood` files — this list only accepts projects with real Blood code.")
            if not desc.rstrip().endswith("."):
                problems.append(f"⚠️ the description of `{name}` does not end with a period.")
            if len(desc) > 160:
                problems.append(f"⚠️ the description of `{name}` is {len(desc)} characters, keep it under 160.")
        verdict = "changes" if problems else "ok"
        body = f"{MARKER}\n### 🤖 bot review\n\n"
        body += "**Entries added in this PR:**\n" + "\n".join(f"- `{n}` → {u}" for _p, n, u, _d in added) + "\n\n"
        if notes:
            body += "**Repository checks:**\n" + "\n".join(f"- {x}" for x in notes) + "\n\n"
        body += ("**Result:**\n" + "\n".join(f"- {p}" for p in problems) + "\n\n") if problems else "**Result:** ✅ nothing looks wrong.\n\n"
        body += "_Automated check: mechanical rules only._"

    existing = api(f"/repos/{repo}/pulls/{number}/reviews?per_page=100")
    already = isinstance(existing, list) and any(MARKER in (rv.get("body") or "") for rv in existing)
    if already:
        return {"number": number, "verdict": verdict, "commented": False, "note": "already reviewed"}

    merge_note = None
    merged = False
    if not dry_run:
        event = "REQUEST_CHANGES" if verdict == "changes" else "COMMENT"
        res = api(f"/repos/{repo}/pulls/{number}/reviews", method="POST", payload={"body": body, "event": event})
        if "__error__" in res and event == "REQUEST_CHANGES":
            # GitHub refuses REQUEST_CHANGES on your own PR; fall back to a plain review comment
            res = api(f"/repos/{repo}/pulls/{number}/reviews", method="POST", payload={"body": body, "event": "COMMENT"})
        if "__error__" in res:
            return {"number": number, "verdict": verdict, "commented": False, "note": res["__error__"][:120], "merged": False}
    if auto_merge and verdict == "ok" and added and not problems:
        merged, merge_note = maybe_merge_pr(number, dry_run)
        if merged:
            verdict = "merged"
    return {"number": number, "verdict": verdict, "commented": not dry_run, "problems": problems if added else [], "merged": merged, "merge_note": merge_note}


def review_prs(dry_run: bool, auto_merge: bool = False) -> list[dict]:
    prs = api(f"/repos/{REPO_SLUG}/pulls?state=open&per_page=50")
    if "__error__" in prs:
        print(f"[error] list PRs failed: {prs['__error__']}", file=sys.stderr)
        return []
    readmes = load_readmes()
    state = load_state()
    handled = state.get("pr_heads", {})
    out = []
    for pr in prs:
        head = pr["head"]["sha"][:12]
        if handled.get(str(pr["number"])) == head:
            out.append({"number": pr["number"], "verdict": "skipped", "commented": False, "note": "head already reviewed"})
            continue
        r = review_pr(pr["number"], pr, readmes, dry_run, auto_merge=auto_merge)
        out.append(r)
        if not dry_run and r.get("commented"):
            handled[str(pr["number"])] = head
    if not dry_run:
        state["pr_heads"] = handled
        state["last_review_pr"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        save_state(state)
    return out


# ---------------------------------------------------------------- job: review-issues
FORM_FIELDS = {
    "repo": "repository url",
    "name": "short name",
    "section": "best section",
    "desc": "one-line description",
    "checks": "checks",
}


def parse_form(body: str) -> dict:
    """Parse a GitHub issue-form body (## or ### headings) into labelled chunks."""
    parts = re.split(r"^#{2,3}\s*(.+?)\s*$", body or "", flags=re.M)
    out = {}
    for i in range(1, len(parts) - 1, 2):
        out[parts[i].strip().lower()] = parts[i + 1].strip()
    fields = {}
    for key, needle in FORM_FIELDS.items():
        for label, value in out.items():
            if needle in label:
                fields[key] = value.strip()
                break
    # fall back to the first line that looks like a link when the form was not used
    if "repo" not in fields:
        m = URL_RE.search(body or "")
        if m:
            fields["repo"] = m.group(0).rstrip(".,)")
    return fields


def ensure_label(name: str, colour: str, description: str) -> None:
    api(f"/repos/{REPO_SLUG}/labels", method="POST", payload={"name": name, "color": colour, "description": description})


DONE_MARKER = "<!-- awesome-blood-bot:done -->"


def comment_bodies(number: int) -> list[str]:
    res = api(f"/repos/{REPO_SLUG}/issues/{number}/comments?per_page=100")
    return [c.get("body") or "" for c in res] if isinstance(res, list) else []


def add_label(issue: dict, number: int, label: str) -> None:
    current = [l["name"] for l in issue.get("labels", []) if isinstance(l, dict)]
    if label not in current:
        api(f"/repos/{REPO_SLUG}/issues/{number}/labels", method="POST", payload={"labels": [label]})


def _run(cmd: list[str], cwd: str | None = None) -> tuple[int, str]:
    import subprocess
    r = subprocess.run(cmd, cwd=cwd or os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."),
                       capture_output=True, text=True)
    out = (r.stdout or "") + (("\n" + r.stderr) if r.stderr else "")
    return r.returncode, out.strip()


def try_auto_add_issue(fields: dict, url: str, dry_run: bool) -> tuple[bool, str]:
    """Try to add the suggested repo to the list. Returns (ok, message)."""
    name = (fields.get("name") or "").strip().strip("`")
    section = (fields.get("section") or "").strip()
    desc = (fields.get("desc") or "").strip()
    # Fallbacks for free-form issues: infer missing fields.
    if not name:
        full = repo_full(url)
        name = (full.split("/")[-1] if full else "").strip()
    if not desc:
        # fetch repo description
        full = repo_full(url)
        if full:
            try:
                meta = api(f"/repos/{full}")
                desc = ((meta.get("description") or "").strip()) if isinstance(meta, dict) else ""
            except Exception:
                desc = ""
    if not section:
        # default to tools; maintainer can recategorize later
        section = "Developer tools"
    if not (url and name and desc):
        return False, "missing name/description for auto-add (need repo URL + description)"
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    cmd = [sys.executable, os.path.join(root, "scripts", "auto_add.py"),
           "--url", url, "--name", name, "--section", section, "--desc-en", desc]
    if dry_run:
        cmd.append("--dry-run")
    rc, out = _run(cmd, cwd=root)
    if rc != 0:
        return False, (out[-500:] or f"auto_add exit {rc}")
    if dry_run:
        return True, out[-300:] or "dry-run ok"
    # commit + push (rebase to survive races with other cron pushes)
    add = ["git", "add", "tools/entries_data.py", "tools/i18n/zh-CN.json", "tools/i18n/ja.json",
           "tools/i18n/es.json", "tools/i18n/pt-BR.json", "data/entries.json", "data/repos.json",
           "data/i18n/en.json", "data/i18n/vi.json", "data/i18n/zh-CN.json", "data/i18n/ja.json",
           "data/i18n/es.json", "data/i18n/pt-BR.json", "README.md", "README.vi.md", "README.zh-CN.md",
           "README.ja.md", "README.es.md", "README.pt-BR.md"]
    _run(add, cwd=root)
    # only commit if there is something staged
    rc2, _ = _run(["git", "diff", "--cached", "--quiet"], cwd=root)
    msg = f"✨ feat(list): add {name}\n\n- {repo_full(url) or url}\n- closes issue via bot auto-add"
    out3 = ""
    if rc2 != 0:
        rc3, out3 = _run(["git", "commit", "-m", msg], cwd=root)
        if rc3 != 0:
            return False, (out3[-500:] or "git commit failed")
    else:
        # nothing staged — but maybe a previous run already committed locally and failed to push
        rc_ahead, ahead = _run(["git", "rev-list", "--count", "origin/main..HEAD"], cwd=root)
        if rc_ahead != 0 or (ahead.strip().isdigit() and int(ahead.strip()) == 0):
            return True, "already up to date (nothing to commit)"
        out3 = f"reusing local commit(s) ahead={ahead.strip()}"

    def _push():
        return _run(["git", "push", "origin", "main"], cwd=root)

    rc4, out4 = _push()
    if rc4 != 0:
        # race: remote moved (e.g. stats refresh). Rebase and retry once.
        _run(["git", "pull", "--rebase", "--autostash", "origin", "main"], cwd=root)
        rc4, out4 = _push()
    if rc4 != 0:
        return False, ((out3 or "commit ok")[-200:] + " | push failed: " + out4[-300:])
    _, sha = _run(["git", "rev-parse", "--short", "HEAD"], cwd=root)
    return True, f"added and pushed ({sha})"


def repo_full(url: str) -> str | None:
    parts = url.rstrip("/").split("/")
    if len(parts) >= 5 and parts[2] == "github.com":
        return "/".join(parts[-2:])
    return None


def review_issue(issue: dict, readmes: dict[str, str], dry_run: bool, ready: dict, auto_add: bool = False) -> dict:
    number = issue["number"]
    repo = REPO_SLUG
    fields = parse_form(issue.get("body") or "")
    url = (fields.get("repo") or "").split()[0] if fields.get("repo") else ""
    name = (fields.get("name") or "").strip().strip("`")
    desc = (fields.get("desc") or "").strip()
    urls = known_urls(readmes)
    already_listed = bool(url) and norm(url) in urls

    problems: list[str] = []
    notes: list[str] = []

    if not url:
        notes.append("No URL found in the issue body — it was not written with the suggestion form.")
    else:
        if already_listed and not ready.get(str(number)):
            problems.append(f"❌ `{url}` is **already in the list** (the README already links to it).")
        if url.startswith("https://github.com/"):
            parts = url.rstrip("/").split("/")
            if len(parts) >= 5:
                full = "/".join(parts[-2:])
                ok, note = has_blood_code(full)
                notes.append(f"`{full}`: {'✅' if ok else '⚠️'} {note}")
                if not ok:
                    problems.append(f"⚠️ `{full}` has no `.blood` files — the list only takes projects with real Blood code.")
        if not url.startswith("http"):
            problems.append("⚠️ The URL does not look valid.")
    if not name:
        notes.append("No short name given — will infer from repo name.")
    if not desc:
        notes.append("No description given — will use GitHub repo description.")
    else:
        if not desc.endswith("."):
            # auto-fixable
            desc = desc + "."
            fields["desc"] = desc
            notes.append("Description missing final period (auto-fixed).")
        if len(desc) > 160:
            problems.append(f"⚠️ The description is {len(desc)} characters long, keep it under 160.")
    if not fields.get("section"):
        notes.append("No section given — defaulting to Developer tools (maintainer can recategorize).")

    if already_listed and ready.get(str(number)):
        verdict = "added"
    else:
        # auto-add can infer missing name/desc/section; only hard-block real problems
        hard = [p for p in problems if "no `.blood` files" in p or "not look valid" in p or "archived" in p.lower()]
        verdict = "changes" if hard else ("ok" if url else "needs-form")
        # keep non-hard problems as notes in auto-add mode? no: keep problems for visibility

    auto_add_note = ""
    if auto_add and verdict == "ok" and url and not dry_run:
        added_ok, auto_add_note = try_auto_add_issue(fields, url, dry_run=False)
        if added_ok:
            verdict = "auto-added"
            problems = []
        else:
            verdict = "needs-manual"
            problems = list(problems) + [f"⚠️ Auto-add failed: {auto_add_note[:300]}"]
    elif auto_add and verdict == "ok" and url and dry_run:
        added_ok, auto_add_note = try_auto_add_issue(fields, url, dry_run=True)
        notes.append(f"dry-run auto-add: {'ok' if added_ok else 'fail'} — {auto_add_note[:200]}")

    if verdict == "added":
        lines = [DONE_MARKER, "### 🤖 bot review", "",
                 f"✅ **Done** — `{name or url}` is in the list now. Closing this suggestion."]
    elif verdict == "auto-added":
        lines = [DONE_MARKER, "### 🤖 bot review", "",
                 f"✅ **Auto-added** — `{name or url}` passed checks and was added to the list automatically.",
                 f"- Commit/push: {auto_add_note}",
                 "",
                 "_Added by the maintenance bot (no manual maintainer step). If this is wrong, revert the commit._"]
    else:
        lines = [MARKER, "### 🤖 bot review", ""]
        if url:
            lines.append(f"- Suggested repo: {url}")
        if name:
            lines.append(f"- Name: `{name}`")
        if fields.get("section"):
            lines.append(f"- Section: {fields['section']}")
        if desc:
            lines.append(f"- Description: {desc[:200]}")
        lines.append("")
        if notes:
            lines.append("**Checks:**")
            lines += [f"- {n}" for n in notes]
            lines.append("")
        if problems:
            lines.append("**Needs changes:**")
            lines += [f"- {x}" for x in problems]
        elif url:
            lines.append("**Result:** ✅ Ready — a maintainer still has to add it to the README. Closing this issue; the bot will comment \"Done\" once the entry lands.")
        else:
            lines.append("**Result:** ℹ️ This issue does not follow the suggestion form, the bot cannot check it.")
        lines.append("")
        lines.append("_Automated check: mechanical rules only, the maintainer still decides._")
    body = "\n".join(lines)

    existing = comment_bodies(number)
    marker = DONE_MARKER if verdict == "added" else MARKER
    already = any(marker in b for b in existing)

    if not dry_run:
        if verdict == "ok":
            ensure_label("bot: ready", "1f883d", "Bot found no problem, maintainer can add it")
            add_label(issue, number, "bot: ready")
            ready[str(number)] = True
        elif verdict in ("changes", "needs-manual"):
            ensure_label("bot: needs changes", "d93f0b", "Bot found problems to fix first")
            add_label(issue, number, "bot: needs changes")
        elif verdict in ("added", "auto-added"):
            ensure_label("bot: added", "0e8a16", "Added to the list, closed by the bot")
            add_label(issue, number, "bot: added")
        if not already:
            res = api(f"/repos/{repo}/issues/{number}/comments", method="POST", payload={"body": body})
            if "__error__" in res:
                return {"number": number, "verdict": verdict, "commented": False, "note": res["__error__"][:120]}
        if verdict == "auto-added":
            api(f"/repos/{repo}/issues/{number}", method="PATCH",
                payload={"state": "closed", "state_reason": "completed"})
            ready.pop(str(number), None)
        elif verdict in ("ok", "changes", "needs-manual"):
            # The bot has said everything it can: close the issue, the maintainer reopens if needed.
            api(f"/repos/{repo}/issues/{number}", method="PATCH",
                payload={"state": "closed",
                         "state_reason": "completed" if verdict == "ok" else "not_planned"})
        if verdict == "added":
            api(f"/repos/{repo}/issues/{number}", method="PATCH",
                payload={"state": "closed", "state_reason": "completed"})
            ready.pop(str(number), None)
    return {"number": number, "verdict": verdict, "commented": not dry_run and not already, "problems": problems}


def sweep_added(dry_run: bool, readmes: dict[str, str]) -> list[dict]:
    """Closed issues we approved: tick them off once the entry is in the README."""
    res = api(f"/repos/{REPO_SLUG}/issues?state=closed&labels=bot%3A%20ready&per_page=50&sort=updated&direction=desc")
    if not isinstance(res, list):
        return []
    urls = known_urls(readmes)
    out: list[dict] = []
    for issue in res:
        if issue.get("pull_request"):
            continue
        labels = [l["name"] for l in issue.get("labels", []) if isinstance(l, dict)]
        if "bot: added" in labels:
            continue
        fields = parse_form(issue.get("body") or "")
        url = (fields.get("repo") or "").split()[0] if fields.get("repo") else ""
        if not url or norm(url) not in urls:
            continue
        name = (fields.get("name") or "").strip().strip("`")
        if dry_run:
            out.append({"number": issue["number"], "verdict": "added", "commented": False})
            continue
        existing = comment_bodies(issue["number"])
        if not any(DONE_MARKER in b for b in existing):
            body = "\n".join([DONE_MARKER, "### 🤖 bot review", "",
                               f"✅ **Done** — `{name or url}` is in the list now. Closing this suggestion."])
            api(f"/repos/{REPO_SLUG}/issues/{issue['number']}/comments", method="POST", payload={"body": body})
        ensure_label("bot: added", "0e8a16", "Added to the list, closed by the bot")
        add_label(issue, issue["number"], "bot: added")
        out.append({"number": issue["number"], "verdict": "added", "commented": True})
    return out


def review_issues(dry_run: bool, auto_add: bool = False) -> list[dict]:
    issues = api(f"/repos/{REPO_SLUG}/issues?state=open&per_page=50")
    if isinstance(issues, dict) and "__error__" in issues:
        print(f"[error] list issues failed: {issues['__error__']}", file=sys.stderr)
        return []
    readmes = load_readmes()
    state = load_state()
    seen = state.get("issue_state", {})
    ready = state.get("issue_ready", {})
    out = []
    for issue in issues:
        if issue.get("pull_request"):
            continue
        if (issue.get("user") or {}).get("type") == "Bot" or (issue.get("user") or {}).get("login") == REPO_SLUG.split("/")[0]:
            # our own issues still get reviewed if they look like a suggestion, so no skip here
            pass
        num = str(issue["number"])
        stamp = issue.get("updated_at", "")
        if seen.get(num) == stamp:
            out.append({"number": issue["number"], "verdict": "skipped", "commented": False, "note": "issue unchanged"})
            continue
        r = review_issue(issue, readmes, dry_run, ready, auto_add=auto_add)
        out.append(r)
        if not dry_run:
            seen[num] = stamp
    out.extend(sweep_added(dry_run, readmes))
    if not dry_run:
        state["issue_state"] = seen
        state["issue_ready"] = ready
        state["last_review_issues"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        save_state(state)
    return out


# ---------------------------------------------------------------- job: check-links
SKIP_HOSTS = ("x.com", "twitter.com", "img.shields.io", "awesome.re")


def check_links() -> dict:
    """Human-free replacement for the lychee GitHub Action: verify every URL in every README."""
    import concurrent.futures

    urls: set[str] = set()
    for text in load_readmes().values():
        for u in URL_RE.findall(text):
            urls.add(u.rstrip(".,);"))
    targets = sorted(u for u in urls if not any(h in u for h in SKIP_HOSTS))

    def probe(u: str) -> tuple[str, str]:
        req = urllib.request.Request(u, method="GET", headers={"User-Agent": "Mozilla/5.0 (awesome-blood-bot)"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return u, str(r.status)
        except urllib.error.HTTPError as e:
            return u, str(e.code)
        except Exception as e:
            return u, type(e).__name__

    bad = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
        for u, code in pool.map(probe, targets):
            ok = code.isdigit() and 200 <= int(code) < 400
            if not ok:
                bad.append({"url": u, "code": code})
    return {"checked": len(targets), "failed": bad}


# ---------------------------------------------------------------- report
def notify(text: str) -> None:
    token, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat:
        return
    payload = urllib.parse.urlencode({"chat_id": chat, "text": text[:3900], "disable_web_page_preview": "true"}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=payload)
    try:
        urllib.request.urlopen(req, timeout=30).read()
    except Exception as e:
        print(f"[warn] telegram: {e}", file=sys.stderr)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("job", choices=["find-new", "review-pr", "review-issues", "check-links", "all"])
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--limit", type=int, default=15)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-notify", action="store_true", help="skip the built-in telegram send; the caller delivers")
    ap.add_argument("--auto-add", action="store_true", help="auto-add valid issue suggestions to the list, commit and push")
    ap.add_argument("--auto-merge", action="store_true", help="auto-merge PRs that pass bot review")
    args = ap.parse_args()

    if not TOKEN:
        print("GITHUB_TOKEN/GH_TOKEN is empty", file=sys.stderr)
        return 2

    report: dict = {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "repo": REPO_SLUG}
    lines = [f"🩸 awesome-blood bot — {report['generated_at']}"]

    if args.job in ("find-new", "all"):
        cands = find_new(args.days, args.limit, args.dry_run)
        report["new_projects"] = cands
        lines.append(f"\nNew Blood projects not in the list yet ({len(cands)}):")
        for c in cands:
            lines.append(f"- {c['name']} ({c['stars']}★, {c['created']}) — {c['desc'][:90]}")
        if not cands:
            lines.append("- (none)")

    if args.job in ("review-pr", "all"):
        reviews = review_prs(args.dry_run, auto_merge=args.auto_merge)
        report["pr_reviews"] = reviews
        lines.append(f"\nOpen PRs: {len(reviews)}")
        for r in reviews:
            lines.append(f"- #{r['number']}: {r.get('verdict')} · commented={r.get('commented')}" + (f" · {r.get('note')}" if r.get("note") else ""))

    if args.job in ("review-issues", "all"):
        revs = review_issues(args.dry_run, auto_add=args.auto_add)
        report["issue_reviews"] = revs
        lines.append(f"\nOpen issues: {len(revs)}")
        for r in revs:
            lines.append(f"- #{r['number']}: {r.get('verdict')} · commented={r.get('commented')}" + (f" · {r.get('note')}" if r.get("note") else ""))

    if args.job in ("check-links", "all"):
        links = check_links()
        report["links"] = links
        lines.append(f"\nLinks: {links['checked']} checked, {len(links['failed'])} failed")
        for b in links["failed"]:
            lines.append(f"- {b['code']} {b['url']}")

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
    else:
        print("\n".join(lines))
    if not args.no_notify:
        notify("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
