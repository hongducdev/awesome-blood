#!/usr/bin/env python3
"""Add a Blood repo to the awesome list (source of truth + regen).

Usage:
  python3 scripts/auto_add.py --url URL --name NAME --section KEY --desc-en TEXT [--desc-vi TEXT]

Safe guards: refuses if URL already listed, repo missing .blood files, or required fields missing.
Updates: tools/entries_data.py, tools/i18n/{zh-CN,ja,es,pt-BR}.json, data/*, README*.md.
Does NOT git commit/push.
"""
from __future__ import annotations
import argparse, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENTRIES_PY = os.path.join(ROOT, "tools", "entries_data.py")
DATA_ENTRIES = os.path.join(ROOT, "data", "entries.json")
DATA_REPOS = os.path.join(ROOT, "data", "repos.json")
I18N_DIR = os.path.join(ROOT, "tools", "i18n")

SECTION_ALIASES = {
    "official": "Official", "official — anomaly": "Official", "official - anomaly": "Official",
    "learning": "learning", "học blood": "learning", "learn": "learning",
    "editors": "editors", "editors & ides": "editors", "editor": "editors",
    "tools": "tools", "developer tools": "tools", "dev tools": "tools", "công cụ cho dev": "tools",
    "libraries": "libraries", "library": "libraries", "thư viện": "libraries",
    "db": "db", "databases": "db", "databases & storage": "db", "database": "db", "storage": "db",
    "net": "net", "networking": "net", "networking & infrastructure": "net", "infra": "net", "infrastructure": "net",
    "desktop": "desktop", "apps — desktop": "desktop", "desktop apps": "desktop", "app — desktop": "desktop",
    "mobile": "mobile", "apps — mobile": "mobile", "mobile apps": "mobile",
    "web": "web", "apps — web & browser": "web", "web & browser": "web", "browser": "web",
    "games": "games", "games, graphics & media": "games", "graphics": "games", "media": "games",
    "ai": "ai", "ai & agents": "ai", "agents": "ai",
    "bench": "bench", "benchmarks": "bench", "benchmarks & performance": "bench", "performance": "bench",
    "packaging": "packaging", "packaging & distributions": "packaging", "distributions": "packaging",
    "community": "community", "community & trackers": "community",
    "other": "other", "other awesome lists": "other",
}

# section display labels as they appear in entries_data.py (key -> (en, vi))
SECTION_META = {
    "Official": ("Official — Anomaly", "Chính thức — Anomaly"),
    "learning": ("Learning", "Học Blood"),
    "editors": ("Editors & IDEs", "Editor & IDE"),
    "tools": ("Developer tools", "Công cụ cho dev"),
    "libraries": ("Libraries", "Thư viện"),
    "db": ("Databases & storage", "Database & lưu trữ"),
    "net": ("Networking & infrastructure", "Mạng & hạ tầng"),
    "desktop": ("Apps — desktop", "App — desktop"),
    "mobile": ("Apps — mobile", "App — mobile"),
    "web": ("Apps — web & browser", "App — web & trình duyệt"),
    "games": ("Games, graphics & media", "Game, đồ hoạ & media"),
    "ai": ("AI & agents", "AI & agent"),
    "bench": ("Benchmarks & performance", "Benchmark & hiệu năng"),
    "packaging": ("Packaging & distributions", "Đóng gói & phân phối"),
    "community": ("Community & trackers", "Cộng đồng & theo dõi"),
    "other": ("Other awesome lists", "Awesome list khác"),
}


def norm_url(url: str) -> str:
    return url.strip().rstrip("/").lower()


def repo_full_from_url(url: str) -> str | None:
    m = re.match(r"https?://github\.com/([^/\s]+)/([^/\s#?]+)", url.strip())
    if not m:
        return None
    name = m.group(2)
    if name.endswith(".git"):
        name = name[:-4]
    return f"{m.group(1)}/{name}"


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "awesome-blood-bot", "Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def has_blood_code(full: str) -> tuple[bool, str]:
    try:
        d = fetch_json(f"https://api.github.com/repos/{full}")
    except Exception as e:
        return False, f"repo unreachable: {e}"
    if d.get("archived"):
        return False, "archived"
    branch = d.get("default_branch") or "main"
    try:
        t = fetch_json(f"https://api.github.com/repos/{full}/git/trees/{branch}?recursive=1")
    except Exception as e:
        return False, f"tree unreadable: {e}"
    paths = [x.get("path", "") for x in t.get("tree", []) if x.get("type") == "blob"]
    blood = [p for p in paths if p.lower().endswith(".blood")]
    if blood:
        return True, f"{len(blood)} .blood files"
    return False, "no .blood files"


def load_entries() -> list[dict]:
    if not os.path.exists(DATA_ENTRIES):
        return []
    return json.load(open(DATA_ENTRIES, encoding="utf-8")).get("entries", [])


def resolve_section(raw: str) -> str | None:
    if not raw:
        return None
    k = raw.strip().lower()
    k = re.sub(r"\s+", " ", k)
    if k in SECTION_ALIASES:
        return SECTION_ALIASES[k]
    # try contains
    for alias, key in SECTION_ALIASES.items():
        if alias in k or k in alias:
            return key
    return None


def clean_desc(s: str, limit: int = 160) -> str:
    s = (s or "").strip()
    s = re.sub(r"\s+", " ", s)
    if not s:
        return s
    # ensure terminal period
    if s[-1] not in ".!?。":
        s += "."
    if len(s) > limit:
        # trim at word boundary
        cut = s[: limit - 1].rstrip()
        sp = cut.rfind(" ")
        if sp > 60:
            cut = cut[:sp]
        s = cut.rstrip(" ,;:") + "."
    return s


def ensure_i18n(url: str, descs: dict[str, str]) -> None:
    for lang, fname in [("zh-CN", "zh-CN.json"), ("ja", "ja.json"), ("es", "es.json"), ("pt-BR", "pt-BR.json")]:
        path = os.path.join(I18N_DIR, fname)
        d = json.load(open(path, encoding="utf-8"))
        d.setdefault("desc", {})
        if url not in d["desc"]:
            d["desc"][url] = descs.get(lang) or descs.get("en") or ""
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                json.dump(d, f, ensure_ascii=False, indent=1)
                f.write("\n")


def insert_into_entries_py(name: str, url: str, desc_en: str, desc_vi: str, section_key: str) -> tuple[bool, str]:
    src = open(ENTRIES_PY, encoding="utf-8").read()
    if norm_url(url) in norm_url(src):
        return False, "url already in entries_data.py"

    # find section block: ("key", "EN", "VI", [
    # insert before closing "    ])," of that section
    # We locate the section header tuple start.
    pat = re.compile(r'\n    \("' + re.escape(section_key) + r'",\s*"')
    m = pat.search(src)
    if not m:
        return False, f"section not found: {section_key}"
    # find the matching "    ])," after this point
    # search for lines that are exactly '    ]),' 
    close_pat = re.compile(r"\n    \]\),\n")
    # find the next close after m.start()
    close = None
    for cm in close_pat.finditer(src, m.start()):
        # ensure this close belongs to this section (next section starts after or it's this one)
        # heuristic: the next ('<key>' after m.start() that is < cm.start() would mean nested; but structure is flat
        close = cm
        break
    if not close:
        return False, "section close not found"

    # avoid duplicate by name
    if f'"{url}"' in src:
        return False, "url already present"

    entry = (
        f'        ("{name}", "{url}",\n'
        f'         "{desc_en}",\n'
        f'         "{desc_vi}"),\n'
    )
    new_src = src[:close.start()] + "\n" + entry + src[close.start():]  # keep the close
    # but wait - we inserted before \n    ]), so need to be careful not to double blank line badly
    # Better: insert at close.start()
    new_src = src[:close.start()] + entry + src[close.start():]
    with open(ENTRIES_PY, "w", encoding="utf-8", newline="\n") as f:
        f.write(new_src)
    return True, "inserted"


def update_repos_json(url: str, stars: int | None, license_spdx: str | None) -> None:
    full = repo_full_from_url(url)
    if not full or not os.path.exists(DATA_REPOS):
        return
    d = json.load(open(DATA_REPOS, encoding="utf-8"))
    repos = d.get("repos", [])
    if any((r.get("full") or "").lower() == full.lower() for r in repos):
        return
    repos.append({"full": full, "stars": stars or 0, "license": license_spdx or "NOASSERTION"})
    with open(DATA_REPOS, "w", encoding="utf-8", newline="\n") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--section", required=True)
    ap.add_argument("--desc-en", required=True)
    ap.add_argument("--desc-vi", default="")
    ap.add_argument("--desc-zh-cn", default="")
    ap.add_argument("--desc-ja", default="")
    ap.add_argument("--desc-es", default="")
    ap.add_argument("--desc-pt-br", default="")
    ap.add_argument("--skip-blood-check", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    url = args.url.strip().rstrip("/")
    name = args.name.strip()
    section = resolve_section(args.section)
    if not section:
        print(f"ERROR: unknown section: {args.section}", file=sys.stderr)
        return 2
    if not repo_full_from_url(url):
        print("ERROR: only github.com/owner/repo URLs supported for auto-add", file=sys.stderr)
        return 2
    desc_en = clean_desc(args.desc_en)
    desc_vi = clean_desc(args.desc_vi) or desc_en
    if not name or not desc_en:
        print("ERROR: name and desc-en required", file=sys.stderr)
        return 2

    entries = load_entries()
    if any(norm_url(e.get("url", "")) == norm_url(url) for e in entries):
        print(f"SKIP: already listed: {url}")
        return 0

    full = repo_full_from_url(url)
    meta = {}
    if full:
        try:
            meta = fetch_json(f"https://api.github.com/repos/{full}")
        except Exception as e:
            print(f"WARN: could not fetch repo meta: {e}", file=sys.stderr)
    if not args.skip_blood_check and full:
        ok, note = has_blood_code(full)
        if not ok:
            print(f"ERROR: blood check failed for {full}: {note}", file=sys.stderr)
            return 3
        print(f"blood-check: {note}")

    if args.dry_run:
        print(f"DRY-RUN would add: {name} | {url} | section={section}")
        return 0

    descs = {
        "en": desc_en,
        "vi": desc_vi,
        "zh-CN": clean_desc(args.desc_zh_cn) or desc_en,
        "ja": clean_desc(args.desc_ja) or desc_en,
        "es": clean_desc(args.desc_es) or desc_en,
        "pt-BR": clean_desc(args.desc_pt_br) or desc_en,
    }
    ok, msg = insert_into_entries_py(name, url, desc_en, desc_vi, section)
    if not ok:
        print(f"ERROR: {msg}", file=sys.stderr)
        return 4
    ensure_i18n(url, descs)
    lic = ((meta.get("license") or {}).get("spdx_id")) if isinstance(meta, dict) else None
    stars = meta.get("stargazers_count") if isinstance(meta, dict) else None
    update_repos_json(url, stars, lic)

    # regen
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "export_entries.py")], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout + r.stderr, file=sys.stderr)
        return 5
    r2 = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "gen_readme.py")], cwd=ROOT, capture_output=True, text=True)
    if r2.returncode != 0:
        print(r2.stdout + r2.stderr, file=sys.stderr)
        return 5
    print(f"ADDED: {name} -> {section} ({url})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
