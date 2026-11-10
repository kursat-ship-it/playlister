#!/usr/bin/env python3
"""Build candidates_tracklists.md/.json from tracklist_raw.json (+ real-artist bonus from tracklist_wide_raw.json)."""
import json, re, datetime, sys
DAY = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
exec(open('tracklists_parse.py').read().split('res = {}')[0].replace('DAY = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()', f'DAY = "{DAY}"'))
TODAY = datetime.datetime.strptime(DAY, '%Y-%m-%d').date()
DEM = re.compile(r'spotify|apple music|soundcloud|bandcamp|streaming|tracklist|track list|song name|name of (the|this)|what.{0,20}(song|track)|\bID\b|where can i|upload', re.I)
NAMES = {"1_dark_trip_hop": "Dark trip hop / Gorillaz Demon Days vibe", "2_dark_noir_jazz": "Dark jazz / noir jazz trip hop",
         "3_dub_420": "Trip hop reggae / dub / 420 chill", "4_folktronica": "Folktronica / organic downtempo"}
def build(x):
    src, tl = None, []
    if len(x.get('chapters') or []) >= 3:
        src, tl = 'chapters', [(str(datetime.timedelta(seconds=int(c['start_time']))), c['title']) for c in x['chapters']]
    if not tl:
        tl = lines_tracks(x.get('description')); src = 'description' if tl else None
    if not tl:
        for c in sorted(x['comments'], key=lambda c: (not c.get('pinned'), not c.get('author_is_uploader'), -(c.get('likes') or 0))):
            t = lines_tracks(c.get('text'))
            if len(t) >= 4: src, tl = f"comment ({'pinned' if c.get('pinned') else 'uploader' if c.get('author_is_uploader') else 'viewer'}, {c.get('likes')} likes)", t; break
    age = (TODAY - datetime.datetime.strptime(x['upload_date'], '%Y%m%d').date()).days
    subs = x.get('channel_follower_count'); views = x.get('view_count') or 0
    art = sum(1 for _, t in tl if re.search(r'\s[-–—]\s', t))
    ai = bool(AI.search((x.get('title') or '') + ' ' + (x.get('description') or '')))
    flag = ('REAL ARTISTS (Artist - Title)' if tl and art >= len(tl) * 0.6 else
            'AI originals (disclosed by channel)' if ai else 'channel originals / unnamed artists (no artist names; AI likely, not disclosed)' if tl or 'live' not in (x.get('title') or '').lower() else 'real artist, live set (no per-track list)')
    dem = [c['text'].replace('\n', ' ')[:160] for c in sorted(x['comments'], key=lambda c: -(c.get('likes') or 0)) if DEM.search(c.get('text') or '')]
    return dict(cluster=x['cluster'], id=x['id'], url=f"https://www.youtube.com/watch?v={x['id']}", title=x['title'], channel=x['channel'], subs=subs, views=views,
                age_days=age, views_per_day=round(views / max(age, 1)), ratio=round(views / subs, 1) if subs else None, source=src,
                tracks=[f"{a} {b}" for a, b in tl], artist_flag=flag, demand_comments=dem[:6], n_demand=len(dem), comments_scanned=len(x['comments']))
main = json.load(open(f"data/{DAY}/tracklist_raw.json")); wide = json.load(open(f"data/{DAY}/tracklist_wide_raw.json"))
R = [build(x) for x in main.values() if 'error' not in x]
B = [b for b in (build(x) for x in wide.values() if 'error' not in x) if b['artist_flag'].startswith('REAL')]
json.dump({"main": R, "bonus_real_artist": B}, open('candidates_tracklists.json', 'w'), indent=1, ensure_ascii=False)
L = [f"# Candidate videos & tracklists – {DAY}", "", "Source: yt-dlp (description, chapters, top 200 comments). Tracks copied as given; nothing invented.",
     "Flag: REAL = 'Artist - Title' lines; AI = channel discloses AI; originals = titles without artists.", ""]
def emit(r):
    L.extend([f"### {r['title']}", f"- URL: {r['url']}", f"- Channel: {r['channel']} | subs {r['subs']} | views {r['views']:,} | age {r['age_days']} d | views/day {r['views_per_day']:,} | views/subs {r['ratio']}",
              f"- Flag: {r['artist_flag']}", f"- Tracklist source: {r['source'] or 'NONE FOUND'} ({len(r['tracks'])} tracks)",
              f"- Demand comments ({r['n_demand']} of {r['comments_scanned']} scanned): " + (" || ".join(r['demand_comments'][:4]) or "-"), ""])
    L.extend([f"    {t}" for t in r['tracks']] or ["    (no tracklist in description/chapters/comments)"]); L.append("")
for c, n in NAMES.items():
    L.append(f"## {n}"); L.append("")
    for r in [r for r in R if r['cluster'] == c]: emit(r)
L.append("## Bonus: cluster videos with REAL-artist tracklists (wider pass, ≤365 d, descriptions only)"); L.append("")
for r in B: emit(r)
open('candidates_tracklists.md', 'w').write("\n".join(L))
for r in R + B: print(r['cluster'][:7], r['id'], r['age_days'], r['views_per_day'], r['ratio'], r['source'], len(r['tracks']), r['artist_flag'][:25], r['n_demand'])
