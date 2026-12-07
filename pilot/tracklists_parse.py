#!/usr/bin/env python3
"""Parse tracklists from tracklist_raw.json -> candidates_tracklists.json/.md"""
import json, re, datetime, sys
from tracklists_lib import find_tracklist, ai_disclosed
DAY = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
d = json.load(open(f"data/{DAY}/tracklist_raw.json"))
res = {}
for vid, x in d.items():
    if 'error' in x: res[vid] = x; continue
    src, tl = find_tracklist(x)
    ai = ai_disclosed(x)
    with_artist = sum(1 for _, t in tl if re.search(r'\s[-–—]\s|\bby\b', t))
    res[vid] = {k: x.get(k) for k in ('cluster', 'id', 'title', 'channel', 'channel_follower_count', 'view_count', 'upload_date', 'duration', 'like_count')}
    res[vid].update(source=src, tracks=[f"{a} {b}" for a, b in tl], ai_disclosed=ai, tracks_with_artist=with_artist, n_comments=len(x['comments']))
json.dump(res, open('candidates_tracklists.json', 'w'), indent=1, ensure_ascii=False)
for v, r in res.items(): print(r['cluster'], v, r.get('source'), len(r.get('tracks') or []), 'AI' if r.get('ai_disclosed') else '-', r.get('tracks_with_artist'), (r.get('tracks') or [])[:3])
