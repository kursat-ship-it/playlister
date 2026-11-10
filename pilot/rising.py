#!/usr/bin/env python3
"""Step 6: video-level radar — which long-form YouTube videos are rising now or look likely to.

Usage: python rising.py [YYYY-MM-DD]      (PROFILE env var selects the genre)
Reads  data/<date>/video_details.json + data/video_snapshots.csv (no network).
Writes data/<date>/rising.json and rising.csv.

With one snapshot every speed is an estimate (views / age). From the second run on, speed and acceleration are
measured from the snapshot log, so run yt_scan.py again a few days later before trusting the 'rising' label.
"""
import csv, datetime, json, os, sys
import profiles, radar_lib as rl


def build(day, profile=None):
    ddir = profiles.day_dir(day, profile)
    details = json.load(open(os.path.join(ddir, "video_details.json")))
    snaps = rl.load_snapshots(profiles.snapshots_file())
    today = datetime.date.fromisoformat(day)
    genre = profiles.title_re(profile)
    rows = []
    for v in details.values():
        if not v or not genre.search(v.get("title") or ""):
            continue
        s = rl.video_signal(v, today, snaps.get(v["id"], ()))
        if s:
            rows.append(s)
    rows.sort(key=lambda r: -r["score"])
    return rows


def main():
    day = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    rows = build(day)
    ddir = profiles.day_dir(day)
    measured = sum(1 for r in rows if r["vpd_basis"] == "measured")
    counts = {l: sum(1 for r in rows if r["label"] == l) for l in ("rising", "breakout", "early", "steady", "fading")}
    json.dump({"date": day, "profile": profiles.name(), "videos": len(rows), "measured": measured, "labels": counts,
               "note": "YouTube interest only; not Spotify demand. vpd_basis=estimate means views/age, not a measured slope.",
               "rows": rows}, open(os.path.join(ddir, "rising.json"), "w"), indent=1, ensure_ascii=False)
    if rows:
        with open(os.path.join(ddir, "rising.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(f"{day} {profiles.name()}: {len(rows)} on-genre long videos, {measured} with a measured slope, labels={counts}")
    for r in [r for r in rows if r["label"] in rl.HOT][:20]:
        print(f"{r['score']:5.1f} {r['label']:8} {r['vpd']:>6}/d({r['vpd_basis'][:3]}) x{r['ratio']} {r['age_days']}d | {r['title'][:80]} | {r['channel']}")


if __name__ == "__main__":
    main()
