#!/usr/bin/env python3
"""Step 1: seed expansion via Google suggest (YouTube ds=yt and plain Google). Free, no key."""
import json, time, random, string, sys, os, urllib.parse, urllib.request, datetime
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(OUT, exist_ok=True)
UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
BASES = ["downtempo", "trip hop", "triphop", "downtempo mix", "trip hop mix", "trip hop playlist",
         "downtempo playlist", "late night trip hop", "downtempo music", "chill trip hop"]
MODS = ["for", "vibes", "chill", "dark", "jazz", "study", "night", "rain", "cafe", "lounge", "deep",
        "ambient", "psychedelic", "90s", "female vocals", "relaxing", "sleep", "work", "focus", "noir",
        "cinematic", "melancholic", "sad", "smoky", "bar", "summer", "sunset", "mellow"]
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
    prefixes = []
    for b in BASES:
        prefixes.append(b)
        prefixes += [f"{b} {c}" for c in string.ascii_lowercase]
    for g in ["downtempo", "trip hop"]:
        prefixes += [f"{g} {m}" for m in MODS] + [f"{m} {g}" for m in MODS]
    prefixes += ["downtempo for", "trip hop for", "music like massive attack", "music like portishead",
                 "songs like teardrop", "bristol sound", "dark jazz", "nu jazz downtempo", "chillout lounge"]
    prefixes = list(dict.fromkeys(prefixes))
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
    json.dump({"date": day, "raw": res, "agg": agg, "fails": fails}, open(f"{OUT}/suggest_{day}.json", "w"), indent=1)
    print(f"prefixes={len(prefixes)} unique={len(agg)} yt_fails={fails}")
if __name__ == "__main__": main()
