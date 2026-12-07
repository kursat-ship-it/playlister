#!/usr/bin/env python3
"""Step 3+5: single-snapshot momentum metrics + transparent score.
Usage: python score.py [YYYY-MM-DD]   -> data/<date>/metrics.csv, data/<date>/ranking.json
Comment demand (if data/<date>/comments.json exists, made by comments.py) is merged in.
"""
import json, os, sys, glob, csv, math, re, datetime, statistics as st
import profiles
from radar_lib import clamp
BASE = os.path.dirname(os.path.abspath(__file__))
DAY = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
DDIR = profiles.day_dir(DAY)
S = json.load(open(f"{DDIR}/searches.json")); C = json.load(open(f"{DDIR}/video_details.json"))
sug_files = sorted(glob.glob(f"{profiles.data_root()}/suggest_*.json"))
SUG = json.load(open(sug_files[-1]))["agg"] if sug_files else {}
COM = json.load(open(f"{DDIR}/comments.json")) if os.path.exists(f"{DDIR}/comments.json") else {}
today = datetime.date.fromisoformat(DAY)
MIN_DUR = 15 * 60
GENRE = profiles.title_re()   # genre relevance filter on titles (per profile)

GENERIC = profiles.generic_tokens()
SYN = {"90s": r"90", "r&b": r"r&b|rnb|r ?n ?b", "rainy": r"rain", "coffee": r"coffee|caf[eé]", "cafe": r"coffee|caf[eé]",
       "shop": r"shop|house|caf[eé]", "drive": r"driv", "vocals": r"vocal", "female": r"female|women|woman|her ",
       "japanese": r"japan|tokyo|city pop", "lofi": r"lo-?fi", "study": r"study|studying", "work": r"work|focus|productiv"}
def mod_res(q):
    """Modifier words of the query (minus genre/generic words); a video is 'on-query' only if its title has all of them."""
    out = []
    for t in q.lower().replace("&", " ").split():
        if t in GENERIC: continue
        out.append(re.compile(SYN.get(t, re.escape(t[:5] if len(t) > 5 else t)), re.I))
    return out
def on_query(title, mods):
    title = title or ""
    return bool(GENRE.search(title)) and all(m.search(title) for m in mods)

def age(v):
    try: return max((today - datetime.datetime.strptime(v["upload_date"], "%Y%m%d").date()).days, 1)
    except Exception: return None

rows = []
for q, r in S.items():
    vids = {}
    for k in "RMY":
        for e in r.get(k) or []:
            d = C.get(e["id"])
            if d: vids[e["id"]] = d
    mods = mod_res(q)
    pool = [v for v in vids.values() if age(v) is not None and age(v) <= 90 and (v.get("duration") or 0) >= MIN_DUR
            and v.get("view_count") is not None and on_query(v.get("title"), mods) and v.get("live_status") not in ("is_live", "is_upcoming")]
    for v in pool:
        v["_age"] = age(v); v["_vpd"] = v["view_count"] / v["_age"]
        f = v.get("channel_follower_count") or 0
        v["_ratio"] = v["view_count"] / f if f > 0 else None
    # YT 'this month + >20min' filter always returns ~40 loosely related items, so count only genre-relevant titles
    n30 = sum(1 for e in (r.get("M") or []) if on_query(e.get("title"), mods))
    n30_d = sum(1 for v in pool if v["_age"] <= 30)
    n90_d = len(pool)
    rtop = [C.get(e["id"]) for e in (r.get("R") or [])[:10]]
    rtop = [v for v in rtop if v and age(v) is not None]
    r_recent = sum(1 for v in rtop if age(v) <= 90); r_old = sum(1 for v in rtop if age(v) > 365)
    vpds = sorted([v["_vpd"] for v in pool], reverse=True)
    ratios = sorted([v["_ratio"] for v in pool if v["_ratio"] is not None and v["view_count"] >= 5000], reverse=True)
    strong = {v["channel_id"] for v in pool if v["view_count"] >= 20000 or ((v["_ratio"] or 0) >= 2 and v["view_count"] >= 5000)}
    views = [v["view_count"] for v in pool]
    s = SUG.get(q, {})
    yt_s, g_s, hits = s.get("yt_hits", 0) > 0, s.get("google_hits", 0) > 0, s.get("yt_hits", 0) + s.get("google_hits", 0)
    # ---- score components (0..1 each) ----
    demand = (0.5 if yt_s else 0) + (0.25 if g_s else 0) + 0.25 * clamp(hits / 5)
    supply = clamp(n30 / 20)                                     # >=20 on-query long uploads this month = full
    # velocity: mean over top-3 videos of (log10(views/day)-2)/2.5  -> 100/day = 0, ~31.6k/day = 1
    velocity = sum(clamp((math.log10(max(x, 1)) - 2) / 2.5) for x in vpds[:3]) / 3 if vpds else 0
    multi = clamp(len(strong) / 8)                               # 8 independent strong channels = full
    top3r = ratios[:3]
    outlier = clamp(math.log2(max(st.median(top3r), 1)) / 8) if top3r else 0  # median of top-3 ratios; 256x = full
    cm = COM.get(q)
    cdem = clamp(cm["demand_per_100"] / 5) if cm and cm.get("fetched") else None  # 5 demand comments / 100 = full
    pre = 20 * demand + 10 * supply + 15 * velocity + 15 * multi + 15 * outlier   # max 75
    final = pre + (25 * cdem if cdem is not None else 0)
    best = sorted(pool, key=lambda v: -v["_vpd"])[:5]
    rows.append({
        "query": q, "modifiers": [m.pattern for m in mods], "score_pre75": round(pre, 1), "score_final100": round(final, 1),
        "yt_suggest": yt_s, "google_suggest": g_s, "suggest_hits": hits,
        "long_uploads_30d_filter": n30, "pool_30d": n30_d, "pool_90d": n90_d,
        "rel_top10_recent90": r_recent, "rel_top10_older1y": r_old,
        "best_vpd": round(vpds[0]) if vpds else 0, "median_vpd": round(st.median(vpds)) if vpds else 0,
        "best_ratio": round(ratios[0], 1) if ratios else None, "median_top3_ratio": round(st.median(top3r), 1) if top3r else None,
        "strong_channels": len(strong), "max_views_recent": max(views) if views else 0,
        "median_views_recent": round(st.median(views)) if views else 0,
        "comment_demand": cm.get("demand") if cm else None, "comments_scanned": cm.get("scanned") if cm else None,
        "demand_per_100": cm.get("demand_per_100") if cm else None,
        "top_videos": [{"url": f"https://www.youtube.com/watch?v={v['id']}", "title": v["title"], "channel": v["channel"],
                        "views": v["view_count"], "age_days": v["_age"], "vpd": round(v["_vpd"]),
                        "followers": v.get("channel_follower_count"), "ratio": round(v["_ratio"], 1) if v["_ratio"] else None,
                        "likes": v.get("like_count")} for v in best],
    })
if not rows:
    raise SystemExit(f"{DDIR}/searches.json has no queries to score; run yt_scan.py first.")
key = "score_final100" if COM else "score_pre75"
rows.sort(key=lambda x: -x[key])
json.dump(rows, open(f"{DDIR}/ranking.json", "w"), indent=1)
flds = [k for k in rows[0] if k != "top_videos"]
with open(f"{DDIR}/metrics.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=flds + ["video1", "video2", "video3"]); w.writeheader()
    for x in rows:
        d = {k: x[k] for k in flds}
        for i, v in enumerate(x["top_videos"][:3]): d[f"video{i+1}"] = v["url"]
        w.writerow(d)
for x in rows[:25]:
    print(x[key], x["query"], "| 30d", x["long_uploads_30d_filter"], "p90", x["pool_90d"], "vpd", x["best_vpd"], "ratio", x["median_top3_ratio"],
          "strong", x["strong_channels"], "sug", x["yt_suggest"], x["google_suggest"], "cd", x["comment_demand"])
