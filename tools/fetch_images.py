#!/usr/bin/env python3
"""Fetch one hero image per guide.

Reads data/queries.tsv (slug<TAB>query), searches with /opt/hatch/bin/image-search,
downloads the best candidate with curl (HEAD preflight, Referer header), verifies
it is a real image, converts to JPEG (max width 1200) with Pillow, and saves it as
assets/images/<slug>.jpg.

Usage: python3 tools/fetch_images.py [--all]
  default: only fetch images that are missing
  --all:   re-fetch everything
Run with a Python that has Pillow, e.g. the CGI venv:
  ~/workspace/drelguindy/cgi-short/venv/bin/python tools/fetch_images.py
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(ROOT, "assets", "images")
QUERIES = os.path.join(ROOT, "data", "queries.tsv")
UA = "Mozilla/5.0"


def search(query):
    try:
        out = subprocess.run(
            ["/opt/hatch/bin/image-search", query, "--max-results", "5"],
            capture_output=True, text=True, timeout=60)
        d = json.loads(out.stdout)
    except Exception:
        return []
    urls = []
    for r in d.get("results", []):
        u = r.get("media_url")
        if u and u.startswith("https://"):
            urls.append(u)
    # prefer simple URLs without a query string, then shorter ones
    urls.sort(key=lambda u: ("?" in u, len(u)))
    return urls


def fetch(url, dest):
    tmp = dest + ".tmp"
    try:
        h = subprocess.run(
            ["curl", "-fsSLI", "-A", UA,
             "-H", "Accept: image/png,image/jpeg,image/gif,image/webp,image/*;q=0.5",
             "-H", "Referer: https://www.google.com/", url],
            capture_output=True, timeout=30)
    except Exception:
        return False
    if h.returncode != 0:
        return False
    try:
        g = subprocess.run(
            ["curl", "-fsSL", "--connect-timeout", "10", "--max-time", "60",
             "-A", UA, "-H", "Referer: https://www.google.com/",
             "-o", tmp, url],
            capture_output=True, timeout=70)
    except Exception:
        return False
    if g.returncode != 0:
        return False
    f = subprocess.run(["file", tmp], capture_output=True, text=True)
    if "image" not in f.stdout.lower():
        try:
            os.remove(tmp)
        except OSError:
            pass
        return False
    try:
        from PIL import Image
        im = Image.open(tmp).convert("RGB")
        im.thumbnail((1200, 1200))
        im.save(dest, "JPEG", quality=82)
        os.remove(tmp)
    except Exception:
        return False
    return os.path.exists(dest) and os.path.getsize(dest) > 5000


def main():
    only_missing = "--all" not in sys.argv
    os.makedirs(IMG_DIR, exist_ok=True)
    rows = [l.rstrip("\n").split("\t") for l in open(QUERIES, encoding="utf-8") if l.strip()]
    ok = fail = 0
    missing = []
    for slug, q in rows:
        dest = os.path.join(IMG_DIR, slug + ".jpg")
        if only_missing and os.path.exists(dest) and os.path.getsize(dest) > 5000:
            ok += 1
            continue
        done = False
        for url in search(q):
            if fetch(url, dest):
                done = True
                break
        if done:
            ok += 1
            print("OK", slug, flush=True)
        else:
            fail += 1
            missing.append(slug)
            print("FAIL", slug, flush=True)
    print("done ok={} fail={}".format(ok, fail))
    if missing:
        print("missing: " + ",".join(missing))


if __name__ == "__main__":
    main()
