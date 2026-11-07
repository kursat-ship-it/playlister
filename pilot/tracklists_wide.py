#!/usr/bin/env python3
"""Wider pass: fetch description/chapters for more cluster videos (<=365d) to find real-artist tracklists."""
import json, re, datetime, os
from concurrent.futures import ThreadPoolExecutor
import yt_dlp
DAY = datetime.date.today().isoformat()
d = json.load(open(f"data/{DAY}/video_details.json"))
done = json.load(open(f"data/{DAY}/tracklist_raw.json"))
CL = {"1_dark_trip_hop": r"dark trip|gorillaz|demon days|dark downtempo", "2_dark_noir_jazz": r"(dark|noir) jazz|jazz noir",
      "3_dub_420": r"\bdub\b|reggae|420", "4_folktronica": r"folktronica|organic downtempo|organic electronic"}
today = datetime.date.today(); pick = {}
for c, rx in CL.items():
    rows = []
    for v, x in d.items():
        if not x or v in done or not x.get('upload_date') or (x.get('duration') or 0) < 900 or not re.search(rx, x.get('title') or '', re.I): continue
        age = (today - datetime.datetime.strptime(x['upload_date'], '%Y%m%d').date()).days
        if age <= 365 and (x.get('view_count') or 0) >= 30000: rows.append(((x['view_count']) / max(age, 1), v))
    for _, v in sorted(rows, reverse=True)[:18]: pick[v] = c
print(len(pick))
opts = {"quiet": True, "no_warnings": True, "skip_download": True, "extractor_args": {"youtube": {"skip": ["dash", "hls", "translated_subs"]}}}
def f(v):
    try:
        with yt_dlp.YoutubeDL(opts) as y: i = y.extract_info(f"https://www.youtube.com/watch?v={v}", download=False, process=False)
        return v, {"cluster": pick[v], **{k: i.get(k) for k in ("id", "title", "channel", "channel_follower_count", "view_count", "upload_date", "duration", "like_count", "description", "chapters")}, "comments": []}
    except Exception as e: return v, {"cluster": pick[v], "id": v, "error": str(e)[:200]}
with ThreadPoolExecutor(4) as ex: out = dict(ex.map(f, pick))
json.dump(out, open(f"data/{DAY}/tracklist_wide_raw.json", "w"), indent=1)
