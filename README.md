# Playlister

Playlister, YouTube’daki yeni DJ/set/mix videolarını keşif kaynağı olarak kullanıp, İngilizce dinleyicilerin gerçekten yazabileceği playlist arama niyetlerini ve Spotify’daki görünür rekabeti birlikte değerlendiren bir **küratör araştırma radarıdır**.

## Güncel hedef

Sadece bir DJ’i tanıyanların arayacağı video başlıklarını playlist adı yapmak yeterli değil. Varsayılan öncelik; geniş talep ihtimali olan ama aşırı genel olmayan **anlaşılır tema + tür / kullanım bağlamı** arama niyetidir. DJ, seri, set veya tarih bilgisi yardımcı/ikincil olabilir. “House music” kadar geniş ve rekabetli ya da “yalnızca DJ X hayranı” kadar dar olmak tek başına iyi hedef değildir. Spotify arama hacmi mevcutmuş gibi davranmayız; arama potansiyelini gerekçeli sinyaller, rekabeti ise sınırlı ve doğru UI yöntemiyle gözlenen sonuçlar üzerinden ayrı anlatırız.

## Yeni ajan için başlangıç sırası

1. Bu `README.md` — güncel amaç, proje durumu ve repo haritası.
2. [`AGENTS.md`](AGENTS.md) — çalışma kuralları ve değiştirilemez sınırlar.
3. [`docs/DECISIONS.md`](docs/DECISIONS.md) — kullanıcının kesin tercihleri ve güncel ürün kararı.
4. [`docs/MVP_KAPSAMI.md`](docs/MVP_KAPSAMI.md) — ilk sürümün gereksinimleri ve kabul testleri.
5. [`docs/RESEARCH_PLAYBOOK.md`](docs/RESEARCH_PLAYBOOK.md) — aday arama, query niyeti ve Spotify kontrol adımları.
6. [`docs/RETROSPEKTIF_2026-11-04.md`](docs/RETROSPEKTIF_2026-11-04.md) — pilot hataları, erişim sorunları ve bunların düzeltmeleri.
7. [`docs/NEXT_RESEARCH_TASK.md`](docs/NEXT_RESEARCH_TASK.md) — yeni theme-led pilot için somut görev ve teslim koşulları.
8. [`docs/PROJE_PLANI.md`](docs/PROJE_PLANI.md) — ürün planı ve teknik varsayımlar.
9. [`reports/pilot-2026-11-04/PILOT_ONERILERI.md`](reports/pilot-2026-11-04/PILOT_ONERILERI.md) — tarihsel pilot; güncel geniş-arama hedefini kanıtlamaz.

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

## Proje durumu — 4 Kasım 2026

Repo şu an planlama ve araştırma belgeleri içerir; çalışan uygulama veya periyodik radar yoktur. Dokuz videoluk ilk pilot **set/DJ kimliklerine fazla yaslandı**; geniş, insanın arayabileceği tema sorgularında düşük rekabetli bir fırsat doğrulamadı. TONI BA ve DJ Luane, eski pilotun set-odaklı inceleme örnekleridir; yeni hedef için onaylanmış playlist adı değildir. Brandan Duke seti için aynı sete bağlı Spotify playlisti görülmüştür; düşük rekabetli aday değildir. Sonraki ajanın başlayacağı somut görev [`theme-led araştırma pilotu`](docs/NEXT_RESEARCH_TASK.md) dosyasında.


## En son araştırma — 4 Kasım 2026

Downtempo/benzer türler pilotinin kısmi Spotify UI sonuçları [`SPOTIFY_SCREENING.md`](reports/downtempo-2026-11-04/SPOTIFY_SCREENING.md), yapılandırılmış arama kayıtları ise [`spotify_ui_checks.json`](data/downtempo-2026-11-04/spotify_ui_checks.json) içindedir. Şu ana kadar doğrulanmış düşük-rekabetli bir “gold mine” yok; sonuçlar giriş yapılmamış İngilizce-Hindistan locale’li arayüzle sınırlıdır ve aday query coverage’ı tamamlanmamıştır.
