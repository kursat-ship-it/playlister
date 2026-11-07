#!/usr/bin/env bash
# Free daily rerun: suggest -> YouTube snapshot -> score -> comments (top 15) -> rescore
set -e
cd "$(dirname "$0")"
[ -d .venv ] || { python3 -m venv .venv && .venv/bin/pip install -q -U yt-dlp; }
. .venv/bin/activate
pip install -q -U yt-dlp >/dev/null 2>&1 || true
python suggest.py            # ~6 min (388 prefixes x 2 sources, throttled)
python yt_scan.py            # ~30 min first run, faster with overlap
python score.py
python comments.py 15
python score.py
# cron example: 0 9 * * * /workspace/playlister-pilot/run_daily.sh >> /workspace/playlister-pilot/daily.log 2>&1
