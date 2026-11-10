#!/usr/bin/env python3
"""Parse tracklists from tracklist_raw.json -> candidates_tracklists.json/.md"""
import json, re, datetime, sys
DAY = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
d = json.load(open(f"data/{DAY}/tracklist_raw.json"))
TSL = re.compile(r'^\s*[\[\(]?(\d{1,2}:\d{2}(?::\d{2})?)[\]\)]?\s*[-–—|.:]?\s*(.+?)\s*$')
TSR = re.compile(r'^\s*(.+?)\s*[-–—|]?\s*[\[\(]?(\d{1,2}:\d{2}(?::\d{2})?)[\]\)]?\s*$')
NUM = re.compile(r'^\s*(\d{1,2})[.)]\s+(.+?)\s*$')
AI = re.compile(r'\bAI\b|(?i:ai[- ]generat|artificial intelligence|\bsuno\b|\budio\b)')
def lines_tracks(text):
    out = []
    for ln in (text or '').splitlines():
        m = TSL.match(ln)
        if m and len(m.group(2)) > 1 and not re.fullmatch(r'[\W\d:]+', m.group(2)): out.append((m.group(1), m.group(2))); continue
        m = TSR.match(ln)
        if m and len(m.group(1)) > 1 and re.search(r'[A-Za-z]', m.group(1)): out.append((m.group(2), m.group(1)))
    if len(out) >= 3: return out
    num = [(n, t) for n, t in (NUM.match(l).groups() for l in (text or '').splitlines() if NUM.match(l))]
    return [(f"#{n}", t) for n, t in num] if len(num) >= 3 else []
res = {}
for vid, x in d.items():
    if 'error' in x: res[vid] = x; continue
    src, tl = None, []
    if x.get('chapters') and len(x['chapters']) >= 3:
        src, tl = 'chapters', [(str(datetime.timedelta(seconds=int(c['start_time']))), c['title']) for c in x['chapters']]
    if not tl:
        tl = lines_tracks(x.get('description'))
        if tl: src = 'description'
    if not tl:
        cs = sorted(x['comments'], key=lambda c: (not c.get('pinned'), not c.get('author_is_uploader'), -(c.get('likes') or 0)))
        for c in cs:
            t = lines_tracks(c.get('text'))
            if len(t) >= 4: src, tl = f"comment ({'pinned' if c.get('pinned') else 'uploader' if c.get('author_is_uploader') else 'viewer'}, {c.get('likes')} likes)", t; break
    ai = bool(AI.search((x.get('title') or '') + ' ' + (x.get('description') or '')))
    with_artist = sum(1 for _, t in tl if re.search(r'\s[-–—]\s|\bby\b', t))
    res[vid] = {k: x.get(k) for k in ('cluster', 'id', 'title', 'channel', 'channel_follower_count', 'view_count', 'upload_date', 'duration', 'like_count')}
    res[vid].update(source=src, tracks=[f"{a} {b}" for a, b in tl], ai_disclosed=ai, tracks_with_artist=with_artist, n_comments=len(x['comments']))
json.dump(res, open('candidates_tracklists.json', 'w'), indent=1, ensure_ascii=False)
for v, r in res.items(): print(r['cluster'], v, r.get('source'), len(r.get('tracks') or []), 'AI' if r.get('ai_disclosed') else '-', r.get('tracks_with_artist'), (r.get('tracks') or [])[:3])
