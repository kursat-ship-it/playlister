# Sonraki görev — theme-led arama niyeti pilotu

> **Arşiv (2026-12-07):** tarihsel kayıt; her turda okunmaz. Güncel kurallar `AGENTS.md` ve `docs/DECISIONS.md` içindedir.

Durum: yeni araştırma için hazır. Önce [`README.md`](../../README.md), [`AGENTS.md`](../../AGENTS.md), [`DECISIONS.md`](../DECISIONS.md), [`MVP_KAPSAMI.md`](../MVP_KAPSAMI.md), [`RESEARCH_PLAYBOOK.md`](../RESEARCH_PLAYBOOK.md) ve [`RETROSPEKTIF_2026-11-04.md`](RETROSPEKTIF_2026-11-04.md) oku.

## Amaç

Yeni bir küçük pilotla, kullanıcının eleştirdiği dar DJ-only başlıklardan uzaklaşıp İngilizce dinleyicinin arayabileceği **anlaşılır theme + genre/use-case query’leri** bul. Bir YouTube seti bu temayı keşfetmeye destek olabilir; playlist adının illa creator veya videonun exact title’ı olması gerekmez. Aranma potansiyelini ve Spotify’da görünür rekabeti ayrı sınayarak en fazla 3–5 güçlü inceleme adayı sun; kanıt yoksa daha azı/hiçbiri olabilir.

Bu bir kodlama veya otomasyon görevi değildir. Eski TONI BA/DJ Luane başlıkları mevcut hedef için doğrulanmış öneriler değildir. Brandan Duke örneği aynı-set Spotify playlisti olduğu için düşük rekabetli aday değildir. Eski pilot verisini değiştirme; yeni araştırmayı yeni tarih klasöründe tut.

## Araştırmacının yapacakları

1. Başlangıç türlerini kapsayan İngilizce query aileleri üret: trip-hop, downtempo, techno, house, R&B, trap ve makul komşuları. İlk kelimeleri mümkün olduğunca dinleme ihtiyacı, mood, ortam veya kullanım taşısın; DJ/seri query’si yalnızca kaynak eşleşmesi için destekleyici kalsın.
2. Her aday için bir broad baseline, en az iki doğal medium-tail theme+genre/use-case ifadesi ve en fazla bir source/exact identity kontrolü hazırla. Her phrase’in neden gerçek bir kullanıcı araması olabileceğini ve hangi içerik/bağlam kanıtının desteklediğini yaz.
3. Talep proxy’si varsa platform, tarih, scope ve kaynağıyla yaz. YouTube views YouTube ilgisidir; Spotify search volume/saves değildir. Harici arama eğilimi kullanacaksan araştırma skill/izin koşullarına uy, geo ve tarih aralığını kaydet; Spotify talebi gibi adlandırma.
4. Her Spotify query’sinde Playbook’taki gerçek UI sırasını uygula: arama alanına gir → yükleme bekle → `Playlists` sekmesine tıkla → kartları sınıflandır. UI adımı yoksa sorgu tamamlanmış sayılmaz. Yalnız `All` veya `/playlists` URL’ye gitme ile rapor oluşturma.
5. Kartları exact same set, theme competitor, genre adjacent, word match only ve Spotify-created olarak ayır. Aynı DJ/seri adı tek başına exact set kanıtı değildir. Her query’nin yüklenme durumu ve oturum/locale bağlamını kaydet.
6. Her playlist adında medium-tail dinleme niyetini öne al; DJ/seri/tarih yalnız gerçekten hatırlama/arama değerini artırıyorsa ikincil olsun. Mood, tür veya ortam uydurma. Tam parça çıkarımı ve Spotify playlist oluşturma yok.

## Teslim

Yeni tarihle şu dosyaları üret:

- `reports/<YYYY-MM-DD>/THEME_PILOT.md`: Türkçe, mobilde okunabilir kısa liste; her adayda query niyeti, neden arandığına dair proxy, UI playlist rakipleri, isim, karar, belirsizlik ve kaynak.
- `data/<YYYY-MM-DD>/candidates.json`: ham source/observation/query/result records ve karar sınıfı. Raporla aynı canonical isim/verdict kullanılmalı.
- `data/<YYYY-MM-DD>/README.md`: gözlem zamanı, erişim/locale sınırları, hangi sorgular tamamlandı/erişilemedi ve data schema açıklaması.

## Kabul koşulları

- Sadece DJ/tek setin hayranlarına hitap eden adlar, geniş theme query’si ve dayanağı yoksa ana öneri olamaz.
- Spotify search volume, playlist rank veya başarı garantisi üretilmez.
- Rekabet her gerçek query’de UI `Playlists` sekmesiyle kontrol edilir; yüklenmeyen query `query_status=access_issue`, aday düzeyindeki coverage ise `partial`/`unknown` olur. Loaded empty sonuç `completed` + boş görünür liste olarak yazılır; sıfır rekabet sayılmaz.
- Aynı-set playlisti ile aynı tema/genre alternatifleri açıkça ayrıdır.
- Talep sinyali ile rekabet notu ayrı verilir; görünür low direct competition, bütün Spotify pazarında low competition diye abartılmaz.
- Beş sayısı zorunlu değildir. Kullanıcı onayı olmadan Spotify hesabı/playlistinde yazma işlemi ve periyodik otomasyon yapılmaz.
