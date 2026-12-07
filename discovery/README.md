# Haftalık keşif rutini (tür sorgusu olmadan)

2026-12-07 denemesinde ([rapor](../reports/discovery/2026-12-07/TAKTIK_DENEMESI.md)) en iyi çalışan taktikler bu klasörde rutine çevrildi:

| Adım | Ne yapar | Kaynak |
|---|---|---|
| `rss` | `watchlist.json` kanallarının son yüklemeleri, izlenme/gün, tema özeti (`theme_summary.json`). İzlenmeler `data/discovery/video_snapshots.csv`'ye eklenir; sonraki turda hız ölçülür (`vpd_basis`: `measured` = iki gözlem farkı, `estimate` = izlenme/yaş) | YouTube kanal RSS (hesapsız, limit sorunu yok) |
| `outliers` | Kanal medyanının çok üstünde izlenen son 21 günlük videolar → `chain_seeds.json`. Açılmış/kapalı temaların kanalları hiç çekilmez | yt-dlp flat + RSS |
| `chain` | Tohum videoların yanındaki önerilen videolar | watch sayfası (hesapsız). ~15 sayfada HTTP 429; 12 sn bekler, art arda 2 hatada durur, kalanları `chain_pending.json`'a, Composio yedeği için hazır argümanları `fallback_queries.json`'a yazar |
| `clusters` | Aynı başlık kalıbını kullanan ≥3 farklı kanal = kopya kümesi (yükselen tema işareti); yeni kanallar `watchlist_candidates.json`. Her kümede risk bayrağı: `independent_channels` (benzer adlı kanallar tek sayılır), `ai_hint_channels` (başlık/kanal adında AI ibaresi). Bayrak eleme yapmaz, elle bakılacak kümeyi gösterir; AI ibaresi çoğu AI kanalında yazmadığı için zayıf sinyaldir | zincir + RSS başlıkları |
| `suggest` | Kümelerin kalıplarını YouTube ve Google ("spotify <kalıp>") otomatik tamamlamasıyla doğrular | suggestqueries.google.com |

```bash
pip install yt-dlp
python3 discovery/weekly.py                    # hepsi, bugünün tarihiyle
python3 discovery/weekly.py rss clusters       # sadece bazı adımlar
NODE_PATH=$(npm root -g) node discovery/spotify_search.js queries.json out.json   # Spotify rekabeti (Playwright)
cd discovery && python3 -m unittest discover -s tests                            # çevrimdışı testler
```

**Spotify kontrolü:** betik `open.spotify.com/search/<sorgu>/playlists` adresini açar. Bu, arama kutusuna yazıp `Playlists` sekmesine tıklamaya eşdeğerdir: 2026-12-07'de 3 sorguda tıklama aynı adrese gitti ve ilk 10 kart aynı sırayla geldi (`docs/DECISIONS.md`). Çıktı sorgu başına `status` (`completed` / `access_issue`), zaman, locale, oturum ve ilk 8 kart (`owner`, `spotify_owned`, ilk 4 kartta `saves`; 3. argümanla değişir). `access_issue` "rekabet yok" demek değildir.
Çıktı: `data/discovery/<tarih>/`.

## İstekler bloklanırsa (429)

Bütün istekler çalıştığı makinenin IP'sinden hesapsız gider. Bulut makinesinin IP'si watch sayfalarında birkaç istekten sonra 429 alıyor. Bu durumda limitler aşılmaya çalışılmaz; yedek yol:

1. **Composio YouTube (resmi Data API, kullanıcının bağlantısı):** `chain_pending.json`'daki her tohumun ayırt edici başlık parçasıyla `YOUTUBE_SEARCH_YOU_TUBE` (`order=viewCount`, `publishedAfter` = son 30 gün, `videoDuration=long`). "İlgili videolar" API'de yok, ama aynı kalıbı kopyalayan kanalları bu arama doğrudan bulur. 2026-12-07'de 5 tema için bu yolla 31 yeni kanal bulundu. İzlenme sayıları için `YOUTUBE_GET_VIDEO_DETAILS_BATCH`.
2. Bulunan kanallar `watchlist.json`'a eklenir (`"added": "<YYYY-MM-DD>", "source": "composio-fallback"`); sonraki haftalarda RSS ile izlenir.
3. TinyFish `fetch_content` watch sayfasının yan önerilerini döndürmüyor (yalnız sayfa altbilgisi), bu iş için kullanılmıyor.

## Tema durumu (`theme_status`)

`watchlist.json` içindeki `theme_status`, playlisti açılmış (`opened`) ya da rekabet yüzünden kapatılmış (`closed`) temaları tutar. `outliers` bu temaların kanallarını zincir tohumu yapmaz; aksi hâlde rutin her hafta aynı temaları yeniden bulur. Bu temalar RSS ile izlenmeye devam eder (`theme_summary.json`). Yine de tohum yapmak için `--include-done`.

`chain` adımı 429 yüzünden tohum bırakırsa `fallback_queries.json` yazar: her bekleyen tohum için Composio `YOUTUBE_SEARCH_YOU_TUBE`'a doğrudan verilecek argümanlar (başlığın en ayırt edici parçası, son 30 gün, `order=viewCount`).

## İzleme listesi bakımı

- `clusters` adımının `watchlist_candidates.json` önerilerini ve Composio yedeğinin kanallarını haftada bir `watchlist.json`'a ekle.
- 30 günde yüklemesi kalmayan kanalları çıkar.
- Tema etiketleri (`theme`) `theme_summary.json`'daki toplamları belirler.
