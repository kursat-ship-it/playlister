# Playlister

Playlister, YouTube’da **yükselmeye başlamış veya yükselme ihtimali olan** set/mix/playlist videolarını bulup, başlıklarındaki aranabilir ifadeyi çıkaran ve o ifade için Spotify’daki görünür rekabetin elle kontrolünü hazırlayan bir **küratör araştırma radarıdır**. Amaç, arama ile bulunup organik takipçi kazanabilecek playlist fikirleri üretmektir.

## Güncel hedef

**10 Kasım 2026 kullanıcı tanımı:** yükselen YouTube set/playlist videolarını bul, aynı talebi karşılayan başlıkla Spotify playlisti aç, aramadan organik takipçi kazan, yeterli takipçide submission ile gelir elde et. Yöntem: [`docs/ORGANIK_BUYUME.md`](docs/ORGANIK_BUYUME.md). Ad kuralı: tema videosunda ortak ifade, tanınmış DJ setinde birebir başlık ([`docs/DECISIONS.md`](docs/DECISIONS.md)).

Sadece bir DJ’i tanıyanların arayacağı video başlıklarını playlist adı yapmak yeterli değil. Varsayılan öncelik; geniş talep ihtimali olan ama aşırı genel olmayan **anlaşılır tema + tür / kullanım bağlamı** arama niyetidir. DJ, seri, set veya tarih bilgisi yardımcı/ikincil olabilir. “House music” kadar geniş ve rekabetli ya da “yalnızca DJ X hayranı” kadar dar olmak tek başına iyi hedef değildir. Spotify arama hacmi mevcutmuş gibi davranmayız; arama potansiyelini gerekçeli sinyaller, rekabeti ise sınırlı ve doğru UI yöntemiyle gözlenen sonuçlar üzerinden ayrı anlatırız.

## Yeni ajan için başlangıç sırası

1. Bu `README.md` — güncel amaç, proje durumu ve repo haritası.
2. [`AGENTS.md`](AGENTS.md) — çalışma kuralları ve değiştirilemez sınırlar.
3. [`docs/DECISIONS.md`](docs/DECISIONS.md) — kullanıcının kesin tercihleri ve güncel ürün kararı.
4. [`docs/MVP_KAPSAMI.md`](docs/MVP_KAPSAMI.md) — ilk sürümün gereksinimleri ve kabul testleri.
5. [`docs/RESEARCH_PLAYBOOK.md`](docs/RESEARCH_PLAYBOOK.md) — aday arama, query niyeti ve Spotify kontrol adımları.
6. [`docs/RETROSPEKTIF_2026-11-04.md`](docs/RETROSPEKTIF_2026-11-04.md) — pilot hataları, erişim sorunları ve bunların düzeltmeleri.
7. [`docs/ORGANIK_BUYUME.md`](docs/ORGANIK_BUYUME.md) — organik büyüyebilecek playlist bulma yöntemi (beş soru, başlık kuralı).
8. [`docs/NEXT_RESEARCH_TASK.md`](docs/NEXT_RESEARCH_TASK.md) — elle yapılan theme-led Spotify kontrolünün görev ve teslim koşulları.
9. [`docs/PROJE_PLANI.md`](docs/PROJE_PLANI.md) — ürün planı ve teknik varsayımlar.
10. [`pilot/README.md`](pilot/README.md) — çalışan hattın adımları, tür profilleri ve testler.
11. [`reports/pilot-2026-11-04/PILOT_ONERILERI.md`](reports/pilot-2026-11-04/PILOT_ONERILERI.md) — tarihsel pilot; güncel geniş-arama hedefini kanıtlamaz.

## Kullanıcıdan gelen kapsam

- Hedef kitle: İngilizce arama yapan, mümkün olduğunca geniş dinleyici kitlesi.
- Başlangıç türleri: trip-hop, downtempo, techno, house, R&B, trap ve yakınları.
- Haftada yaklaşık beş **iyi** playlist operasyonel hedeftir; sistem kotayı doldurmak için zayıf fikir üretmez.
- MVP yalnızca öneri verir. Playlisti kullanıcı dinleyip kendi hesabında oluşturur; Spotify’da otomatik yazma, submission veya ödeme akışı yoktur.
- Kullanıcının başarılı `ROOFTOP LOUNGE - Cool Music` listesi bağlam örneğidir; geçmişteki başarının belirli anahtar kelime, sıra veya YouTube kaynağından geldiği kanıtlanmış değildir.

## Repo düzeni

- `discovery/`: haftalık keşif rutini (`weekly.py`, `watchlist.json`, Spotify arama betiği); bkz. [`discovery/README.md`](discovery/README.md).
- `docs/`: güncel kararlar, gereksinimler, araştırma playbook’u, retrospektif ve proje planı.
- `reports/<tarih>/`: kullanıcıya sunulan tarihli araştırma sonuçları.
- `data/<tarih>/`: aynı araştırmanın ham/yapılandırılmış kayıtları; ilgili `README.md` veri dosyalarının statüsünü açıklar.
- `pilot/`: Python hattı (API anahtarı yok; `yt-dlp` + herkese açık autocomplete). `suggest → yt_scan → score → comments → rising → opportunities`. Kendi verisini `pilot/data/` altında tutar; bu, elle yapılan araştırmaların `data/` klasöründen ayrıdır.

## Hızlı başlangıç

```bash
cd pilot
./run_daily.sh                 # downtempo / trip hop
PROFILE=house ./run_daily.sh   # ayrıca: techno, rnb, trap
python3 -m unittest discover -s tests
```

Çıktı: `pilot/data/<tarih>/rising.csv` (yükselen videolar), `opportunities.json` (ortak başlık ifadeleri) ve elle doldurulacak `spotify_checklist.md`. İkinci çalıştırmadan itibaren hızlar tahmin değil ölçümdür.

## Proje durumu — 10 Kasım 2026

`pilot/` hattına video düzeyinde yükseliş tespiti, başlık ifadesi çıkarımı, Spotify kontrol listesi üretimi ve beş tür profili eklendi. 4 Kasım snapshot’ına uygulanmış sonuç: [`reports/2026-11-10/YUKSELEN_BASLIKLAR.md`](reports/2026-11-10/YUKSELEN_BASLIKLAR.md). 10 Kasım’da yeni YouTube gözlemi yapılmadı (çalışma ortamının ağ erişimi kapalıydı); bütün hızlar tek snapshot tahminidir ve hiçbir aday için Spotify kontrolü tamamlanmadı. Doğrulanmış fırsat hâlâ yok. Yeni tür profilleri (house, techno, R&B, trap) henüz hiç çalıştırılmadı. Periyodik çalıştırma (scheduler) yoktur; hat elle çalıştırılır.

**10 Kasım canlı test eki:** ağ erişimi açıldıktan sonra akış bulut oturumundan çalıştırıldı: [`reports/2026-11-10/CANLI_TEST.md`](reports/2026-11-10/CANLI_TEST.md). Autocomplete ve YouTube araması çalıştı; video sayfaları YouTube’un bot kontrolüne takıldı (76 sorgunun 3’ü, 37 videoda ilk ölçülmüş hız). Spotify arayüz kontrolü ilk kez üç paket için tamamlandı (oturumsuz, bölge bilinmiyor): [`data/2026-11-10/spotify_ui_checks.json`](data/2026-11-10/spotify_ui_checks.json). Tam YouTube snapshot’ı için hat yerel makinede çalıştırılmalı.

## Proje durumu — 4 Kasım 2026

Dokuz videoluk ilk pilot **set/DJ kimliklerine fazla yaslandı**; geniş, insanın arayabileceği tema sorgularında düşük rekabetli bir fırsat doğrulamadı. TONI BA ve DJ Luane, eski pilotun set-odaklı inceleme örnekleridir; yeni hedef için onaylanmış playlist adı değildir. Brandan Duke seti için aynı sete bağlı Spotify playlisti görülmüştür; düşük rekabetli aday değildir. Sonraki ajanın başlayacağı somut görev [`theme-led araştırma pilotu`](docs/NEXT_RESEARCH_TASK.md) dosyasında.


## En son araştırma — 4 Kasım 2026

Downtempo/benzer türler pilotinin kısmi Spotify UI sonuçları [`SPOTIFY_SCREENING.md`](reports/downtempo-2026-11-04/SPOTIFY_SCREENING.md), yapılandırılmış arama kayıtları ise [`spotify_ui_checks.json`](data/downtempo-2026-11-04/spotify_ui_checks.json) içindedir. Şu ana kadar doğrulanmış düşük-rekabetli bir “gold mine” yok; sonuçlar giriş yapılmamış İngilizce-Hindistan locale’li arayüzle sınırlıdır ve aday query coverage’ı tamamlanmamıştır.
