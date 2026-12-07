"""Shared tracklist parsing (chapters -> description -> comments). Used by tracklists_parse.py and tracklists_report.py."""
import datetime, re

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


def find_tracklist(x):
    """(source, [(time, text), ...]) from a yt-dlp info dict with 'comments'; source None if nothing found."""
    if len(x.get('chapters') or []) >= 3:
        return 'chapters', [(str(datetime.timedelta(seconds=int(c['start_time']))), c['title']) for c in x['chapters']]
    tl = lines_tracks(x.get('description'))
    if tl:
        return 'description', tl
    for c in sorted(x.get('comments') or [], key=lambda c: (not c.get('pinned'), not c.get('author_is_uploader'), -(c.get('likes') or 0))):
        t = lines_tracks(c.get('text'))
        if len(t) >= 4:
            return f"comment ({'pinned' if c.get('pinned') else 'uploader' if c.get('author_is_uploader') else 'viewer'}, {c.get('likes')} likes)", t
    return None, []


def ai_disclosed(x):
    return bool(AI.search((x.get('title') or '') + ' ' + (x.get('description') or '')))
