#!/usr/bin/env python3
"""Verify seed tracks via Deezer public search API (keyless); write playlist_seeds.md + seeds_verified.json."""
import json, re
from concurrent.futures import ThreadPoolExecutor as TPE
from seeds_candidates import CL, SEVEN
from seeds_lib import CACHE, cache, verify   # Deezer arama/eşleştirme tek yerde: seeds_lib.py
out = {"lists": [], "dropped": []}; total = ok = 0
for cl, vids in CL.items():
    for vid, title, tracks in vids:
        good = []
        with TPE(6) as ex: res = list(ex.map(lambda x: verify(*x), tracks))
        print(vid, sum(1 for r in res if r), "/", len(tracks), flush=True); json.dump(cache, open(CACHE, "w"))
        for (a, t), r in zip(tracks, res):
            total += 1
            if r: ok += 1; good.append(f"{r['artist']} - {r['title_short']}")
            else: out["dropped"].append(f"{vid}: {a} - {t}")
        seen = []; [seen.append(g) for g in good if g not in seen]
        out["lists"].append({"cluster": cl, "id": vid, "title": title, "tracks": seen[:15], "candidates": len(tracks), "verified": len(seen)})
# Seven Beats: given tracklist
raw = json.load(open("candidates_tracklists.json"))["bonus_real_artist"]
sb = next(r for r in raw if r["id"] == SEVEN[0]); good = []
for line in sb["tracks"]:
    s = re.sub(r"^\S+\s+\d+\.\.", "", line); a, t = s.split(" - ", 1); t0 = re.sub(r"\s*\[.*?\]", "", t)
    total += 1; r = verify(a, t0)
    if r: ok += 1; good.append(s)   # keep as given (incl. remix tag) per brief
    else: out["dropped"].append(f"{SEVEN[0]}: {s}")
out["lists"].append({"cluster": "Seven Beats (real tracklist)", "id": SEVEN[0], "title": SEVEN[1], "tracks": good, "candidates": len(sb["tracks"]), "verified": len(good)})
out["total"], out["verified"] = total, ok
json.dump(cache, open(CACHE, "w")); json.dump(out, open("seeds_verified.json", "w"), indent=1, ensure_ascii=False)
for l in out["lists"]: print(l["id"], l["verified"], "/", l["candidates"])
print("dropped:", *out["dropped"], sep="\n  "); print(ok, "/", total)
