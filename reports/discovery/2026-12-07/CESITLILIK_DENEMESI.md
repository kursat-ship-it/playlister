# Çeşitlilik denemesi: kendini yenileyen izleme listesi + tohum döndürme (7 Aralık 2026, tur 3)

Veri: `data/discovery/2026-12-07-2/`. Kod: `discovery/weekly.py` (`probes`, `refresh`, genişletilmiş `ingest`/`chain`), `discovery/seed_decks.json`.

## Sorun

İzleme listesindeki 107 kanalın 102'si playlisti açılmış/kapatılmış temalardaydı. `outliers` yalnız kalan 5 kanalı taradı ve 7 tohum çıktı; zincir ilk iki watch sayfasında 429 aldı. Eski yol bu turda **0 yeni küme** buluyordu.

## Bu turda ne yapıldı

| Adım | Kaynak | Sonuç |
|---|---|---|
| `probes` (desteler: `activity`, `era`) | Composio `YOUTUBE_SEARCH_YOU_TUBE`, 12 sorgu, son 14 gün, uzun müzik videoları, en çok izlenen | 300 video; ilk 3'ü × 12 sorgu → 32 yeni zincir tohumu (Noel videoları elendi) |
| `chain` | watch sayfası | 2 istekte 429 → 39 tohum bekliyor; `tinyfish_jobs.json` + `fallback_queries.json` yazıldı |
| TinyFish (2 tohum denendi) | gerçek tarayıcı, "Up next" listesi | 1'i 40 sn'de 20 öneri döndürdü (3 adım, ≈0,05 $); diğeri istemci tarafında 60 sn'de zaman aşımına düştü ve 10+ dk `RUNNING` kaldı. Bugünkü ilk deneme (karanlık bilimkurgu tohumu) 30 sn'de 20 öneri döndürdü. Kaydedilen: her başarılı çalıştırmadan 12 video (`tinyfish_results.json`) |
| Composio ifade araması | 30 yedek sorgu | 298 video |
| Composio video ayrıntısı | TinyFish videolarının kanal kimliği | 24/24 bulundu |

## Sayılar (aynı gün, aynı RSS verisi)

| | Okunan video | Farklı kanal | Yeni küme (≥3 kanal) | Daha önce hiç görülmemiş kalıp | Aday kanal |
|---|---|---|---|---|---|
| Eski yol (izleme listesi tohumları) | 30 | 8 | 0 | 0 | 0 |
| Yeni yol (döndürme + TinyFish + Composio) | 563 | 350 | 25 | 25 | 75 |

"Daha önce görülmemiş" = 7 Aralık tur 1 ve tur 2'nin `clusters.json` ve `clusters_done.json` kalıplarında yok.

`refresh`: etkin kanal 107 → 45. 40 kanal eklendi (14 tema, tema başına en çok 4), 102 kanal açılmış/kapalı tema yüzünden emekliye ayrıldı (RSS ile izlenmeye devam ediyor).

## Yeni kümeler nasıl? (dürüst not)

Çeşitlilik arttı: Tayvanca/Çince sürüş ve "chill melodic rap" kümeleri, 1940'lar big band / Harlem swing, "soft oldies from inside the house", Mississippi Delta 1930'lar (TinyFish zincirinden; henüz tek kanal, küme değil). Ama bir kısmı jenerik ve Spotify'da büyük olasılıkla doygun: `ultimate mind relaxing lofi beats`, `study sleep & chill`, `relax sleep`, `100 classic love songs 70s 80s 90s`. Bunlar Spotify kontrolünde elenmeli; rutin seçim yapmaz, aday üretir.

Aktivite/dönem desteleri büyük, eski kanalları getiriyor (en çok izlenen sıralaması). Bölge ve başlık kalıbı desteleri sonraki turda sırayla gelecek; onların sonucu ayrı ölçülmeli.

## Maliyet

- Composio: bu tur ≈ 44 araç çağrısı (12 döndürme + 30 yedek + 1 ayrıntı + test). Ücretsiz plan kotası içinde.
- TinyFish: 3 çalıştırma ≈ 0,10-0,15 $ (cüzdan 11,06 $ → 11,01 $ ilk çalıştırmadan sonra). 15 tohumluk tam bir tur ≈ 0,75 $.
- YouTube Data API kotası Composio'nun uygulamasına ait; bu tur ≈ 4.300 birim.

## Sonradan karar (15:55 +03:00)

Kullanıcı önce TinyFish'i kaldırmamı istedi, sonra (16:00) yedek sırasını belirledi: ücretsiz yollar → TinyFish → Apify. Apify `sian.agency/youtube-related-videos-crawler` tek tohumla (Mississippi Delta 1930'lar) denendi: ~3 sn'de 20 öneri, kanal kimlikleriyle; içinden 6 kanallı "Mississippi Delta 1930s" kümesi çıktı. İki Apify denemesi ≈0,5 $ tuttu (biri yanlış girdi alanıyla varsayılan videoyu taradı).
