#!/usr/bin/env python3
"""Verify seed tracks via Deezer public search API (keyless); write playlist_seeds.md + seeds_verified.json."""
from concurrent.futures import ThreadPoolExecutor as TPE
import json, re, time, unicodedata, urllib.request, urllib.parse, os
CACHE = "data/deezer_cache.json"; cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def get(q):
    if q in cache: return cache[q]
    u = "https://api.deezer.com/search?limit=25&q=" + urllib.parse.quote(q)
    for i in range(3):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=8))
            if 'error' in d: time.sleep(3); continue
            cache[q] = [{"artist": x["artist"]["name"], "title": x["title"], "title_short": x["title_short"], "album": x["album"]["title"], "rank": x.get("rank", 0)} for x in d.get("data", [])]
            time.sleep(0.15); return cache[q]
        except Exception: time.sleep(2)
    return []
def n(s):
    s = unicodedata.normalize("NFKD", s.lower()); s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("&", " and ").replace("ı", "i"); s = re.sub(r"\bthe\b|\bfeat\.?.*|\bft\..*", " ", s)
    return re.sub(r"[^a-z0-9]+", "", s)
BAD = re.compile(r"karaoke|tribute|cover|instrumental version|made famous|in the style", re.I)
def verify(a, t):
    na, nt = n(a), n(t)
    for q in (f'artist:"{a}" track:"{t}"', f"{a} {t}", f"{t} {a.split(' & ')[0]}"):
        best = None
        for r in get(q):
            ra, rt = n(r["artist"]), n(r["title_short"])
            if not (na and ra and (na in ra or ra in na or na.split('and')[0] == ra.split('and')[0])): continue
            if not (rt == nt or rt.startswith(nt) or nt.startswith(rt) and len(rt) >= 4): continue
            if BAD.search(r["title"] + " " + r["album"]): continue
            score = (rt == nt) * 2 + (not re.search(r"live|remix|edit|version|mix\)", r["title"], re.I)) + r["rank"] / 1e7
            if not best or score > best[0]: best = (score, r)
        if best: return best[1]
    return None
