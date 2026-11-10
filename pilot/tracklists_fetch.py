#!/usr/bin/env python3
"""Fetch description, chapters, top comments for chosen candidate videos -> data/<date>/tracklist_raw.json"""
import json, sys, time, datetime, os
import yt_dlp
SEL = {
 "1_dark_trip_hop": ["s-sRvyFMlSY", "qQUwb1mLXw8", "gG2pxh6bTTE", "GBKkgIsyUgc", "OG_MZO3dqNc"],
 "2_dark_noir_jazz": ["FcghOxkPIsA", "2mC-ID5Cffo", "pIrMttTy1-A", "VbsySVRbocc", "ULxr7AGoaOQ"],
 "3_dub_420": ["oamN8CNCzKg", "B2QZDo0xue4", "Ywq2vN4jiro", "pO3sVahi1HY", "I8Tn_qH2STE"],
 "4_folktronica": ["EMBR62Z9Bx4", "3uXTc6nFZyg", "T_cVvLRcUy4", "lOyqpBGOwhw"],
}
DAY = datetime.date.today().isoformat(); OUT = f"data/{DAY}/tracklist_raw.json"
out = json.load(open(OUT)) if os.path.exists(OUT) else {}
opts = {"quiet": True, "no_warnings": True, "skip_download": True, "getcomments": True,
        "extractor_args": {"youtube": {"max_comments": ["200", "all", "0", "0"], "comment_sort": ["top"], "skip": ["dash", "hls"]}}}
for c, ids in SEL.items():
    for vid in ids:
        if vid in out: continue
        try:
            with yt_dlp.YoutubeDL(opts) as y: i = y.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
            out[vid] = {"cluster": c, **{k: i.get(k) for k in ("id", "title", "channel", "channel_follower_count", "view_count", "upload_date",
                       "duration", "like_count", "description", "chapters", "tags")},
                       "comments": [{"text": x.get("text"), "likes": x.get("like_count"), "pinned": x.get("is_pinned"),
                                     "author_is_uploader": x.get("author_is_uploader")} for x in (i.get("comments") or [])]}
        except Exception as e:
            out[vid] = {"cluster": c, "id": vid, "error": str(e)[:200]}
        json.dump(out, open(OUT, "w"), indent=1); print(c, vid, flush=True); time.sleep(2)
