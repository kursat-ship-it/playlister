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
        o["query_package"] = rl.query_package(o, genre, baselines)
        o["spotify_check"] = {"query_coverage": "unknown", "queries": []}     # filled in by hand, see worksheet
    return {"date": day, "generated_on": datetime.date.today().isoformat(), "profile": profile or profiles.name(),
            "hot_videos": len(hot), "measured_videos": rising.get("measured", 0),
            "suggest_file": os.path.basename(files[-1]) if files else None,
            "limits": ["YouTube views and autocomplete are YouTube/Google interest, not Spotify search volume.",
                       "Spotify competition is NOT checked by this script; spotify_check stays unknown until the UI check is done.",
                       "vpd_basis=estimate is views/age from a single snapshot, not a measured slope."],
            "opportunities": ops}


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
    return "\n".join(L) + "\n"


def main():
    day = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    res = build(day)
    ddir = profiles.day_dir(day)
    json.dump(res, open(os.path.join(ddir, "opportunities.json"), "w"), indent=1, ensure_ascii=False)
    open(os.path.join(ddir, "spotify_checklist.md"), "w").write(worksheet(res))
    print(f"{day} {res['profile']}: {len(res['opportunities'])} phrases from {res['hot_videos']} hot videos")
    for o in res["opportunities"]:
        print(f"{o['intent_level']:16} ch={o['channels']} v={o['videos']} sug={'Y' if o['yt_suggest'] else '-'} | {o['phrase']} -> {o['query_package']['medium_tail']}")


if __name__ == "__main__":
    main()
