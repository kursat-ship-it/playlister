#!/usr/bin/env python3
"""Pure functions for the rising-video radar (no network, stdlib only). Used by rising.py and opportunities.py.

Vocabulary
- lifetime_vpd : views / age in days. An ESTIMATE of speed; it cannot tell a video that is rising now from one
                 that spiked at launch and stalled.
- recent_vpd   : (views today - views at the previous snapshot) / days between. MEASURED speed; needs >= 2 snapshots
                 in data/video_snapshots.csv.
- accel        : recent_vpd / the speed before it (previous snapshot window, else the lifetime average up to then).
                 > 1 means the video is getting faster.
- ratio        : views / channel subscribers. >> 1 means the video travels far beyond the channel's own audience,
                 i.e. search/recommendation demand for the topic rather than a loyal fan base.
None of these is Spotify demand. They only say which YouTube titles are worth a manual Spotify check.
"""
import csv, datetime, math, re, statistics, unicodedata

MIN_DUR = 15 * 60          # long-form only: sets, mixes, playlist videos
MIN_VPD = 300              # below this a video is noise for our purpose
BREAKOUT_MAX_AGE = 30
EARLY_MAX_AGE = 14
HOT = ("rising", "breakout", "early")


def clamp(x):
    return max(0.0, min(1.0, x))


def parse_day(s):
    """'20261104' or '2026-11-04' -> date, else None."""
    if not s:
        return None
    for fmt in ("%Y%m%d", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(str(s), fmt).date()
        except ValueError:
            pass
    return None


def load_snapshots(path):
    """video_snapshots.csv -> {video_id: [(date, views), ...] sorted by date}. Rows without views are skipped."""
    out = {}
    try:
        f = open(path, newline="")
    except FileNotFoundError:
        return out
    with f:
        for r in csv.DictReader(f):
            d = parse_day(r.get("date"))
            try:
                views = int(r.get("views") or "")
            except ValueError:
                continue
            if d and r.get("video_id"):
                out.setdefault(r["video_id"], []).append((d, views))
    for v in out.values():
        v.sort()
    return out


def video_signal(v, today, history=()):
    """Classify one video_details entry. history = [(date, views)] snapshots of the same video (any dates).
    Returns None when the video is not a finished long-form upload with a known age and view count."""
    up = parse_day(v.get("upload_date"))
    views = v.get("view_count")
    if up is None or views is None or (v.get("duration") or 0) < MIN_DUR:
        return None
    if v.get("live_status") in ("is_live", "is_upcoming"):
        return None
    age = max((today - up).days, 1)
    subs = v.get("channel_follower_count") or 0
    lifetime_vpd = views / age
    ratio = views / subs if subs > 0 else None

    prior = sorted(h for h in history if h[0] < today)
    recent_vpd = accel = accel_basis = window_days = None
    if prior:
        pd, pv = prior[-1]
        window_days = (today - pd).days
        recent_vpd = max(views - pv, 0) / window_days
        before = None
        if len(prior) >= 2:
            qd, qv = prior[-2]
            before, accel_basis = max(pv - qv, 0) / max((pd - qd).days, 1), "snapshots"
        else:
            before, accel_basis = pv / max((pd - up).days, 1), "lifetime_avg"
        accel = recent_vpd / before if before > 0 else None

    measured = recent_vpd is not None
    vpd = recent_vpd if measured else lifetime_vpd
    if measured and accel_basis == "snapshots" and accel is not None and accel < 0.5:
        label = "fading"
    elif measured and vpd >= MIN_VPD and accel is not None and accel >= 1.2:
        label = "rising"
    elif age <= BREAKOUT_MAX_AGE and views >= 5000 and vpd >= MIN_VPD and ((ratio or 0) >= 2 or vpd >= 3000):
        label = "breakout"
    elif age <= EARLY_MAX_AGE and vpd >= MIN_VPD and (ratio or 0) >= 0.5:
        label = "early"
    else:
        label = "steady"

    score = (45 * clamp((math.log10(max(vpd, 1)) - 2) / 2.5)                 # 100/day -> 0, ~31.6k/day -> 1
             + 25 * clamp(math.log2(max(ratio or 1, 1)) / 8)                 # 256x subscribers -> 1
             + 15 * clamp((45 - age) / 45)                                   # freshness
             + (15 * clamp(math.log2(max(accel, 1)) / 2) if accel else 0))   # 4x faster than before -> 1
    return {
        "id": v["id"], "url": f"https://www.youtube.com/watch?v={v['id']}", "title": v.get("title") or "",
        "channel": v.get("channel"), "channel_id": v.get("channel_id"), "subscribers": subs or None,
        "views": views, "age_days": age, "duration_min": round((v.get("duration") or 0) / 60),
        "lifetime_vpd": round(lifetime_vpd), "recent_vpd": round(recent_vpd) if measured else None,
        "window_days": window_days, "accel": round(accel, 2) if accel is not None else None,
        "accel_basis": accel_basis, "vpd": round(vpd), "vpd_basis": "measured" if measured else "estimate",
        "ratio": round(ratio, 1) if ratio is not None else None, "label": label, "score": round(score, 1),
    }


# ---------- title -> searchable phrase ----------

SEP = re.compile(r"\s*(?:\|+|/{2,}|[•·・｜:;,()\[\]{}【】「」\"“”]|\s[-–—~]+\s|[–—]|\s/\s|\bby\b|\bfeat\.?\b|\bft\.?\b)\s*", re.I)
EDGE_STOP = {"a", "an", "the", "of", "for", "and", "&", "in", "to", "with", "on", "at", "from", "vol", "pt", "part",
             "ep", "by", "x", "vs", "your", "my", "is", "this", "that", "or"}
NOISE = re.compile(r"^(?:\d{1,2}|(?:19|20)\d{2}|\d+k|hd|4k|hq|official|full|new|best|top|live|video|audio|"
                   r"jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec|january|february|march|april|june|july|"
                   r"august|september|october|november|december|ai)$")
CONTEXT = re.compile(r"\b(night|midnight|late|evening|morning|sunset|sunrise|rain|rainy|drive|driving|road|study|"
                     r"focus|work|coding|sleep|relax|relaxing|chill|cafe|coffee|coffeeshop|lounge|bar|rooftop|beach|"
                     r"summer|winter|autumn|dinner|party|gym|workout|noir|dark|cinematic|melancholic|sad|mellow|"
                     r"smoky|dreamy|deep|ambient|psychedelic|jazz|soul|vocal|vocals|instrumental|90s|2000s|vinyl|"
                     r"afterhours|underground|warm|slow|moody|atmospheric)\b", re.I)
GENERIC_ONLY = {"mix", "music", "playlist", "songs", "set", "dj", "beats", "vibes", "session", "sessions"}
# Autocomplete rows that are questions, lessons or gear, not something a listener types to press play.
NON_LISTENING = re.compile(r"\b(what|why|how|who|meaning|definition|examples?|tutorial|genre|artists?|reddit|rym|aoty|"
                           r"bpm|sample|samples|pack|ableton|fl studio|template|vs|wiki|history|explained|drum kit|"
                           r"type beat|chords|tabs|lyrics|karaoke|reaction|deathcore|maker|generator|free download)\b", re.I)
COMPOUNDS = {("trip", "hop"), ("hip", "hop")}


def is_latin(s):
    """ASCII or Latin-script letters (café, música, türkü, brasilidades); drops other scripts (Devanagari, Cyrillic, CJK...)."""
    return all(c.isascii() or not c.isalpha() or unicodedata.name(c, "").startswith("LATIN") for c in s)


def is_listening_query(q, max_words=7):
    return is_latin(q) and len(q.split()) <= max_words and not NON_LISTENING.search(q)


def tokens(text):
    t = (text or "").lower()
    t = re.sub(r"trip[\s\-]?hop", "trip hop", t)
    t = re.sub(r"down[\s\-]?tempo", "downtempo", t)
    t = re.sub(r"r\s?(?:&|n|'n')\s?b\b", "r&b", t)
    t = re.sub(r"lo[\s\-]?fi", "lofi", t)
    t = re.sub(r"[^\w&' ]+", " ", t, flags=re.UNICODE)
    return [w.strip("'") for w in t.split() if w.strip("'") not in ("", "&") and not NOISE.match(w.strip("'")) and is_latin(w)]


def units(tk):
    """Merge compound genre words so an n-gram can never end in half of 'trip hop'."""
    out, i = [], 0
    while i < len(tk):
        if i + 1 < len(tk) and (tk[i], tk[i + 1]) in COMPOUNDS:
            out.append(f"{tk[i]} {tk[i + 1]}"); i += 2
        else:
            out.append(tk[i]); i += 1
    return out


def title_phrases(title, nmin=2, nmax=5):
    """All n-grams (nmin..nmax words) inside the separator-delimited segments of a title, as a set of strings."""
    out = set()
    for seg in SEP.split(title or ""):
        tk = units(tokens(seg))
        for n in range(nmin, nmax + 1):
            for i in range(len(tk) - n + 1):
                g = tk[i:i + n]
                if g[0] in EDGE_STOP or g[-1] in EDGE_STOP:
                    continue
                out.add(" ".join(g))
    return out


def intent_level(phrase, genre_re, generic, n_channels, channel_names=()):
    """broad_baseline | medium_tail | creator_identity | context_only (labels follow AGENTS.md rule 2)."""
    tk = phrase.split()
    names = list(channel_names)
    for c in set(names):                       # phrase is just the name of the channel behind most of the videos
        if all(w in tokens(c) for w in tk) and names.count(c) * 2 >= len(names):
            return "creator_identity"
    if n_channels <= 1:
        return "creator_identity"
    if not genre_re.search(phrase):
        return "context_only"
    rest = [w for w in tk if w not in generic and w not in GENERIC_ONLY and w not in EDGE_STOP]
    return "medium_tail" if rest else "broad_baseline"


def mine_phrases(videos, genre_re, generic, suggest_agg=None, min_channels=2, top=30, solo=False):
    """videos = video_signal dicts with a HOT label. Returns phrase opportunities sorted by breadth then strength.
    A phrase is kept only if it names the genre or a listening context, or people already type it (autocomplete).
    solo=True (use with min_channels=1) mines single-channel videos: the phrase is judged as if it were a theme,
    an autocompleted phrase beats a longer one, and only genre + modifier phrases survive."""
    suggest_agg = suggest_agg or {}
    sup = {}
    for v in videos:
        for p in title_phrases(v["title"]):
            if genre_re.search(p) or CONTEXT.search(p) or p in suggest_agg:
                sup.setdefault(p, {})[v["id"]] = v
    by_set = {}
    for p, vs in sup.items():
        chans = {v["channel_id"] for v in vs.values()}
        if len(chans) < min_channels:
            continue
        key = frozenset(vs)
        hits = sum(suggest_agg.get(p, {}).get(k, 0) for k in ("yt_hits", "google_hits"))
        cand = (hits > 0, len(p.split()), hits, p) if solo else (len(p.split()), hits, p)
        if key not in by_set or cand > by_set[key][0]:      # same evidence -> keep the longest phrase
            by_set[key] = (cand, p)
    rows = []
    for key, (_, p) in by_set.items():
        vs = sorted(sup[p].values(), key=lambda v: -v["score"])
        chans = {v["channel_id"] for v in vs}
        s = suggest_agg.get(p, {})
        ratios = [v["ratio"] for v in vs if v["ratio"] is not None]
        ctx = {}
        for v in vs:
            for w in set(CONTEXT.findall(v["title"].lower())):
                if w not in p.split():
                    ctx[w] = ctx.get(w, 0) + 1
        variants = sorted((a for q, a in suggest_agg.items() if q != p and is_listening_query(q)
                           and all(w in tokens(q) for w in p.split())),
                          key=lambda a: -(a["yt_hits"] + a["google_hits"]))
        level = intent_level(p, genre_re, generic, 2 if solo else len(chans), [] if solo else [v["channel"] or "" for v in vs])
        if solo and level != "medium_tail":
            continue
        if level == "context_only" and not (s.get("yt_hits") or s.get("google_hits")):
            continue                              # a mood phrase nobody autocompletes is title decoration
        rows.append({
            "phrase": p, "_ids": key,
            "intent_level": level,
            "channels": len(chans), "videos": len(vs),
            "measured_videos": sum(1 for v in vs if v["vpd_basis"] == "measured"),
            "labels": {l: sum(1 for v in vs if v["label"] == l) for l in HOT if any(v["label"] == l for v in vs)},
            "sum_vpd": sum(v["vpd"] for v in vs), "median_ratio": round(statistics.median(ratios), 1) if ratios else None,
            "strength": round(sum(v["score"] for v in vs[:5]) / 5, 1),
            "yt_suggest": s.get("yt_hits", 0) > 0, "google_suggest": s.get("google_hits", 0) > 0,
            "suggest_variants": [a["query"] for a in variants[:5]],
            "contexts": sorted(ctx.items(), key=lambda kv: (-kv[1], kv[0]))[:6],   # ties alphabetical: same output every run
            "top_videos": [{k: v[k] for k in ("url", "title", "channel", "views", "age_days", "vpd", "vpd_basis",
                                              "accel", "ratio", "label")} for v in vs[:5]],
        })
    order = {"medium_tail": 0, "context_only": 1, "broad_baseline": 2, "creator_identity": 3}
    rows.sort(key=lambda r: (order[r["intent_level"]], -r["channels"], -r["strength"]))
    kept = []
    for r in rows:                                # fold a narrower phrase into a broader one of the same level
        parent = next((k for k in kept if k["intent_level"] == r["intent_level"] and r["_ids"] <= k["_ids"]
                       and all(w in r["phrase"].split() for w in k["phrase"].split())), None)
        if parent:
            parent.setdefault("narrower_variants", []).append(r["phrase"])
        else:
            kept.append(r)
    for r in kept:
        del r["_ids"]
    return kept[:top]


# ---------- naming mode (user decision 2026-11-10: theme phrase for theme videos, exact title for known DJ sets) ----------

SET_RE = re.compile(r"\b(?:dj[\s\-]?set|live[\s\-]?set|vinyl set|b2b|boiler room|essential mix|live (?:at|from|in)|set)\b|\s@\s", re.I)
KNOWN_SUBS = 50_000        # proxy for "people know this name"; it is not search demand


def identity_evidence(v, suggest_agg=None):
    """Why (if at all) a video's own name could be searched for: is it a DJ set, and is the creator known?"""
    name = " ".join(tokens(v.get("channel") or ""))
    hits = [q for q in (suggest_agg or {}) if len(name) >= 4 and name in " ".join(tokens(q))] if name else []
    return {"set_like": bool(SET_RE.search(v["title"])), "subscribers": v.get("subscribers"),
            "known_by_subscribers": (v.get("subscribers") or 0) >= KNOWN_SUBS,
            "autocomplete_with_channel_name": sorted(hits)[:5]}


def naming_mode(v, theme_phrases=(), suggest_agg=None):
    """exact_title : a DJ set from a known creator -> the video's own title is what fans would search.
    theme        : the title carries a phrase shared by several channels -> name the playlist after that phrase.
    hold_unknown_set : a set, but nothing shows the creator is known and no shared theme -> not a naming basis yet.
    none         : neither."""
    ev = identity_evidence(v, suggest_agg)
    themes = [p for p in theme_phrases if p in title_phrases(v["title"])]
    if ev["set_like"] and (ev["known_by_subscribers"] or ev["autocomplete_with_channel_name"]):
        mode = "exact_title"
    elif themes:
        mode = "theme"
    elif ev["set_like"]:
        mode = "hold_unknown_set"
    else:
        mode = "none"
    return {"mode": mode, "theme_phrases": themes, **ev}


def query_package(row, genre_re, baseline_pool=()):
    """AGENTS.md rule 2: one broad baseline, two medium-tail, one creator/set identity query for the Spotify UI check."""
    p = row["phrase"]
    m = genre_re.search(p) or next((genre_re.search(v["title"]) for v in row["top_videos"] if genre_re.search(v["title"])), None)
    genre = " ".join(tokens(m.group(0))) if m else None
    broad = next((b for b in baseline_pool if genre and genre in b), f"{genre} mix" if genre else None)
    medium = [p] if row["intent_level"] != "broad_baseline" else []
    for q in row["suggest_variants"]:
        if len(medium) < 2 and q not in medium:
            medium.append(q)
    for w, _ in row["contexts"]:
        if len(medium) >= 2:
            break
        if w in p.split():
            continue
        q = f"{w} {p}" if genre_re.search(p) else (f"{p} {genre}" if genre else None)
        if q and q not in medium:
            medium.append(q)
    top = row["top_videos"][0]
    ident = " ".join(tokens(SEP.split(top["title"])[0]))[:80] or top["title"][:80]
    return {"broad_baseline": broad, "medium_tail": medium[:2],
            "creator_identity": f"{top['channel']} {ident}".strip() if top.get("channel") else ident,
            "exact_title": top["title"]}
