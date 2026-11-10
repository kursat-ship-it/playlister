#!/usr/bin/env python3
"""Step 2: YouTube snapshot per query via yt-dlp (no API key).
Per query, three flat searches:
  R = relevance top 30 (what a searcher sees)
  M = uploaded THIS MONTH, >20 min, sorted by views (sp=CAMSBAgEGAI=)  -> 30-day long-form supply + winners
  Y = uploaded THIS YEAR,  >20 min, sorted by views (sp=CAMSBAgFGAI=)  -> recent winners
Then full metadata (upload_date, followers, likes) for R top10, M top8, Y top15 (cached per day).
Also appends every view count to data/video_snapshots.csv so daily reruns build a real time series for free.
"""
import json, os, sys, time, random, datetime, csv, urllib.parse, threading
from concurrent.futures import ThreadPoolExecutor
import yt_dlp
BASE = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()
DDIR = os.path.join(BASE, "data", TODAY); os.makedirs(DDIR, exist_ok=True)
CACHE_F = os.path.join(DDIR, "video_details.json")
FLAT = dict(quiet=True, no_warnings=True, extract_flat="in_playlist", skip_download=True)
SP = {"M": "CAMSBAgEGAI%3D", "Y": "CAMSBAgFGAI%3D"}
N = {"R": 30, "M": 40, "Y": 40}; DETAIL = {"R": 10, "M": 8, "Y": 15}
lock = threading.Lock()
cache = json.load(open(CACHE_F)) if os.path.exists(CACHE_F) else {}

def flat(url, n):
    for a in range(3):
        try:
            with yt_dlp.YoutubeDL({**FLAT, "playlistend": n}) as y:
                d = y.extract_info(url, download=False)
            return [{k: e.get(k) for k in ("id", "title", "channel", "channel_id", "view_count", "duration")}
                    for e in (d.get("entries") or []) if e.get("id")][:n]
        except Exception as ex:
            print("flat err", url, ex, file=sys.stderr); time.sleep(5 * (a + 1))
    return None

def detail(vid):
    with lock:
        if vid in cache: return cache[vid]
    info = None
    for a in range(3):
        try:
            with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "skip_download": True,
                                   "extractor_args": {"youtube": {"skip": ["dash", "hls", "translated_subs"]}}}) as y:
                i = y.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False, process=False)
            info = {k: i.get(k) for k in ("id", "title", "channel", "channel_id", "channel_follower_count", "view_count",
                                          "upload_date", "duration", "like_count", "comment_count", "live_status")}
            break
        except Exception as ex:
            msg = str(ex); print("detail err", vid, msg[:120], file=sys.stderr)
            if "Sign in" in msg or "bot" in msg: time.sleep(30)
            elif "unavailable" in msg.lower() or "private" in msg.lower(): break
            time.sleep(3 * (a + 1))
    time.sleep(0.3 + random.random() * 0.4)
    with lock:
        cache[vid] = info
    return info

def main():
    qs = [l.strip() for l in open(os.path.join(BASE, "candidates.txt")) if l.strip() and not l.startswith("#")]
    out_f = os.path.join(DDIR, "searches.json")
    out = json.load(open(out_f)) if os.path.exists(out_f) else {}
    for qi, q in enumerate(qs):
        if q in out and all(out[q].get(k) is not None for k in "RMY"):
            continue
        enc = urllib.parse.quote_plus(q)
        res = {"R": flat(f"ytsearch{N['R']}:{q}", N["R"])}
        for k in ("M", "Y"):
            res[k] = flat(f"https://www.youtube.com/results?search_query={enc}&sp={SP[k]}", N[k])
            time.sleep(1 + random.random())
        ids = []
        for k in "RMY":
            ids += [e["id"] for e in (res[k] or [])[:DETAIL[k]]]
        ids = list(dict.fromkeys(ids))
        with ThreadPoolExecutor(4) as ex: list(ex.map(detail, ids))
        out[q] = res
        json.dump(out, open(out_f, "w")); json.dump(cache, open(CACHE_F, "w"))
        print(f"[{qi+1}/{len(qs)}] {q}: R={len(res['R'] or [])} M={len(res['M'] or [])} Y={len(res['Y'] or [])} details={len(ids)} cache={len(cache)}", flush=True)
    # snapshot log for future true-slope measurement
    snap = os.path.join(BASE, "data", "video_snapshots.csv"); new = not os.path.exists(snap)
    done = set()
    if not new:
        done = {(r[0], r[1]) for r in csv.reader(open(snap))}
    with open(snap, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["date", "video_id", "views", "likes", "comments", "followers", "upload_date"])
        for v in cache.values():
            if v and (TODAY, v["id"]) not in done: w.writerow([TODAY, v["id"], v["view_count"], v["like_count"], v["comment_count"], v["channel_follower_count"], v["upload_date"]])
if __name__ == "__main__": main()
