# Playlister pilot — rising YouTube sets/mixes → Spotify playlist ideas

Goal (user, 2026-11-10): find long-form YouTube videos that are **rising or likely to rise**, extract the **searchable phrase** in their titles, and hand over a query package to check by hand on Spotify, so a playlist can be opened where people search and strong playlists are missing. Naming (decided 2026-11-10): theme videos are named after the phrase several channels share, DJ sets of a known creator after the exact video title (`../docs/DECISIONS.md`). Method: `../docs/ORGANIK_BUYUME.md`.

Started as a downtempo / trip hop pilot (2026-11-04); now profile-based. Everything is free: Google/YouTube suggest + `yt-dlp` (no API keys), Spotify public embed pages, Deezer public search API and MusicBrainz for track verification.

## Genre profiles

`PROFILE` selects the genre (`profiles.py`): `downtempo` (default), `house`, `techno`, `rnb`, `trap`. The default keeps the pilot paths (`candidates.txt`, `data/<date>/`); any other profile uses `candidates_<profile>.txt` and `data/<profile>/<date>/`. `data/video_snapshots.csv` is shared. Only `downtempo` has been run so far; the other profiles' prefix lists and title filters are untested against live data, so read the first `rising.csv` critically.

## Pipeline (YouTube demand side)

`./run_daily.sh` runs the whole thing (first run ≈40 min; creates `.venv` with `yt-dlp` automatically):

| Step | Script | Output |
|---|---|---|
| 1 | `suggest.py` | `data/suggest_<date>.json` — profile prefixes (388 for downtempo) × YouTube + Google autocomplete |
| 1b | `pick_candidates.py` | drafts `candidates_<profile>.txt` from autocomplete if the file does not exist; never overwrites |
| 2 | `yt_scan.py` | `data/<date>/searches.json`, `video_details.json`; appends `data/video_snapshots.csv` (daily view log → real view-velocity slopes after a few days) |
| 3 | `score.py [date]` | `data/<date>/metrics.csv`, `ranking.json` |
| 4 | `comments.py [N] [date]` | `data/<date>/comments.json` (+ `comments_raw.json`) for the top-N queries; then `score.py` is rerun |
| 5 | `rising.py [date]` | `data/<date>/rising.json`, `rising.csv` — every on-genre long video labelled `rising` / `breakout` / `early` / `steady` / `fading` |
| 6 | `opportunities.py [date]` | `data/<date>/opportunities.json`, `spotify_checklist.md` — title phrases shared by ≥2 channels, each with a query package |

Steps 1, 2 and 4 use the network. If YouTube answers video pages with its "Sign in to confirm you're not a bot" check (seen on 2026-11-10 from a cloud container after ~35 videos), `yt_scan.py` stops after 8 refusals, saves what it has, exits non-zero so the later steps do not run on a partial snapshot, and continues from the same point on the next run. The check is not worked around; run from a home connection. Steps 1b, 3, 5 and 6 are offline and can be rerun on any old date folder.

Query list: `candidates.txt` (one query per line, curated from suggest output — edit freely).

### Run

```bash
cd pilot
chmod +x run_daily.sh
./run_daily.sh                 # needs python3 + internet only
PROFILE=house ./run_daily.sh   # another genre
python3 -m unittest discover -s tests   # offline tests, stdlib only
```

Repeat runs matter: `video_snapshots.csv` grows by one snapshot per video per run day, so velocity becomes a measured slope instead of a views/age estimate. Run it by hand every few days. No cron line is shipped: `../AGENTS.md` asks for a platform-policy check before any scheduler.

### Rising videos (`rising.py`, logic in `radar_lib.py`)

Per video: `lifetime_vpd` = views/age (estimate), `recent_vpd` = view gain since the previous snapshot per day (measured), `accel` = `recent_vpd` / the speed before it, `ratio` = views/subscribers.

| Label | Rule |
|---|---|
| `fading` | ≥3 snapshots and the last window is under half the speed of the one before |
| `rising` | measured, ≥300 views/day, `accel` ≥ 1.2 |
| `breakout` | ≤30 days old, ≥5,000 views, ≥300/day, and views ≥ 2× subscribers or ≥3,000/day |
| `early` | ≤14 days old, ≥300/day, views ≥ 0.5× subscribers |
| `steady` | everything else |

`score` (sort key, 0–100) = 45·speed + 25·ratio + 15·freshness + 15·acceleration; without a second snapshot the acceleration part is 0. `vpd_basis` says whether the speed is `measured` or an `estimate`.

### Title phrases (`opportunities.py`)

Titles of `rising`/`breakout`/`early` videos are split at separators and turned into 2–5 word phrases. A phrase is kept when videos from **at least two channels** share it and it names the genre or a listening context. Levels follow `../AGENTS.md`: `medium_tail` (genre + modifier; the main candidates), `context_only` (mood phrase, kept only if autocomplete has it), `broad_baseline`, `creator_identity`. Each phrase gets a query package: one broad baseline, two medium-tail, one channel/set identity query and the exact video title. Videos whose phrase no second channel uses are not dropped (user, 2026-11-10): they go to `single_channel_candidates` when the video has evidence of its own, i.e. views ≥ 5× subscribers (`SOLO_MIN_RATIO`) or a genre + modifier phrase that autocomplete knows. Thinner YouTube evidence, same Spotify check.

Naming rule (user decision 2026-11-10, `naming_mode` in `radar_lib.py`): a video whose title carries a shared phrase is a `theme` video and the playlist is named after the phrase; a DJ set (`dj set`, `live set`, `b2b`, `boiler room`, `live at` …) from a known creator (≥50,000 subscribers, or the channel name appears in autocomplete) gets `exact_title`; a set from an unknown creator with no shared phrase is `hold_unknown_set`. The exact-title candidates are listed in `set_title_candidates` and in their own worksheet section.

`spotify_checklist.md` is the worksheet for the manual Spotify UI check; the script never contacts Spotify and never states a competition result.

### Query score (`score.py`, 0–100)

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

## 2026-12-07 bakım notları

- `suggest.py` prefix başına ham cevapları artık yazmaz (hiçbir betik okumuyordu); gerekirse `SAVE_RAW=1`.
- `yt_scan.py` ve `comments.py` geçici hatayı (ağ, 5xx, bot kontrolü) önbelleğe yazmaz; yalnız `private`/`unavailable` videolar kalıcı boş kaydedilir. Aynı gün yeniden çalıştırma eksikleri tamamlar.
- `score.py` boş `searches.json`'da anlaşılır mesajla durur; `clamp` `radar_lib`'den gelir.
- `radar_lib`: ASCII yerine Latin alfabesi kabul edilir (café, música, türkü); başka alfabeler elenir. Bağlam kelimelerinin sıralaması her çalıştırmada aynıdır.
- Tracklist ayrıştırma tek yerde: `tracklists_lib.py` (`tracklists_parse.py` ve `tracklists_report.py` kullanır, `exec` yok). Deezer doğrulaması tek yerde: `seeds_lib.py`.
