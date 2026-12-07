#!/usr/bin/env python3
"""Step 4: comment demand for top-N queries (by score_pre75). Pulls up to 300 comments from the
3 strongest recent videos (highest views/day) per query and counts listening-demand comments.
Usage: python comments.py [N=15] [YYYY-MM-DD]
"""
import json, os, sys, re, time, random, datetime
import yt_dlp
import profiles
BASE = os.path.dirname(os.path.abspath(__file__))
TOPN = int(sys.argv[1]) if len(sys.argv) > 1 else 15
DAY = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
DDIR = profiles.day_dir(DAY)
CF = f"{DDIR}/comments_raw.json"
raw = json.load(open(CF)) if os.path.exists(CF) else {}
PLATFORM = re.compile(r"spotify|apple music|soundcloud|deezer|tidal|bandcamp|where (can|do) i (listen|find|stream|get)|download|streaming service|on (amazon|youtube) music", re.I)
TRACK = re.compile(r"track ?list|song names?|name of (the|this) (song|track)|what('?s| is) (the|this) (song|track)|which (song|track)|track ?id|\bid\s*\?|\bid pls|\bid please|who (is|sings) (the|this)|title of|(song|track) at \d[^!.]*\?|\d{1,2}:\d{2}.{0,20}\?", re.I)
PLAYLIST_ASK = re.compile(r"(make|need|want|is there|any|put).{0,30}playlist|playlist.{0,15}\?", re.I)

def fetch(vid):
    if vid in raw: return raw[vid]
    opts = {"quiet": True, "no_warnings": True, "skip_download": True, "getcomments": True,
            "extractor_args": {"youtube": {"max_comments": ["300", "all", "0", "0"], "comment_sort": ["top"],
                                           "skip": ["dash", "hls", "translated_subs"]}}}
    try:
        with yt_dlp.YoutubeDL(opts) as y:
            i = y.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
        raw[vid] = [{"text": c.get("text", ""), "likes": c.get("like_count")} for c in (i.get("comments") or [])]
    except Exception as ex:
        msg = str(ex); print("comment err", vid, msg[:150], file=sys.stderr)
        if not ("unavailable" in msg.lower() or "private" in msg.lower()):
            return None      # transient error or bot check: not cached, a rerun tries again
        raw[vid] = None
    json.dump(raw, open(CF, "w"))
    time.sleep(2 + random.random() * 2)
    return raw[vid]

rank = json.load(open(f"{DDIR}/ranking.json"))
rank.sort(key=lambda x: -x["score_pre75"])
out = json.load(open(f"{DDIR}/comments.json")) if os.path.exists(f"{DDIR}/comments.json") else {}
for x in rank[:TOPN]:
    q = x["query"]; vids = [v["url"].split("=")[-1] for v in x["top_videos"][:3]]
    scanned = dem = plat = trk = pl = 0; ex = []
    for vid in vids:
        cs = fetch(vid)
        for c in cs or []:
            t = c["text"]; scanned += 1
            a, b, p = bool(PLATFORM.search(t)), bool(TRACK.search(t)), bool(PLAYLIST_ASK.search(t))
            plat += a; trk += b; pl += p
            if a or b or p:
                dem += 1
                if len(ex) < 6 and len(t) < 220: ex.append({"video": vid, "text": t, "likes": c["likes"]})
    out[q] = {"videos": vids, "fetched": scanned > 0, "scanned": scanned, "demand": dem, "platform": plat,
              "tracklist": trk, "playlist_ask": pl, "demand_per_100": round(100 * dem / scanned, 2) if scanned else 0,
              "examples": ex}
    json.dump(out, open(f"{DDIR}/comments.json", "w"), indent=1)
    print(q, out[q]["scanned"], out[q]["demand"], flush=True)
