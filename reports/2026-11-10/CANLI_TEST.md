# Canlı test — 10 Kasım 2026

Ağ erişimi açıldıktan sonra PR #2’deki akış bulut oturumundan gerçek ağa karşı çalıştırıldı. Ham Spotify gözlemleri: [`data/2026-11-10/spotify_ui_checks.json`](../../data/2026-11-10/spotify_ui_checks.json). Kontrol sırası kaynağı: [`pilot/data/2026-11-04/spotify_checklist.md`](../../pilot/data/2026-11-04/spotify_checklist.md).

## 1. Hangi adım çalıştı

| Adım | Sonuç |
|---|---|
| `suggest.py` (Google + YouTube autocomplete) | Çalıştı: 388 önek, 4.268 tekil öneri, 0 hata → `pilot/data/suggest_2026-11-10.json` |
| `yt_scan.py` arama listeleri | Çalıştı (sorgu başına 30 + 40 + 40 sonuç) |
| `yt_scan.py` video sayfaları | **Engellendi.** İlk ~35 videodan sonra YouTube “Sign in to confirm you’re not a bot” yanıtı verdi. 76 sorgunun 3’ü tamamlandı, 44 videonun ayrıntısı alındı |
| `score.py`, `comments.py`, `rising.py`, `opportunities.py` | 10 Kasım için **çalıştırılmadı**: eksik snapshot üzerinde sonuç üretmek yanıltıcı olurdu. Çevrimdışı testler geçiyor |
| Spotify web arayüzü (oturumsuz) | Çalıştı: 11 sorgunun 11’i tamamlandı |

YouTube engeli bulut sunucusunun IP adresine yönelik bir bot kontrolüdür ve aşılmaya çalışılmadı. 4 Kasım taraması ev bağlantısından sorunsuz geçmişti; tam snapshot için `./run_daily.sh` yerel makinede çalıştırılmalı.

Bu çalıştırmanın ortaya çıkardığı hata düzeltildi (`pilot/yt_scan.py`): eski kod engellenen her videoda 30 saniye bekleyip üç kez deniyor (20 dakikada 2 sorgu), sonra videoyu “yok” diye önbelleğe yazıyordu; aynı gün yeniden çalıştırıldığında o videolar bir daha denenmiyordu. Yeni davranış: 8 engelden sonra tarama durur, alınanları kaydeder, engellenen videoları önbelleğe yazmaz, açık bir mesajla sıfırdan farklı kodla çıkar ve `run_daily.sh` sonraki adımlara geçmez. Yeniden çalıştırma kaldığı yerden devam eder.

## 2. İlk ölçülmüş hızlar (37 video)

Engelden önce alınan 44 videonun 37’si 4 Kasım snapshot’ında da vardı; bu videolar için 6 günlük gerçek izlenme artışı var (`pilot/data/video_snapshots.csv`). “Önce” sütunu 4 Kasım’daki izlenme/yaş tahminidir. Örneklem yalnız `trip hop mix`, `downtempo mix` ve kısmen üçüncü sorgudan geldiği için tür geneli hakkında sonuç değildir.

| Video | Kanal | Yaş | Son 6 gün (ölçüm) | Önce (tahmin) |
|---|---|---|---|---|
| Dark Jazz & Late Night Trip-Hop // Atmospheric Music for Late Drives | Jazz Haze | 181 gün | 16.408/gün | 12.995/gün |
| 420 Chill Music \| Deep Dub • Psychedelic Trip-Hop Reggae • After Hour… | Infinite Bars | 24 gün | 16.282/gün | 15.995/gün |
| Dark Jazz, Noir Jazz & Downtempo Trip-Hop // Music for Winding Roads… | gguan musci | 116 gün | 10.161/gün | 12.127/gün |
| Gorillaz Demon Days Era Vibe – Dark Trip-Hop AI \| Psycho Mix | Damon's Echo | 103 gün | 4.406/gün | 16.712/gün |
| 420 Chill Music \| Deep Underground Dub • Psychedelic Trip-Hop Reggae… | Infinite Bars | 22 gün | 3.338/gün | 2.459/gün |
| Dark Jazz, Noir Jazz & Downtempo Trip-Hop // Drifting Alone Through Rain… | gguan musci | 19 gün | 3.224/gün | 3.916/gün |

Okuma: “dark jazz + late night trip-hop” ve “420 chill / dub trip-hop reggae” başlıkları hızını koruyor veya artırıyor. Gorillaz temalı videonun güncel hızı ömür ortalamasının yaklaşık dörtte biri; zirvesini geçmiş görünüyor. Bunlar YouTube ilgisidir, Spotify talebi değildir.

## 3. Spotify arayüz kontrolü

Yöntem (AGENTS.md madde 4): `open.spotify.com/search` açıldı → sorgu arama kutusuna yazıldı → sonuçlar beklendi → **Playlists** sekmesine tıklandı → yalnız bu sekmedeki kartlar kaydedildi. Her sorguda ilk 5 kartın sayfası açılıp sahip, save sayısı ve ilk parçalar okundu.

Bağlam: 10 Kasım 2026, 09:27–09:39 UTC; **oturumsuz**; arayüz dili İngilizce; **pazar/bölge bilinmiyor** (bulut sunucusunun IP bölgesi, kullanıcının hesabı değil). İlk denemede `dark trip hop` ve `chill trip hop reggae` sorgularının metni yazılırken kesildi (`access_issue`); ikinci denemede ikisi de tamamlandı. Üç paketin `query_coverage` değeri `complete`.

### `dub trip hop` (tek kanallı aday)

| Sorgu | Niyet | Durum | Görünür kartlar (ad, sahip, save) | Sınıf |
|---|---|---|---|---|
| `trip hop mix` | broad baseline | completed | The Best of Trip Hop (kymberleykennedy, 59.085); Trip Hop (Spotify, 653.893); 90s / Dark / Chill Trip Hop Mix (Spotify) | genre_adjacent + spotify_created |
| `dub trip hop` | medium-tail | completed | Trip Hop Dub Lounge (antediluvian, 3.216); Dub and trip hop (Remster pellerin, 4); Best of Trip Hop (H1 Massive, 7.761) | 1 güçlü theme_competitor, gerisi genre_adjacent |
| `dub trip hop mix` | medium-tail | completed | Üç Spotify Mix kartı; later night dub [trip-hop mix] (starling, 1); Mo'Wax trip hop mixtape (Arthurion, 48) | spotify_created + zayıf theme_competitor |
| `Night Ride Heavy Bass Dub Trip Hop Regga` | birebir başlık | completed | Yalnız dubstep/riddim/EDM listeleri | word_match_only |

Karar: **beklet**. Kontrol edilen sorgularda temaya tam oturan tek güçlü liste Trip Hop Dub Lounge (3.216 save); birebir başlıkta aynı videoyu izleyen kart görülmedi. Kanıt tek kanaldan geliyor ve YouTube tarafında ölçülmüş hız yok. Olası ad: `Dub Trip Hop` ile başlayan bir tema adı.

### `dark trip hop` (#2)

| Sorgu | Niyet | Durum | Görünür kartlar (ad, sahip, save) | Sınıf |
|---|---|---|---|---|
| `dark trip hop` | medium-tail | completed (2. deneme) | Dark Trip Hop (Bohdanchique, 5.099); dark trip hop orgasm (Sofie A., 1.246); Dark Trip Hop Mix (Spotify); Dark / Moody Trip Hop (arcticdrones, 1.117) | theme_competitor ×3 + spotify_created |
| `late night trip hop dark jazz` | medium-tail | completed | İlk 12 kartın tamamı “Dark Jazz & Late Night Trip-Hop …” kalıbında: Nightest (250), Haksler (196), skyymom (310), Jan Ac. (327) | theme_competitor (çok sayıda, hepsi küçük) |
| `Byose Trip gorillaz demon days era vibe` | kanal kimliği | completed | Gorillaz Demon Days Era Vibe – Dark Trip-Hop AI \| Psycho Mix (Viral Vibes Music, 105); Gorillaz Demon Days Type Vibes (Silvy, 33); Best of Gorillaz (113.280) | unknown + theme_competitor + genre_adjacent |
| `Gorillaz Demon Days Era Vibe – Dark Trip-Hop AI \| Psycho Mix - Gorillaz Inspired` | birebir başlık | completed | Aynı iki kart en üstte | aynı |

Karar: **beklet** (tema için görünür alternatifler var). `dark trip hop` adında birebir ve bakımlı listeler mevcut. `Dark Jazz & Late Night Trip-Hop` kalıbını en az on küçük liste zaten kullanıyor; en büyüğü 327 save. Video başlığını birebir taşıyan bir liste (105 save) var, ama ilk parçaları afro house/latin; aynı set olduğu teyit edilemedi, bu yüzden `exact_same_set` değil `unknown`.

### `trip hop reggae` (tek kanallı aday)

| Sorgu | Niyet | Durum | Görünür kartlar (ad, sahip, save) | Sınıf |
|---|---|---|---|---|
| `trip hop reggae` | medium-tail | completed | Reggae Trip Hop Mix (rjtkelly36, 22); 420 Chill Music \| Deep Dub • Trip-Hop Reggae • Smoke Session (Silvy, 20); Trip hop-Reggae-Hip Hop (Vladimir, 28); Night Drive Reggae (Midnight Selections, 8.484) | zayıf theme_competitor ×4, 1 güçlü |
| `chill trip hop reggae` | medium-tail | completed (2. deneme) | 420 Chill Music… (Silvy, 20); Night Drive Reggae (8.484); Good Vibes 🌴 Reggae & Chill (Mike Pm, 13.459) | theme_competitor + genre_adjacent |
| `420 Chill Music \| Deep Underground Dub • Trip-Hop Reggae • Psychedelic Gaming Sessions` | birebir başlık | completed | 420 Chill Music… (Silvy, 20); PSYCHEDELIC REGGAE & DUB (Silky Tunes, 11.043); 42 Cosmic Drift… (Rita M, 5) | theme_competitor + genre_adjacent |

Karar: **üç paket içinde en açık olanı; dinleyerek değerlendirmeye değer.** Kontrol edilen sorgularda başlığında hem trip hop hem reggae/dub geçen listelerin hepsi 30 save’in altında; güçlü görünen tek alternatif Night Drive Reggae (8.484), o da reggae öncelikli. YouTube tarafında aynı seri 24 günde 385 bin izlenmeye ulaşmış ve hızı düşmemiş (ölçüm). Sınırlar: YouTube kanıtı tek kanal (Infinite Bars); video serisinin adını kopyalayan bir liste zaten açılmış (Silvy, tek sanatçılı içerik); Spotify’da bu sorgunun aranıp aranmadığı bilinmiyor.

## 4. Sınırlar

- Görünür kartlar yalnız bu sorgular, bu oturumsuz görünüm ve bu saat için geçerlidir. Katalogda başka liste olmadığını veya rekabetin düşük kalacağını göstermez.
- Save sayısı listenin takipçisidir, sorgunun arama hacmi değildir. Spotify arama hacmi ölçülemedi.
- İlk 5 dışındaki kartların sayfası açılmadı (JSON’da `unknown`).
- Kullanıcının 97 public playlistiyle örtüşme hâlâ kontrol edilmedi.
- Kontrol listesinin geri kalan 20’den fazla paketi kontrol edilmedi.
