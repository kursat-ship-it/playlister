#!/usr/bin/env bash
# Free manual rerun: suggest -> (draft queries) -> YouTube snapshot -> score -> comments (top 15) -> rescore
#                    -> rising videos -> title phrases + Spotify check worksheet
# Genre: PROFILE=downtempo (default) | house | techno | rnb | trap      e.g.  PROFILE=house ./run_daily.sh
# Run it by hand every few days: the second snapshot turns view-speed estimates into measured slopes.
# Scheduling it (cron etc.) is deliberately left out; see AGENTS.md "Güvenlik ve kapsam" before automating.
set -e
cd "$(dirname "$0")"
[ -d .venv ] || { python3 -m venv .venv && .venv/bin/pip install -q -U yt-dlp; }
. .venv/bin/activate
pip install -q -U yt-dlp >/dev/null 2>&1 || true
python suggest.py            # ~6-10 min (prefixes x 2 sources, throttled)
python pick_candidates.py    # drafts candidates_<profile>.txt once; never overwrites a curated list
python yt_scan.py            # ~30 min first run, faster with overlap
python score.py
python comments.py 15
python score.py
python rising.py             # video level: rising / breakout / early
python opportunities.py      # shared title phrases -> query packages -> data/<date>/spotify_checklist.md
