#!/usr/bin/env python3
"""Step 7: rising videos -> searchable title phrases -> Spotify query packages + a manual check worksheet.

Usage: python opportunities.py [YYYY-MM-DD]      (PROFILE env var selects the genre)
Reads  data/<date>/rising.json (made by rising.py) + the newest suggest_*.json. No network.
Writes data/<date>/opportunities.json and data/<date>/spotify_checklist.md.

A phrase becomes an opportunity only when rising/breakout/early videos from at least two different channels share it:
one channel repeating its own title is a creator, several channels converging on the same words is a theme.
This script never touches Spotify. Competition is checked by hand in the Spotify UI (search box -> wait ->
Playlists tab), and the worksheet is where those observations are recorded.
"""
import datetime, glob, json, os, sys
import profiles, radar_lib as rl

SOLO_MIN_RATIO = 5      # views >= 5x subscribers: the audience came from search/recommendation, not from the channel
SOLO_TOP = 15

LEVEL_TR = {"medium_tail": "tema + tür (ana aday)", "context_only": "bağlam/mood (türle birleştir)",
            "broad_baseline": "geniş baseline (tek başına hedef değil)", "creator_identity": "kanal/set kimliği (ikincil)"}


def build(day, profile=None):
    ddir = profiles.day_dir(day, profile)
    rising = json.load(open(os.path.join(ddir, "rising.json")))
    files = sorted(glob.glob(os.path.join(profiles.data_root(profile), "suggest_*.json")))
    sug = json.load(open(files[-1]))["agg"] if files else {}
    genre, generic = profiles.title_re(profile), profiles.generic_tokens(profile)
    hot = [r for r in rising["rows"] if r["label"] in rl.HOT]
    try:
        baselines = [l.strip() for l in open(profiles.candidates_file(profile)) if l.strip() and not l.startswith("#")]
    except FileNotFoundError:
        baselines = []
    baselines = [b for b in baselines if len(b.split()) <= 3 and b.split()[-1] in ("mix", "playlist", "music")]
    ops = rl.mine_phrases(hot, genre, generic, sug)
    for o in ops:
        o["naming"] = "theme"
        o["query_package"] = rl.query_package(o, genre, baselines)
        o["spotify_check"] = {"query_coverage": "unknown", "queries": []}     # filled in by hand, see worksheet
    # Naming rule (user, 2026-11-10): theme videos -> shared phrase; known DJ sets -> the video's exact title.
    themes = [o["phrase"] for o in ops if o["intent_level"] in ("medium_tail", "context_only")]
    sets, modes, unnamed = [], {}, []
    for v in hot:
        n = rl.naming_mode(v, themes, sug)
        if n["mode"] == "none":
            unnamed.append(v)
        modes[n["mode"]] = modes.get(n["mode"], 0) + 1
        if n["mode"] in ("exact_title", "hold_unknown_set"):
            sets.append({**{k: v[k] for k in ("url", "title", "channel", "views", "age_days", "vpd", "vpd_basis", "ratio", "label")},
                         "naming": n["mode"], "playlist_title": v["title"] if n["mode"] == "exact_title" else None,
                         "evidence": {k: n[k] for k in ("subscribers", "known_by_subscribers", "autocomplete_with_channel_name")},
                         "theme_alternatives": n["theme_phrases"],
                         "spotify_check": {"query_coverage": "unknown", "queries": []}})
    sets.sort(key=lambda s: (s["naming"] != "exact_title", -s["vpd"]))
    # Single-channel candidates (user, 2026-11-10): one channel using a title does not make it a bad idea. A video with
    # no shared phrase still becomes a candidate when it has evidence of its own: it travelled far beyond its channel
    # (views >= SOLO_MIN_RATIO x subscribers) or its phrase is something people already autocomplete.
    solo = []
    for o in rl.mine_phrases(unnamed, genre, generic, sug,
                             min_channels=1, top=200, solo=True):
        best = o["top_videos"][0]
        strong_ratio = (best["ratio"] or 0) >= SOLO_MIN_RATIO
        if not (strong_ratio or o["yt_suggest"] or o["google_suggest"]):
            continue
        o["naming"], o["evidence_tier"] = "theme", "single_channel"
        o["own_evidence"] = {"views_per_subscriber": best["ratio"], "strong_ratio": strong_ratio,
                             "autocomplete": bool(o["yt_suggest"] or o["google_suggest"])}
        o["query_package"] = rl.query_package(o, genre, baselines)
        o["spotify_check"] = {"query_coverage": "unknown", "queries": []}
        solo.append(o)
    solo.sort(key=lambda o: (-(o["own_evidence"]["strong_ratio"] + o["own_evidence"]["autocomplete"]), -o["strength"]))
    solo = solo[:SOLO_TOP]
    return {"date": day, "generated_on": datetime.date.today().isoformat(), "profile": profile or profiles.name(),
            "hot_videos": len(hot), "measured_videos": rising.get("measured", 0),
            "suggest_file": os.path.basename(files[-1]) if files else None,
            "limits": ["YouTube views and autocomplete are YouTube/Google interest, not Spotify search volume.",
                       "Spotify competition is NOT checked by this script; spotify_check stays unknown until the UI check is done.",
                       "vpd_basis=estimate is views/age from a single snapshot, not a measured slope."],
            "naming_rule": "theme videos -> phrase shared by >=2 channels; DJ sets of a known creator -> exact video title; "
                           "sets of an unknown creator are held (decision 2026-11-10, docs/DECISIONS.md)",
            "naming_modes": modes, "opportunities": ops, "single_channel_candidates": solo,
            "set_title_candidates": sets}


def worksheet(res):
    L = [f"# Spotify kontrol listesi — {res['profile']} — {res['date']}", "",
         f"Kaynak: `{res['date']}` YouTube snapshot’ı, {res['hot_videos']} yükselen/breakout/erken video "
         f"({res['measured_videos']} videoda ölçülmüş hız). Autocomplete: `{res['suggest_file']}`.", "",
         "Bu liste **fırsat listesi değil, kontrol sırasıdır**. YouTube ilgisi Spotify talebi değildir; Spotify arama hacmi "
         "ölçülemez. Her sorgu için Spotify’da: arama alanına yaz → sonuçları bekle → **Playlists** sekmesine tıkla → "
         "görünen kartları kaydet. `All` görünümü veya doğrudan URL kontrol sayılmaz.", "",
         "Kart sınıfları: `exact_same_set`, `theme_competitor`, `genre_adjacent`, `word_match_only`, `spotify_created`, `unknown`. "
         "Sorgu durumu: `completed` (boş liste de olabilir) veya `access_issue`.", ""]
    for i, o in enumerate(res["opportunities"], 1):
        q = o["query_package"]
        sug = " + ".join(n for n, ok in (("YouTube", o["yt_suggest"]), ("Google", o["google_suggest"])) if ok) or "yok"
        L += [f"## {i}. `{o['phrase']}`", "",
              f"- Seviye: {LEVEL_TR[o['intent_level']]}",
              f"- YouTube kanıtı: {o['videos']} video / {o['channels']} farklı kanal; etiketler {o['labels']}; "
              f"toplam ~{o['sum_vpd']:,} izlenme/gün; medyan izlenme/abone {o['median_ratio']}×",
              f"- Autocomplete’te aynen geçiyor mu: {sug}",
              f"- Başlıklarda birlikte geçen bağlamlar: {', '.join(f'{w} ({n})' for w, n in o['contexts']) or '—'}"]
        if o.get("narrower_variants"):
            L.append(f"- Daha dar varyantlar: {', '.join('`' + v + '`' for v in o['narrower_variants'])}")
        L += ["", "Kanıt videoları:"]
        for v in o["top_videos"][:3]:
            sp = f"{v['vpd']:,}/gün ({'ölçüm' if v['vpd_basis'] == 'measured' else 'tahmin'})"
            L.append(f"- [{v['title']}]({v['url']}) — {v['channel']}, {v['views']:,} izlenme, {v['age_days']} gün, {sp}, {v['label']}")
        L += ["", "| Sorgu | Niyet | Durum | Zaman / locale / oturum | Güçlü rakipler (ad, sahip, takipçi) | Sınıf |", "|---|---|---|---|---|---|"]
        rows = [(q["broad_baseline"], "broad baseline")] + [(m, "medium-tail") for m in q["medium_tail"]] \
            + [(q["creator_identity"], "kanal/set kimliği"), (q["exact_title"], "birebir video başlığı")]
        for query, level in rows:
            if query:
                L.append(f"| `{query.replace('|', '/')}` | {level} |  |  |  |  |")
        L += ["", "Karar (`öner` / `beklet` / `ele` / `yetersiz kanıt`): ", "Playlist adı (tema öne, kanal adı ikincil): ", ""]
    if not res["opportunities"]:
        L.append("Bu snapshot’ta en az iki kanalın paylaştığı yükselen bir başlık ifadesi yok.")
    L += ["", "# Tek kanallı adaylar", "",
          "Bu ifadeleri şimdilik tek bir kanal kullanıyor. Bu, fikrin kötü olduğunu göstermez; yalnızca YouTube kanıtı daha "
          f"incedir. Listeye girme şartı: video abone sayısının en az {SOLO_MIN_RATIO} katı izlenmiş **veya** ifade autocomplete’te "
          "geçiyor. Karar yine Spotify tarafında verilir: aranıyor mu, üst sıralar zayıf mı.", ""]
    for o in res.get("single_channel_candidates", []):
        v, q, e = o["top_videos"][0], o["query_package"], o["own_evidence"]
        L += [f"## `{o['phrase']}`", "",
              f"- [{v['title']}]({v['url']}) — {v['channel']}, {v['views']:,} izlenme, {v['age_days']} gün, {v['vpd']:,}/gün "
              f"({'ölçüm' if v['vpd_basis'] == 'measured' else 'tahmin'}), {v['label']}",
              f"- Kendi kanıtı: izlenme/abone {e['views_per_subscriber']}×; autocomplete: {'var' if e['autocomplete'] else 'yok'}", "",
              "| Sorgu | Niyet | Durum | Zaman / locale / oturum | Güçlü rakipler (ad, sahip, takipçi) | Sınıf |", "|---|---|---|---|---|---|"]
        for query, level in [(q["broad_baseline"], "broad baseline")] + [(m, "medium-tail") for m in q["medium_tail"]] \
                + [(q["exact_title"], "birebir video başlığı")]:
            if query:
                L.append(f"| `{query.replace('|', '/')}` | {level} |  |  |  |  |")
        L += ["", "Karar (`öner` / `beklet` / `ele` / `yetersiz kanıt`): ", ""]
    if not res.get("single_channel_candidates"):
        L += ["Bu snapshot’ta kendi kanıtı yeterli tek kanallı aday yok.", ""]
    L += ["", "# Birebir başlık adayları — DJ setleri", "",
          "Kural (10 Kasım 2026 kararı): tema videosunda ortak ifade, **tanınmış** DJ setinde birebir video başlığı. "
          f"“Tanınmış” vekil ölçütü: kanal {rl.KNOWN_SUBS:,}+ abone veya kanal adı autocomplete’te geçiyor. Bu, adın Spotify’da "
          "arandığını kanıtlamaz; DJ adını Spotify arama kutusuna yazıp tamamlamaya ve aynı setin playlistine elle bak.", ""]
    exact = [s for s in res["set_title_candidates"] if s["naming"] == "exact_title"]
    held = [s for s in res["set_title_candidates"] if s["naming"] != "exact_title"]
    for s in exact:
        e = s["evidence"]
        L += [f"## `{s['title'].replace('`', '')}`", "",
              f"- [{s['channel']}]({s['url']}) — {s['views']:,} izlenme, {s['age_days']} gün, {s['vpd']:,}/gün "
              f"({'ölçüm' if s['vpd_basis'] == 'measured' else 'tahmin'}), {s['label']}",
              f"- Tanınmışlık kanıtı: {e['subscribers'] or 'bilinmiyor'} abone; autocomplete: {', '.join(e['autocomplete_with_channel_name']) or 'yok'}",
              f"- Tema alternatifi: {', '.join('`' + t + '`' for t in s['theme_alternatives']) or 'yok'}", "",
              "| Sorgu | Durum | Zaman / locale / oturum | Aynı set playlisti var mı (ad, sahip, takipçi) | Sınıf |", "|---|---|---|---|---|",
              f"| `{s['title'].replace('|', '/')}` |  |  |  |  |", f"| `{s['channel']}` |  |  |  |  |", "",
              "Karar (`öner` / `beklet` / `ele` / `yetersiz kanıt`): ", ""]
    if not exact:
        L += ["Bu snapshot’ta tanınmış bir kanala ait yükselen DJ seti yok.", ""]
    if held:
        L += ["Bekletilen setler (kanalın tanındığına dair kanıt yok, ortak tema ifadesi de taşımıyor):", ""]
        L += [f"- [{s['title']}]({s['url']}) — {s['channel']}, {s['evidence']['subscribers'] or '?'} abone, {s['vpd']:,}/gün" for s in held]
        L.append("")
    return "\n".join(L) + "\n"


def main():
    day = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    res = build(day)
    ddir = profiles.day_dir(day)
    json.dump(res, open(os.path.join(ddir, "opportunities.json"), "w"), indent=1, ensure_ascii=False)
    open(os.path.join(ddir, "spotify_checklist.md"), "w").write(worksheet(res))
    print(f"{day} {res['profile']}: {len(res['opportunities'])} phrases from {res['hot_videos']} hot videos; naming modes {res['naming_modes']}; "
          f"{len(res['single_channel_candidates'])} single-channel candidates")
    for o in res["opportunities"]:
        print(f"{o['intent_level']:16} ch={o['channels']} v={o['videos']} sug={'Y' if o['yt_suggest'] else '-'} | {o['phrase']} -> {o['query_package']['medium_tail']}")


if __name__ == "__main__":
    main()
