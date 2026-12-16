#!/usr/bin/env python3
"""make_counts.py — regenerate counts.json for the video-library home page.

The home page shows a badge with the number of items in each section. It used to
get those numbers by downloading every section page in full (~2.9 MB). It now
reads counts.json (~500 bytes), so this script has to be run again after any
batch of videos is added, otherwise the badges keep showing old numbers.

    python3 make_counts.py            # writes counts.json next to this script
    python3 make_counts.py --check    # only reports which sections changed

Reads the live home page, takes each section's own data-count-from, data-sel and
data-unit, counts the matching elements in that page, and writes:
    {"_generated": "YYYY-MM-DD", "<section>/": {"n": 123, "unit": "حلقة"}, ...}
Sections that come back empty are left out, and the page falls back to counting
them the old way.
"""
import argparse
import datetime
import json
import re
import sys
import urllib.request

BASE = "https://mo444444444444444-coder.github.io/video-library/"
HOME = BASE


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=45) as r:
        return r.read().decode("utf-8", "ignore")


def sections(home_html):
    pat = re.compile(
        r'<a class="sec"[^>]*data-count-from="([^"]+)"[^>]*data-sel="([^"]+)"[^>]*data-unit="([^"]*)"')
    return pat.findall(home_html)


def count(html, sel):
    if sel.startswith("section"):
        return len(re.findall(r'<section class="ep"', html))
    return len(re.findall(r'<article class="card', html))


def build():
    out = {"_generated": datetime.date.today().isoformat()}
    for url, sel, unit in sections(get(HOME)):
        if "/video-library/" not in url:
            continue
        path = url.split("/video-library/", 1)[1]
        if not path:
            continue
        n = count(get(url), sel)
        if n:
            out[path] = {"n": n, "unit": unit}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="report differences only")
    ap.add_argument("--out", default="counts.json")
    a = ap.parse_args()
    new = build()
    if a.check:
        try:
            old = json.load(open(a.out, encoding="utf-8"))
        except FileNotFoundError:
            print("no existing", a.out)
            return 1
        changed = 0
        for k, v in new.items():
            if k == "_generated":
                continue
            o = old.get(k, {})
            if o.get("n") != v["n"]:
                print(f"{k}: {o.get('n')} -> {v['n']}")
                changed += 1
        print(f"{changed} section(s) changed; counts.json says {old.get('_generated')}")
        return 0 if changed == 0 else 2
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(new, f, ensure_ascii=False, separators=(",", ":"))
    print(f"wrote {a.out}: {len(new) - 1} sections, generated {new['_generated']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
