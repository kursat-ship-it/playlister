# Haftalık keşif rutini (tür sorgusu olmadan)

2026-12-07 denemesinde ([rapor](../reports/discovery/2026-12-07/TAKTIK_DENEMESI.md)) en iyi çalışan taktikler bu klasörde rutine çevrildi.

## Kurulum (bir kez)

```bash
pip install yt-dlp                     # gerekirse --break-system-packages
npm i -g playwright && npx playwright install chromium   # Spotify ve takipçi betikleri için (bulut ortamında hazır gelir)
cd discovery && python3 -m unittest discover -s tests   # çevrimdışı testler
```

## Tur akışı (haftada 1-2 kez; daha sık çalıştırmak yeni sinyal getirmez)

1. `python3 discovery/weekly.py` → `rss outliers probes chain clusters refresh suggest`. Çıktı `data/discovery/<tarih>/`. O gün klasörü doluysa yeni tur otomatik `<tarih>-2`, `-3`... klasörüne yazılır (aynı klasöre devam: `--resume`); tek adım çalıştırmak (`weekly.py clusters`) o günün son klasörünü kullanır.
2. **Tohum döndürme (`probes`):** `probe_queries.json`'daki her satır Composio `YOUTUBE_SEARCH_YOU_TUBE` argümanıdır. En kolayı Composio `COMPOSIO_REMOTE_WORKBENCH` içinde `run_composio_tool` ile hepsini paralel çalıştırıp `{key: yanıt}` JSON'unu `upload_local_file` ile yüklemek ve `curl -L` ile indirmek (çıktı sohbete dökülmez). Sonra `weekly.py ingest --ingest probes.json` → her sorgunun ilk 3 videosu `chain_seeds.json`'a eklenir → `weekly.py chain`.
3. **Zincir 429 alırsa** (`chain_pending.json` dolu) yedekler **bu sırayla** denenir (kullanıcı kararı, 7 Aralık 16:00 +03:00: önce ücretsiz, takılırsa TinyFish, o da olmazsa Apify). Hepsinin argümanlarını `chain` adımı hazır yazar:
   1. `fallback_queries.json` → Composio `YOUTUBE_SEARCH_YOU_TUBE` (ücretsiz; tohum başlığının ortak ifadesiyle arama, kopya kanalları bulur ama "önerilen" değildir). Bu yolla yeni küme çıkmazsa ya da önerilen sinyali gerekiyorsa 2'ye geç.
   2. `tinyfish_jobs.json` → TinyFish `run_web_automation` (gerçek tarayıcı, "Up next" listesi; ≈0,05 $/tohum, ~35 sn; 2'şer paralel gönder). Sonucu `{tohum_id: sonuç}` olarak kaydet. Kanal kimliği gelmez: ingest `details_needed.json` yazar → Composio `YOUTUBE_GET_VIDEO_DETAILS_BATCH`, yanıtı ek dosya olarak ingest'e ver. Çalıştırma zaman aşımına düşer/takılırsa ya da cüzdan biterse 3'e geç.
   3. `apify_job.json` → Composio `APIFY_RUN_ACTOR_SYNC_GET_DATASET_ITEMS` (kullanıcının Apify hesabı, `sian.agency/youtube-related-videos-crawler`): gerçek önerilenler, kanal kimliğiyle. İlk 8 bekleyen tohum × 10 öneri (`--apify-seeds`), `maxTotalChargeUsd` ile tavanlı (≈1,2 $; Apify ücretsiz planı aylık 5 $ kredi). Yanıtı olduğu gibi kaydet.
   `weekly.py ingest --ingest a.json b.json ...` → `weekly.py clusters refresh suggest`.
4. `clusters.json`'dan aday kümeleri seç (açılmış/kapalı temalar `clusters_done.json`'da, bakma). `risk` bayrağını ve `suggest.json`'ı oku.
5. Aday başına sorgu paketi (1 geniş, 2 medium-tail, 1 kimlik; `AGENTS.md` 2. madde) → `queries.json` = sorgu metinlerinin dizisi, ör. `["offline for a while", "dark ambient drive"]` →
   `NODE_PATH=$(npm root -g) node discovery/spotify_search.js queries.json data/discovery/<tarih>/spotify_search.json`.
6. `NODE_PATH=$(npm root -g) node discovery/followers.js` → açılmış listelerin save sayısı `data/discovery/playlist_saves.csv`'ye ve `theme_status[tema].saves`'e yazılır.
7. Rapor `reports/discovery/<tarih>/`; yeni açılan/kapanan temaları `watchlist.json` → `theme_status`'a yaz (bir sonraki `refresh` o temaların kanallarını emekliye ayırır).
8. **Commit:** `data/discovery/` (özellikle `video_snapshots.csv`, `playlist_saves.csv`, `state.json`) ve `watchlist.json`. Bulut oturumu geçicidir; snapshot ve döndürme imleçleri commit'lenmezse bir sonraki tur hız ölçemez ve aynı desteleri tekrar kullanır.

### Maliyet (2026-12-07 ölçümü)

| Yol | Ne verir | Maliyet |
|---|---|---|
| RSS, yt-dlp, otomatik tamamlama | izleme listesi, outlier | ücretsiz, hesapsız |
| TinyFish `run_web_automation` (2. yedek) | gerçek önerilenler, kanal kimliği yok | ≈ 3 adım × 0,016 $ ≈ 0,05 $/tohum, ~35-40 sn; 3 denemeden 1'i 60 sn'de zaman aşımına düşüp uzun süre `RUNNING` kaldı |
| Apify önerilen video tarayıcısı (3. yedek, Composio üzerinden) | gerçek önerilenler + kanal kimliği, ~3 sn/tohum | 0,02 $/çalıştırma + 0,015 $/öneri (ücretsiz plan) ≈ 0,17 $/tohum; aylık 5 $ ücretsiz kredi, bitince ödeme yapmaz durur |
| Composio YouTube (kullanıcının bağlantısı, resmi Data API) | arama (100 kota birimi), video ayrıntısı (1 birim/50 video) | Composio ücretsiz planı aylık en az 10 bin araç çağrısı ([fiyatlar](https://composio.dev/pricing)); bir tur ≈ 12 döndürme + ≤40 yedek arama + birkaç ayrıntı çağrısı. YouTube kotası Composio'nun uygulamasına aittir; 429/403 görülürse tur ertesi güne kalır |

"İlgili videolar" (`relatedToVideoId`) YouTube Data API'den Ağustos 2023'te kaldırıldı ([revizyon geçmişi](https://developers.google.com/youtube/v3/revision_history)); Composio bu yüzden zinciri doğrudan veremez. Proxy/kimlik gizleme kullanılmaz. Ücretli yedekler yalnız ücretsiz yol takıldığında kullanılır. Apify'da tek tohum denemesi (Mississippi Delta 1930'lar) 20 öneri ve 6 kanallı yeni bir küme verdi.

## Adımlar

| Adım | Ne yapar | Kaynak |
|---|---|---|
| `rss` | `watchlist.json` kanallarının son yüklemeleri, izlenme/gün, beğeni/1000 izlenme, tema özeti (`theme_summary.json`). İzlenmeler `data/discovery/video_snapshots.csv`'ye eklenir; sonraki turda hız ölçülür (`vpd_basis`: `measured` = iki gözlem farkı, `estimate` = izlenme/yaş) | YouTube kanal RSS (hesapsız, limit sorunu yok; beğeni `media:starRating`) |
| `probes` | **Tohum döndürme.** `seed_decks.json`'daki 4 desteden (bölge/dil, başlık kalıbı, dönem, aktivite; tür kelimesi yok) her tur sıradaki 2'si, her desteden sıradaki 6 öğe → son 14 günün en çok izlenen uzun müzik videoları için Composio argümanları (`probe_queries.json`). İmleçler `state.json` → `rotation`'da; deste bitince başa döner. `--deck region` ile sırayı atla, `--decks-per-run 3` ile genişlet | Composio YouTube araması |
| `outliers` | Kanal medyanının çok üstünde izlenen son 21 günlük videolar → `chain_seeds.json`. Açılmış/kapalı temaların kanalları hiç çekilmez. 5000+ izlenmede 1000 izlenmeye 1 beğeniden azı `low_engagement` (şişirilmiş/reklamlı izlenme): sona iner, tohum olmaz | yt-dlp flat + RSS |
| `chain` | Tohum videoların yanındaki önerilen videolar. 429 ilk istekte de gelebilir; art arda 2 hatada durur, kalanları `chain_pending.json`'a, yedekleri sırasıyla `fallback_queries.json` (Composio arama, ücretsiz), `tinyfish_jobs.json` ve `apify_job.json` olarak yazar. Son 24 saatte 429 alındıysa (`state.json`) watch sayfalarını hiç denemez, doğrudan yedek sorguları yazar (`--force-chain` ile dene) | watch sayfası (hesapsız) |
| `ingest` | Composio (arama/ayrıntı), TinyFish ve Apify (önerilen, `discoveredVia` = tohum) yanıtlarını `chain.json`'a ekler (`--ingest dosya...`). Anahtar: tohum id'si ya da `probe:<deste>:<etiket>`. Döndürme sonuçlarının ilk 3 videosu yeni zincir tohumu olur | kaydedilen JSON |
| `clusters` | Aynı başlık kalıbını kullanan ≥3 farklı kanal = kopya kümesi. Başlıklar NFKC ile normalleştirilir (𝐆𝐀𝐍𝐆𝐒𝐓𝐄𝐑 → gangster). Kanallarının yarısı açılmış/kapalı temada olan ya da tema adını taşıyan kümeler `clusters_done.json`'a ayrılır (`--include-done` ile hepsi). Risk bayrağı: `independent_channels` (benzer adlı kanallar tek sayılır), `ai_hint_channels` (AI ibaresi; zayıf sinyal). Yeni kümelerden yeni kanallar `watchlist_candidates.json` | zincir + RSS başlıkları |
| `refresh` | **İzleme listesi kendini yeniler.** Yeni kümelerin (≥3 bağımsız kanal) kanallarını `watchlist.json`'a ekler (en çok 40/tur, tema başına en çok 4, temalar sırayla: tek büyük küme listeyi doldurmaz). Açılmış/kapalı temaların kanallarını ve 30 gündür yükleme yapmayanları `active: false` yapar (tohum olmaz, RSS izlemesi sürer; yükleme gelince geri döner). Özet `refresh.json`; `--dry-run` yazmaz | küme çıktısı + RSS |
| `suggest` | Yeni kümelerin ilk 30 kalıbını YouTube ve Google ("spotify <kalıp>") otomatik tamamlamasıyla doğrular. `--patterns` ile elle kalıplar `suggest_extra.json`'a yazılır (ana çıktı ezilmez) | suggestqueries.google.com |

**Spotify kontrolü (`spotify_search.js`):** `open.spotify.com/search/<sorgu>/playlists` adresini açar; bu, arama kutusuna yazıp `Playlists` sekmesine tıklamaya eşdeğerdir (2026-12-07 testi, `docs/DECISIONS.md`). Her sorgu yeni sayfada, en çok 3 deneme. Kartlar yalnız arama sonuç ızgarasından okunur. Çıktı sorgu başına `status`, zaman, locale, oturum, deneme sayısı ve ilk 8 kart (`owner`, `spotify_owned`; Spotify'ın kendi listesi olmayan ilk 4 kartta `saves`). `status`: `completed`, `suspect` (3 denemede de 0-1 kart; elle bak) veya `access_issue`. `suspect` ve `access_issue` "rekabet yok" demek değildir.

## İstekler bloklanırsa (429)

Bütün istekler çalıştığı makinenin IP'sinden hesapsız gider. Bulut IP'si watch sayfalarında 429'u çoğu zaman hemen alır. Limitler aşılmaya çalışılmaz; yedek yol yukarıdaki 3. adımdır (Composio YouTube, resmi Data API, kullanıcının bağlantısı). "İlgili videolar" API'de yok; yedek sorgu, tohum başlığının **2-5 kanalın paylaştığı** en uzun ifadesini (yoksa en uzun parçasını) arar, aynı ifade bir kez sorulur. TinyFish `fetch_content` yan önerileri döndürmüyor.

## Tema durumu (`theme_status`)

`watchlist.json` içindeki `theme_status`, playlisti açılmış (`opened`, `playlist` id ile) ya da rekabet yüzünden kapatılmış (`closed`) temaları tutar. Bu temalar tohum olmaz, kümeleri `clusters_done.json`'a ayrılır, suggest onlara harcanmaz; RSS ile izlenmeye devam eder (`theme_summary.json`). Açılmış listelerin haftalık save sayısı `saves` altında (`followers.js`).

## İzleme listesi bakımı

- Ekleme ve emekliye ayırma `refresh` adımında otomatiktir (`source: auto:refresh (...)`, `active`, `retired`, `reason`). Elle bakım: yanlış eklenen kanalı silmek ya da otomatik tema adını (`theme`, küme kalıbının slug'ı) birleştirmek.
- Tema etiketleri (`theme`) `theme_summary.json`'daki toplamları belirler.
- Desteleri genişletmek için `seed_decks.json`'a öğe ekle (sona eklemek imleçleri bozmaz).
