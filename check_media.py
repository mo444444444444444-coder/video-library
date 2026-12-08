#!/usr/bin/env python3
"""Verify every media link the library points at actually resolves.

Scans all *.html for data-src="..." (the play button) and download hrefs that
point at video-media release assets, then HEAD-checks each unique URL.
Exit 1 if any URL is not 2xx. Run before every push that adds cards.
"""
import re, sys, urllib.request, urllib.error, concurrent.futures, time

ROOT = "."
PAT = re.compile(r'(?:data-src|href)="(https://[^"]+\.(?:mp4|webm|m4v|mp3|ogg))"')

def collect():
    seen = {}
    import pathlib
    for p in pathlib.Path(ROOT).rglob("*.html"):
        if ".git" in p.parts:
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        for m in PAT.finditer(txt):
            seen.setdefault(m.group(1), set()).add(str(p))
    return seen

def head(url, tries=3):
    last = ""
    for i in range(tries):
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "vl-media-check/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.status, r.headers.get("Content-Length") or r.headers.get("Content-Range") or ""
        except urllib.error.HTTPError as e:
            last = "HTTP %s" % e.code
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(2 * (i + 1)); continue
            return e.code, last
        except Exception as e:
            last = type(e).__name__ + ": " + str(e)[:80]
            time.sleep(1.5 * (i + 1))
    return 0, last

def main():
    urls = collect()
    print("unique media urls: %d" % len(urls), flush=True)
    bad = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(head, u): u for u in urls}
        done = 0
        for f in concurrent.futures.as_completed(futs):
            u = futs[f]; code, info = f.result(); done += 1
            if not (isinstance(code, int) and 200 <= code < 300):
                bad.append((u, code, info))
            if done % 100 == 0:
                print("  checked %d/%d" % (done, len(urls)), flush=True)
    if bad:
        print("\nFAILED %d:" % len(bad))
        for u, code, info in sorted(bad):
            print("  %s -> %s (%s)" % (u, code, info))
            print("     pages: %s" % ", ".join(sorted(urls[u])))
        return 1
    print("PASS: all %d media urls return 2xx" % len(urls))
    return 0

if __name__ == "__main__":
    sys.exit(main())
