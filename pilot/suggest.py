#!/usr/bin/env python3
"""Step 1: seed expansion via Google suggest (YouTube ds=yt and plain Google). Free, no key."""
import json, time, random, sys, os, urllib.parse, urllib.request, datetime
import profiles
OUT = profiles.data_root()   # PROFILE env var selects the genre (see profiles.py)
os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
def fetch(q, yt):
    p = {"client": "firefox", "hl": "en", "gl": "US", "q": q}
    if yt: p["ds"] = "yt"
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode(p)
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.loads(r.read().decode("utf-8", "replace"))[1]
        except Exception as e:
            time.sleep(3 * (attempt + 1))
    return None
def main():
    prefixes = profiles.suggest_prefixes()
    res = {}; fails = 0
    for i, pre in enumerate(prefixes):
        res[pre] = {"yt": fetch(pre, True), "google": fetch(pre, False)}
        if res[pre]["yt"] is None: fails += 1
        time.sleep(0.4 + random.random() * 0.4)
        if i % 50 == 0: print(i, len(prefixes), pre, file=sys.stderr)
    agg = {}
    for pre, r in res.items():
        for src in ("yt", "google"):
            for s in r[src] or []:
                s = s.strip().lower()
                a = agg.setdefault(s, {"query": s, "yt_hits": 0, "google_hits": 0, "prefixes": []})
                a[f"{src}_hits"] += 1
                if pre not in a["prefixes"]: a["prefixes"].append(pre)
    day = datetime.date.today().isoformat()
    out = {"date": day, "profile": profiles.name(), "agg": agg, "fails": fails}
    if os.environ.get("SAVE_RAW"):   # per-prefix raw answers: no script reads them, so off by default (file ~2x smaller)
        out["raw"] = res
    json.dump(out, open(f"{OUT}/suggest_{day}.json", "w"), indent=1)
    print(f"prefixes={len(prefixes)} unique={len(agg)} yt_fails={fails}")
if __name__ == "__main__": main()
