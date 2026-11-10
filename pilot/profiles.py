#!/usr/bin/env python3
"""Genre profiles shared by every pipeline step.

Select with the PROFILE environment variable (default: downtempo), e.g. `PROFILE=house ./run_daily.sh`.
The default profile keeps the original 2026-11-04 pilot paths (candidates.txt, data/<date>/);
every other profile gets its own candidates_<profile>.txt and data/<profile>/ tree.
`data/video_snapshots.csv` is shared: video ids are global, so one file is the time series for all profiles.
"""
import os, re

BASE = os.path.dirname(os.path.abspath(__file__))
DEFAULT = "downtempo"

# Listening context / mood modifiers combined with every genre head in suggest.py.
MODS = ["for", "vibes", "chill", "dark", "jazz", "study", "night", "rain", "cafe", "lounge", "deep",
        "ambient", "psychedelic", "90s", "female vocals", "relaxing", "sleep", "work", "focus", "noir",
        "cinematic", "melancholic", "sad", "smoky", "bar", "summer", "sunset", "mellow"]
EXTRA_MODS = ["late night", "driving", "gym", "workout", "party", "beach", "rooftop", "dinner", "morning",
              "afterhours", "underground", "melodic", "soulful", "slow", "2000s", "instrumental"]

PROFILES = {
    # heads: genre words crossed with MODS; bases: prefixes expanded a-z; title_re: a video title must match it
    # to count as on-genre; generic: query tokens that are not modifiers.
    "downtempo": {
        "bases": ["downtempo", "trip hop", "triphop", "downtempo mix", "trip hop mix", "trip hop playlist",
                  "downtempo playlist", "late night trip hop", "downtempo music", "chill trip hop"],
        "heads": ["downtempo", "trip hop"],
        "mods": MODS,
        "extra": ["downtempo for", "trip hop for", "music like massive attack", "music like portishead",
                  "songs like teardrop", "bristol sound", "dark jazz", "nu jazz downtempo", "chillout lounge"],
        "title_re": r"trip[\s\-]?hop|down[\s\-]?tempo",
        "generic": ["trip", "hop", "triphop", "downtempo"],
    },
    "house": {
        "bases": ["deep house", "organic house", "afro house", "melodic house", "house mix", "deep house mix",
                  "organic house mix", "afro house mix", "tech house mix", "house music playlist"],
        "heads": ["deep house", "organic house", "afro house", "house music"],
        "mods": MODS + EXTRA_MODS,
        "extra": ["house music for", "deep house for", "soulful house", "lofi house", "jazzy house", "ibiza sunset"],
        "title_re": r"\bhouse\b",
        "generic": ["house"],
    },
    "techno": {
        "bases": ["techno", "techno mix", "techno set", "melodic techno", "hard techno", "dub techno",
                  "hypnotic techno", "minimal techno", "techno playlist", "dark techno"],
        "heads": ["techno", "melodic techno", "dub techno"],
        "mods": MODS + EXTRA_MODS,
        "extra": ["techno for", "berlin techno", "peak time techno", "industrial techno", "acid techno", "techno rave"],
        "title_re": r"\btechno\b",
        "generic": ["techno"],
    },
    "rnb": {
        "bases": ["r&b", "rnb", "r&b mix", "rnb mix", "r&b playlist", "chill r&b", "90s r&b", "alternative r&b",
                  "slow jams", "r&b soul"],
        "heads": ["r&b", "rnb"],
        "mods": MODS + EXTRA_MODS,
        "extra": ["r&b for", "rnb for", "neo soul", "bedroom r&b", "dark r&b", "trapsoul", "slowed r&b"],
        "title_re": r"r\s?&\s?b|\brnb\b|r\s?n\s?b\b|neo[\s\-]?soul|slow jams|trap\s?soul",
        "generic": ["r&b", "rnb", "r", "b"],
    },
    "trap": {
        "bases": ["trap", "trap mix", "trap music", "trap playlist", "dark trap", "chill trap", "trap beats",
                  "trap soul", "phonk", "trap instrumental"],
        "heads": ["trap", "trap music"],
        "mods": MODS + EXTRA_MODS,
        "extra": ["trap for", "trap music for", "hard trap", "melodic trap", "latin trap", "trap wave", "drift phonk"],
        "title_re": r"\btrap\b|\bphonk\b",
        "generic": ["trap", "phonk"],
    },
}

GENERIC_COMMON = {"mix", "music", "playlist", "for", "the", "&", "songs", "and", "set", "dj"}


def name():
    p = os.environ.get("PROFILE", DEFAULT).strip().lower() or DEFAULT
    if p not in PROFILES:
        raise SystemExit(f"Unknown PROFILE '{p}'. Known: {', '.join(PROFILES)}")
    return p


def get(p=None):
    return PROFILES[p or name()]


def data_root(p=None):
    """Directory holding suggest_<date>.json and the <date>/ folders of a profile."""
    p = p or name()
    return os.path.join(BASE, "data") if p == DEFAULT else os.path.join(BASE, "data", p)


def day_dir(day, p=None):
    return os.path.join(data_root(p), day)


def candidates_file(p=None):
    p = p or name()
    return os.path.join(BASE, "candidates.txt" if p == DEFAULT else f"candidates_{p}.txt")


def snapshots_file():
    return os.path.join(BASE, "data", "video_snapshots.csv")


def title_re(p=None):
    return re.compile(get(p)["title_re"], re.I)


def generic_tokens(p=None):
    return GENERIC_COMMON | set(get(p)["generic"])


def suggest_prefixes(p=None):
    import string
    pr = get(p)
    out = []
    for b in pr["bases"]:
        out.append(b)
        out += [f"{b} {c}" for c in string.ascii_lowercase]
    for g in pr["heads"]:
        out += [f"{g} {m}" for m in pr["mods"]] + [f"{m} {g}" for m in pr["mods"]]
    out += pr["extra"]
    return list(dict.fromkeys(out))
