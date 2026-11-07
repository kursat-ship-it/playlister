# Playlister pilot — downtempo / trip hop, English-speaking market (2026-11)

Goal: find YouTube videos/queries with **positive demand momentum** where **Spotify competition is weak**, then open Spotify playlists that mirror those videos. Everything is free: Google/YouTube suggest + `yt-dlp` (no API keys), Spotify public embed pages, Deezer public search API and MusicBrainz for track verification.

## Pipeline (YouTube demand side)

`./run_daily.sh` runs the whole thing (first run ≈40 min; creates `.venv` with `yt-dlp` automatically):

| Step | Script | Output |
|---|---|---|
| 1 | `suggest.py` | `data/suggest_<date>.json` — 388 prefixes × YouTube + Google autocomplete |
| 2 | `yt_scan.py` | `data/<date>/searches.json`, `video_details.json`; appends `data/video_snapshots.csv` (daily view log → real view-velocity slopes after a few days) |
| 3 | `score.py [date]` | `data/<date>/metrics.csv`, `ranking.json` |
| 4 | `comments.py [N] [date]` | `data/<date>/comments.json` (+ `comments_raw.json`) for the top-N queries; then `score.py` is rerun |

Query list: `candidates.txt` (one query per line, curated from suggest output — edit freely).

### Run

```bash
cd pilot
chmod +x run_daily.sh
./run_daily.sh                 # needs python3 + internet only
# daily cron (09:00 local):
# 0 9 * * * /path/to/pilot/run_daily.sh >> /path/to/pilot/daily.log 2>&1
```

Daily logging matters: `video_snapshots.csv` grows by one snapshot per video per day, so velocity becomes a measured slope instead of a views/age estimate.

### Score (0–100)

Score = 20·Demand + 10·Supply + 15·Velocity + 15·MultiChannel + 15·Outlier + 25·CommentDemand
- Demand = 0.5·[in YT suggest] + 0.25·[in Google suggest] + 0.25·min(suggest_hits/5, 1)
- Supply = min(on-query long (>20 min) uploads this month / 20, 1)
- Velocity = mean over top-3 on-query ≤90-day videos (≥15 min) of clamp((log10(views/day) − 2) / 2.5)  (100/day → 0, ~31.6k/day → 1)
- MultiChannel = min(#distinct channels with an on-query ≤90d video having ≥20k views, or ≥2× subs and ≥5k views, / 8, 1)
- Outlier = clamp(log2(median of top-3 views/subscribers, videos ≥5k views) / 8)  (256× → 1)
- CommentDemand = min(demand comments per 100 scanned / 5, 1); demand = "Spotify/Apple/SoundCloud/where to listen", "tracklist / song name / ID?", playlist asks

## Tracklists & Spotify side

- `tracklists_fetch.py` → `data/2026-11-04/tracklist_raw.json` (descriptions, chapters, comments of the 19 candidates)
- `tracklists_wide.py` → `tracklist_wide_raw.json` (68 more videos, descriptions/chapters only)
- `tracklists_parse.py` (AI-filler detection, chapter/tracklist parsing) + `tracklists_report.py` → `candidates_tracklists.md/.json`
- `data/spotify_embed/<playlist_id>.html/.json` — competing Spotify playlists read from public embed pages (`__NEXT_DATA__` → `trackList`)

## Seed playlists

Most candidate videos are AI / channel-original music, so each seed is ~15 **real released tracks** matching that video's mood (live-set videos: the artist's own tracks + similar artists).

- `seeds_candidates.py` — hand-curated candidates per video
- `seeds_verify.py` (+ `seeds_lib.py`) — verifies each track on the Deezer search API; `seeds_extra.py`, `artist_top.py` top-ups; `mb_check.py` — MusicBrainz check for the Seven Beats tracklist
- `seeds_write.py` → **`playlist_seeds.md`** (format: `Video title (URL)` then `Artist - Track` lines)
- Verification logs: `seeds_verified.json`, `seeds_extra.json`, `data/seeds_verification.json`, `data/seven_mb.json`

Result: 19 videos × ~15 tracks (284, all Deezer-verified) + Seven Beats real tracklist 21/24 (7 Deezer + 14 MusicBrainz-only — these may be missing on Spotify). 55 unverifiable candidates dropped; nothing invented.

## Not included
`.venv/`, `__pycache__/`, `*.log`/`*.err`, `data/deezer_cache.json` (API cache, regenerable).
