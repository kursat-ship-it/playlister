# Playlister

Playlister, YouTube’da **yükselmeye başlamış veya yükselme ihtimali olan** set/mix/playlist videolarını bulup, başlıklarındaki aranabilir ifadeyi çıkaran ve o ifade için Spotify’daki görünür rekabetin elle kontrolünü hazırlayan bir **küratör araştırma radarıdır**. Amaç, arama ile bulunup organik takipçi kazanabilecek playlist fikirleri üretmektir.

## Güncel hedef

**10 Kasım 2026 kullanıcı tanımı:** yükselen YouTube set/playlist videolarını bul, aynı talebi karşılayan başlıkla Spotify playlisti aç, aramadan organik takipçi kazan, yeterli takipçide submission ile gelir elde et. Yöntem: [`docs/ORGANIK_BUYUME.md`](docs/ORGANIK_BUYUME.md). Ad kuralı: tema videosunda ortak ifade, tanınmış DJ setinde birebir başlık ([`docs/DECISIONS.md`](docs/DECISIONS.md)).

Sadece bir DJ’i tanıyanların arayacağı video başlıklarını playlist adı yapmak yeterli değil. Varsayılan öncelik; geniş talep ihtimali olan ama aşırı genel olmayan **anlaşılır tema + tür / kullanım bağlamı** arama niyetidir. DJ, seri, set veya tarih bilgisi yardımcı/ikincil olabilir. “House music” kadar geniş ve rekabetli ya da “yalnızca DJ X hayranı” kadar dar olmak tek başına iyi hedef değildir. Spotify arama hacmi mevcutmuş gibi davranmayız; arama potansiyelini gerekçeli sinyaller, rekabeti ise sınırlı ve doğru UI yöntemiyle gözlenen sonuçlar üzerinden ayrı anlatırız.

## Yeni ajan için başlangıç sırası

1. [`AGENTS.md`](AGENTS.md) — çalışma kuralları ve sınırlar (okuma listesi orada).
2. [`docs/DECISIONS.md`](docs/DECISIONS.md) — kullanıcının kesin tercihleri; en yeni karar geçerlidir.
3. [`discovery/README.md`](discovery/README.md) — birincil haftalık keşif rutini.

Gerektiğinde: [`docs/RESEARCH_PLAYBOOK.md`](docs/RESEARCH_PLAYBOOK.md) (Spotify kontrolü, kart şeması), [`docs/ORGANIK_BUYUME.md`](docs/ORGANIK_BUYUME.md) (yöntem), [`docs/MVP_KAPSAMI.md`](docs/MVP_KAPSAMI.md) (4 Kasım gereksinimleri), [`pilot/README.md`](pilot/README.md) (tür profilli hat). Tarihsel: [`docs/archive/`](docs/archive/) ve [`reports/pilot-2026-11-04/PILOT_ONERILERI.md`](reports/pilot-2026-11-04/PILOT_ONERILERI.md).

## Kullanıcıdan gelen kapsam

- Hedef kitle: İngilizce arama yapan, mümkün olduğunca geniş dinleyici kitlesi.
- Başlangıç türleri: trip-hop, downtempo, techno, house, R&B, trap ve yakınları. 2026-12-07'den beri ana keşif tür sorgusu kullanmayan `discovery/` rutinidir.
- Haftada yaklaşık beş **iyi** playlist operasyonel hedeftir; sistem kotayı doldurmak için zayıf fikir üretmez.
- Fikirleri sistem önerir, müzik uygunluğuna kullanıcı dinleyerek karar verir. 2026-12-07'den beri kullanıcı istediğinde Claude önerilen playlisti kullanıcının hesabında açıp parça ekleyebilir (Composio Spotify); otomatik/izinsiz yazma, submission veya ödeme akışı yoktur.
- Kullanıcının başarılı `ROOFTOP LOUNGE - Cool Music` listesi bağlam örneğidir; geçmişteki başarının belirli anahtar kelime, sıra veya YouTube kaynağından geldiği kanıtlanmış değildir.

## Repo düzeni

- `discovery/`: haftalık keşif rutini (`weekly.py`, kendini yenileyen `watchlist.json`, tohum döndürme desteleri `seed_decks.json`, Spotify arama betiği); bkz. [`discovery/README.md`](discovery/README.md).
- `docs/`: güncel kararlar, gereksinimler, araştırma playbook’u ve yöntem; eski plan/retrospektif/görev `docs/archive/` altında.
- `reports/<tarih>/`: kullanıcıya sunulan tarihli araştırma sonuçları.
- `data/<tarih>/`: aynı araştırmanın ham/yapılandırılmış kayıtları; ilgili `README.md` veri dosyalarının statüsünü açıklar.
- `pilot/`: Python hattı (API anahtarı yok; `yt-dlp` + herkese açık autocomplete). `suggest → yt_scan → score → comments → rising → opportunities`. Kendi verisini `pilot/data/` altında tutar; bu, elle yapılan araştırmaların `data/` klasöründen ayrıdır.

## Hızlı başlangıç

Haftalık tur, kurulum ve 429 yedeği: [`discovery/README.md`](discovery/README.md) → "Tur akışı".

```bash
python3 discovery/weekly.py        # birincil: tür sorgusuz haftalık keşif
```

İkincil tür profilli hat: [`pilot/README.md`](pilot/README.md) (`cd pilot && ./run_daily.sh`, `PROFILE=house|techno|rnb|trap`).

## Proje durumu — 7 Aralık 2026

Birincil yöntem `discovery/` rutini. 7 Aralık'ta iki keşif turu ve bir yabancı göz testi yapıldı; 11 liste kullanıcının hesabında açıldı (`discovery/watchlist.json` → `theme_status`, haftalık save sayıları `data/discovery/playlist_saves.csv`). Raporlar: [`reports/discovery/2026-12-07/`](reports/discovery/2026-12-07/). Önceki durum notları (4 ve 10 Kasım): [`docs/archive/DURUM_KASIM_2026.md`](docs/archive/DURUM_KASIM_2026.md).
