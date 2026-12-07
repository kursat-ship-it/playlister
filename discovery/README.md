# Haftalık keşif rutini (tür sorgusu olmadan)

2026-12-07 denemesinde ([rapor](../reports/discovery/2026-12-07/TAKTIK_DENEMESI.md)) en iyi çalışan taktikler bu klasörde rutine çevrildi.

## Kurulum (bir kez)

```bash
pip install yt-dlp                     # gerekirse --break-system-packages
npm i -g playwright && npx playwright install chromium   # Spotify ve takipçi betikleri için (bulut ortamında hazır gelir)
cd discovery && python3 -m unittest discover -s tests   # çevrimdışı testler
```

## Tur akışı (haftada bir)

1. `python3 discovery/weekly.py` → `rss outliers chain clusters suggest`. Çıktı `data/discovery/<tarih>/`. O gün klasörü doluysa yeni tur otomatik `<tarih>-2`, `-3`... klasörüne yazılır (aynı klasöre devam: `--resume`); tek adım çalıştırmak (`weekly.py clusters`) o günün son klasörünü kullanır.
2. **429 aldıysa** (`chain_pending.json` dolu): `fallback_queries.json`'daki her satırın `arguments`'ı ile Composio `YOUTUBE_SEARCH_YOU_TUBE`, istersen bulunan videolar için `YOUTUBE_GET_VIDEO_DETAILS_BATCH`. Yanıtları `{ "<tohum_video_id>": <yanıt> }` biçiminde bir JSON'a kaydet (tek yanıt ya da liste de olur), sonra:
   `python3 discovery/weekly.py ingest --ingest sonuc.json` → `python3 discovery/weekly.py clusters suggest`.
3. `clusters.json`'dan aday kümeleri seç (açılmış/kapalı temalar `clusters_done.json`'da, bakma). `risk` bayrağını ve `suggest.json`'ı oku.
4. Aday başına sorgu paketi (1 geniş, 2 medium-tail, 1 kimlik; `AGENTS.md` 2. madde) → `queries.json` = sorgu metinlerinin dizisi, ör. `["offline for a while", "dark ambient drive"]` →
   `NODE_PATH=$(npm root -g) node discovery/spotify_search.js queries.json data/discovery/<tarih>/spotify_search.json`.
5. `NODE_PATH=$(npm root -g) node discovery/followers.js` → açılmış listelerin save sayısı `data/discovery/playlist_saves.csv`'ye ve `theme_status[tema].saves`'e yazılır.
6. Rapor `reports/discovery/<tarih>/`; yeni açılan/kapanan temaları `watchlist.json` → `theme_status`'a yaz; `watchlist_candidates.json` ve yedek yoldan gelen kanalları ekle.
7. **Commit:** `data/discovery/` (özellikle `video_snapshots.csv`, `playlist_saves.csv`, `state.json`) ve `watchlist.json`. Bulut oturumu geçicidir; snapshot commit'lenmezse bir sonraki turda hız ölçülemez.

## Adımlar

| Adım | Ne yapar | Kaynak |
|---|---|---|
| `rss` | `watchlist.json` kanallarının son yüklemeleri, izlenme/gün, beğeni/1000 izlenme, tema özeti (`theme_summary.json`). İzlenmeler `data/discovery/video_snapshots.csv`'ye eklenir; sonraki turda hız ölçülür (`vpd_basis`: `measured` = iki gözlem farkı, `estimate` = izlenme/yaş) | YouTube kanal RSS (hesapsız, limit sorunu yok; beğeni `media:starRating`) |
| `outliers` | Kanal medyanının çok üstünde izlenen son 21 günlük videolar → `chain_seeds.json`. Açılmış/kapalı temaların kanalları hiç çekilmez. 5000+ izlenmede 1000 izlenmeye 1 beğeniden azı `low_engagement` (şişirilmiş/reklamlı izlenme): sona iner, tohum olmaz | yt-dlp flat + RSS |
| `chain` | Tohum videoların yanındaki önerilen videolar. 429 ilk istekte de gelebilir; art arda 2 hatada durur, kalanları `chain_pending.json`'a, yedek arama argümanlarını `fallback_queries.json`'a yazar. Son 24 saatte 429 alındıysa (`state.json`) watch sayfalarını hiç denemez, doğrudan yedek sorguları yazar (`--force-chain` ile dene) | watch sayfası (hesapsız) |
| `ingest` | 429 yedeğinin Data API/Composio yanıtlarını `chain.json`'a ekler (`--ingest dosya...`) | elle kaydedilen JSON |
| `clusters` | Aynı başlık kalıbını kullanan ≥3 farklı kanal = kopya kümesi. Başlıklar NFKC ile normalleştirilir (𝐆𝐀𝐍𝐆𝐒𝐓𝐄𝐑 → gangster). Kanallarının yarısı açılmış/kapalı temada olan ya da tema adını taşıyan kümeler `clusters_done.json`'a ayrılır (`--include-done` ile hepsi). Risk bayrağı: `independent_channels` (benzer adlı kanallar tek sayılır), `ai_hint_channels` (AI ibaresi; zayıf sinyal). Yeni kümelerden yeni kanallar `watchlist_candidates.json` | zincir + RSS başlıkları |
| `suggest` | Yeni kümelerin ilk 30 kalıbını YouTube ve Google ("spotify <kalıp>") otomatik tamamlamasıyla doğrular. `--patterns` ile elle kalıplar `suggest_extra.json`'a yazılır (ana çıktı ezilmez) | suggestqueries.google.com |

**Spotify kontrolü (`spotify_search.js`):** `open.spotify.com/search/<sorgu>/playlists` adresini açar; bu, arama kutusuna yazıp `Playlists` sekmesine tıklamaya eşdeğerdir (2026-12-07 testi, `docs/DECISIONS.md`). Her sorgu yeni sayfada, en çok 3 deneme. Kartlar yalnız arama sonuç ızgarasından okunur. Çıktı sorgu başına `status`, zaman, locale, oturum, deneme sayısı ve ilk 8 kart (`owner`, `spotify_owned`; Spotify'ın kendi listesi olmayan ilk 4 kartta `saves`). `status`: `completed`, `suspect` (3 denemede de 0-1 kart; elle bak) veya `access_issue`. `suspect` ve `access_issue` "rekabet yok" demek değildir.

## İstekler bloklanırsa (429)

Bütün istekler çalıştığı makinenin IP'sinden hesapsız gider. Bulut IP'si watch sayfalarında 429'u çoğu zaman hemen alır. Limitler aşılmaya çalışılmaz; yedek yol yukarıdaki 2. adımdır (Composio YouTube, resmi Data API, kullanıcının bağlantısı). "İlgili videolar" API'de yok; yedek sorgu, tohum başlığının **2-5 kanalın paylaştığı** en uzun ifadesini (yoksa en uzun parçasını) arar, aynı ifade bir kez sorulur. TinyFish `fetch_content` yan önerileri döndürmüyor.

## Tema durumu (`theme_status`)

`watchlist.json` içindeki `theme_status`, playlisti açılmış (`opened`, `playlist` id ile) ya da rekabet yüzünden kapatılmış (`closed`) temaları tutar. Bu temalar tohum olmaz, kümeleri `clusters_done.json`'a ayrılır, suggest onlara harcanmaz; RSS ile izlenmeye devam eder (`theme_summary.json`). Açılmış listelerin haftalık save sayısı `saves` altında (`followers.js`).

## İzleme listesi bakımı

- `watchlist_candidates.json` önerilerini ve yedek yolun kanallarını haftada bir `watchlist.json`'a ekle (`"added": "<YYYY-MM-DD>", "source": "<kaynak>"`).
- 30 günde yüklemesi kalmayan kanalları çıkar.
- Tema etiketleri (`theme`) `theme_summary.json`'daki toplamları belirler.
