# README durum notları — Kasım 2026 (arşiv)

> **Arşiv (2026-12-07):** README'den taşındı; tarihsel kayıt.

## Proje durumu — 10 Kasım 2026

`pilot/` hattına video düzeyinde yükseliş tespiti, başlık ifadesi çıkarımı, Spotify kontrol listesi üretimi ve beş tür profili eklendi. 4 Kasım snapshot’ına uygulanmış sonuç: [`reports/2026-11-10/YUKSELEN_BASLIKLAR.md`](../../reports/2026-11-10/YUKSELEN_BASLIKLAR.md). 10 Kasım’da yeni YouTube gözlemi yapılmadı (çalışma ortamının ağ erişimi kapalıydı); bütün hızlar tek snapshot tahminidir ve hiçbir aday için Spotify kontrolü tamamlanmadı. Doğrulanmış fırsat hâlâ yok. Yeni tür profilleri (house, techno, R&B, trap) henüz hiç çalıştırılmadı. Periyodik çalıştırma (scheduler) yoktur; hat elle çalıştırılır.

**10 Kasım canlı test eki:** ağ erişimi açıldıktan sonra akış bulut oturumundan çalıştırıldı: [`reports/2026-11-10/CANLI_TEST.md`](../../reports/2026-11-10/CANLI_TEST.md). Autocomplete ve YouTube araması çalıştı; video sayfaları YouTube’un bot kontrolüne takıldı (76 sorgunun 3’ü, 37 videoda ilk ölçülmüş hız). Spotify arayüz kontrolü ilk kez üç paket için tamamlandı (oturumsuz, bölge bilinmiyor): [`data/2026-11-10/spotify_ui_checks.json`](../../data/2026-11-10/spotify_ui_checks.json). Tam YouTube snapshot’ı için hat yerel makinede çalıştırılmalı.

## Proje durumu — 4 Kasım 2026

Dokuz videoluk ilk pilot **set/DJ kimliklerine fazla yaslandı**; geniş, insanın arayabileceği tema sorgularında düşük rekabetli bir fırsat doğrulamadı. TONI BA ve DJ Luane, eski pilotun set-odaklı inceleme örnekleridir; yeni hedef için onaylanmış playlist adı değildir. Brandan Duke seti için aynı sete bağlı Spotify playlisti görülmüştür; düşük rekabetli aday değildir. O dönemki görev tanımı: [`docs/archive/NEXT_RESEARCH_TASK.md`](NEXT_RESEARCH_TASK.md).


## En son araştırma — 4 Kasım 2026

Downtempo/benzer türler pilotinin kısmi Spotify UI sonuçları [`SPOTIFY_SCREENING.md`](../../reports/downtempo-2026-11-04/SPOTIFY_SCREENING.md), yapılandırılmış arama kayıtları ise [`spotify_ui_checks.json`](../../data/downtempo-2026-11-04/spotify_ui_checks.json) içindedir. Şu ana kadar doğrulanmış düşük-rekabetli bir “gold mine” yok; sonuçlar giriş yapılmamış İngilizce-Hindistan locale’li arayüzle sınırlıdır ve aday query coverage’ı tamamlanmamıştır.
