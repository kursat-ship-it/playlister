#!/usr/bin/env python3
"""Step 1b: draft the query list of a profile from its newest suggest_*.json.

Usage: PROFILE=house python pick_candidates.py [max=80]
Writes candidates_<profile>.txt ONLY if it does not exist yet; a curated list is never overwritten
(the downtempo candidates.txt was curated by hand and stays as it is). Review the draft before yt_scan.py.

Kept: autocomplete rows that name the genre, read like something a listener types to press play (not a question,
tutorial or gear search), are 2-6 words long, and were returned for at least two different prefixes or by both
YouTube and Google. No network.
"""
import glob, json, os, sys
import profiles, radar_lib as rl


def pick(agg, genre_re, limit=80):
    rows = []
    for q, a in agg.items():
        n = len(q.split())
        if not (2 <= n <= 6) or not genre_re.search(q) or not rl.is_listening_query(q):
            continue
        if not (len(a["prefixes"]) >= 2 or (a["yt_hits"] and a["google_hits"])):
            continue
        rows.append((-(2 * a["yt_hits"] + a["google_hits"]), q))     # YouTube rows weigh more: that is where sets live
    return [q for _, q in sorted(rows)[:limit]]


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 80
    out = profiles.candidates_file()
    if os.path.exists(out):
        print(f"{os.path.basename(out)} already exists; left untouched."); return
    files = sorted(glob.glob(os.path.join(profiles.data_root(), "suggest_*.json")))
    if not files:
        raise SystemExit("No suggest_*.json for this profile yet; run suggest.py first.")
    qs = pick(json.load(open(files[-1]))["agg"], profiles.title_re(), limit)
    with open(out, "w") as f:
        f.write(f"# Draft from {os.path.basename(files[-1])} (pick_candidates.py). One query per line; edit freely.\n")
        f.write("\n".join(qs) + "\n")
    print(f"wrote {len(qs)} queries to {os.path.basename(out)}")


if __name__ == "__main__":
    main()
