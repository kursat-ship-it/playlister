# Downtempo ve benzer türler — Spotify UI ara taraması

**Tarih:** 4 Kasım 2026 · **Son tamamlanan sorgu:** 12:35 (+03:00)  
**Durum:** Kısmi tarama; bu turda doğrulanmış bir “gold mine” yok. Playlist oluşturulmadı ve Spotify hesabında işlem yapılmadı.

## Özet karar

İlk üç sorguda Downtempo Hip-Hop teması hem broad hem iki farklı medium-tail ifadede çok sayıda görünür Spotify Mix’i ve kullanıcı playlist’iyle karşılaştı. `late night mellow downtempo hip hop` daha dar bir ihtiyaç gibi görünse de sonuçlarda late-night, mellow, trip-hop ve downtempo başlıklı alternatifler yine tekrarlanıyor. Bu aday şu anda **beklet / düşük öncelik**: YouTube seti ve tema makul olsa da görünen arama rekabeti belirgin; Spotify arama hacmi ise bilinmiyor.

`organic house mix` sorgusunda Spotify Mix/editorial listeleri ve çok sayıda kullanıcı playlist’i göründü. Kullanıcının daha önce paylaştığı `ROOFTOP LOUNGE - Cool Music` playlist’i de **aynı Spotify ID’siyle** sonuçlarda bulundu. Bu, bu broad arama için portföy çakışması ve görünür rekabet sinyalidir; mevcut listenin neden büyüdüğünü veya Spotify arama hacmini kanıtlamaz. Yeni bir genel “Organic House” listesi şu aşamada **önerilmiyor**. “Warm organic house sunset” gibi sorgular henüz sınanmadığı için daha dar, gerçekçi bir dinleme ihtiyacının rekabeti azaltıp azaltmadığı açık değil.

Kalan ambient/experimental deep-listening videosu bu turda Spotify’da kontrol edilmedi. Bu nedenle onun için ne düşük rekabet ne de fırsat sonucu çıkarılabilir; şu an yalnızca **kontrol edilmemiş aday** durumundadır.

## Tamamlanan UI kontrolleri

Her tamamlanmış sorguda Spotify arama alanına ifade girildi, All sonuçlarının yüklenmesi beklendi ve görünür **Playlists** sekmesine ayrıca tıklandı. Filtrelenmiş sonuç sayfalarında 30 kartlık sonuç içeriği döndü; Spotify toplam sonuç sayısını göstermedi. Kart sahipleri ve başlıklar kaydedildi, ancak kartların playlist detay sayfaları açılmadı. Bu nedenle kullanıcı listeleri için sınıflandırmalar başlık düzeyinde ön elemedir.

| Aday | Sorgu | Gözlenen temel sonuç | Durum |
|---|---|---|---|
| `jamzazz` — downtempo/hip-hop | `downtempo hip hop mix` | Spotify’ın Downtempo Hip Hop Mix/Downtempo Mix’leri; ayrıca Prisma Music Group ve kullanıcıların Downtempo/Trip-Hop/Hip-Hop listeleri | Tamamlandı; yüksek görünür yoğunluk |
| Aynı | `downtempo hip hop for relaxed work` | Doğrudan downtempo/hip-hop listeleri ile “relax/work/study”, “low key” ve “work flow” alternatifleri tekrarlandı | Tamamlandı; tema için güçlü görünür alternatifler var |
| Aynı | `late night mellow downtempo hip hop` | Spotify Late Night Beats/Mellow Bars ile kullanıcıların Mellow Hip Hop, Lowkey Late Nights, Late Night Trip Hop ve Downtempo Hip-Hop listeleri | Tamamlandı; belirgin düşük-rekabet boşluğu görülmedi |
| `E.F.G. Sound #164` — organic/progressive house | `organic house mix` | Spotify Organic House Mix/Chill Organic House Mix ve kullanıcıların organik/deep-house, Ibiza, sunset, beach/loungе playlist’leri; kullanıcının ROOFTOP listesi de göründü | Tamamlandı; broad sorgu kalabalık ve mevcut listeyle çakışıyor |

Tam kart kayıtları, Spotify URL’leri, kart sahipleri ve sınıflandırma notları [`spotify_ui_checks.json`](../../data/downtempo-2026-11-04/spotify_ui_checks.json) dosyasındadır. Keşfedilen YouTube videoları ve kaynak bağlamı [`SHORTLIST_DRAFT.md`](SHORTLIST_DRAFT.md) içinde yer alır.

## Aranma potansiyeli hakkında ne biliyoruz?

**Spotify arama hacmi ölçülmedi.** Spotify’ın bu herkese açık arayüzü query volume, gösterim, sıralama yüzdesi veya dönüşüm sağlamadı. Sonuçlarda çok sayıda playlist çıkması yalnızca o oturumda görünen rekabeti anlatır; talebin yüksek olduğunu kanıtlamaz. Benzer şekilde, az sonuç da düşük talep veya “boş pazar” anlamına gelmez.

Aday videoların YouTube görüntülenmeleri YouTube ilgi sinyalidir; Spotify talebi değildir. Önceki shortlist’in başlık ve kullanım bağlamı gerçekçi İngilizce arama hipotezleri üretmeye yetiyor, fakat bu hipotezlerin aranma hacmini doğrulamıyor.

## Oturum ve pazar sınırı

Kontrol, giriş yapılmamış sandbox Spotify web arayüzünde gerçekleşti; ekranda “Log in” vardı. Dil İngilizceydi ve `/in-en/` sayfa bağlantıları ile `/popular-in/in` footer’ı Hindistan-İngilizce locale göstergesi verdi. Kullanıcının Spotify hesabındaki pazar/kişiselleştirme bilinmiyor; sonuçlar kullanıcının kendi hesabındaki sonuçlarla aynı kabul edilmemelidir.

## Prosedür notları ve hatalar

1. `downtempo hip hop for relaxed work` sorgusunun ilk denemesinde mevcut Playlists filtresi aktifken arama alanı değiştirildi; Spotify filtreli rotayı koruduğu için o deneme tamamlanmış UI kontrolü sayılmadı. Sorgu temiz arama ekranından yeniden girildi, All sonuçlarının yüklenmesi beklendi ve Playlists sekmesine açıkça tıklandı. Rapora yalnızca bu düzeltilmiş çalışma dahil edildi.
2. `/search` sayfasına geçişlerden birinde tarayıcı kısa süreli `about:blank` gösterdi. Bu durum sonuç yok diye yorumlanmadı; sayfa tekrar açıldı ve normal arama akışı tamamlandı.
3. İlk query paketleri zorunlu `source_identity` sorgusunu içermiyordu. Bu planlama açığı nedeniyle aday query coverage’ı `partial` kaldı; source/DJ sorgusu yapılmış gibi gösterilmiyor.
4. Spotify kartlarına tıklanıp playlist içerikleri, açıklama, kaydetme sayısı veya takipçi verisi incelenmedi. Kullanıcı playlist’leri için rekabet sınıflaması sonuç kartındaki isim/owner bilgisine dayanıyor.

## Aday durumu ve sıradaki iş

- **`2CGKMFHQptI` — Low-Key Downtempo Hip-Hop for Easy Evenings:** üç tema sorgusu tamamlandı; sonuçlar kalabalık. `source_identity` eksik olduğundan kapsam hâlâ `partial`, ancak mevcut veriye göre devam önceliği düşük.
- **`eujzQGJMmwQ` — Warm Organic House for Sunset & Slow Evenings:** yalnız broad sorgu tamamlandı. Aynı genel aramada ROOFTOP playlist’i ve başka lounge/sunset/organic-house listeleri var. Medium-tail ve source-identity sorguları yapılmadan bu adayın farklılaşabildiği söylenemez.
- **`95J7b55Irxk` — Ambient/Experimental Deep Listening:** henüz Spotify sorgusu yapılmadı (`unknown`). Bir sonraki gerçek kontrol için daha makul test alanı olabilir; fakat fırsat sonucu verilmiş değildir.

### Devam edilecek sorgu paketi

1. Organic house: `warm organic house sunset mix`; `melodic progressive house dinner background music`; ardından E.F.G./set kimliği sorgusu.
2. Ambient: `ambient electronic music`; `experimental ambient electronic mix`; `ambient music for deep listening and late night focus`; ardından creator/set kimliği sorgusu.
3. Her query için tekrar **arama alanı → sonuçları bekle → Playlists sekmesine açık tıkla**. Spotify’da yeni bir playlist açmadan önce yeterli talep proxy’si ve playlist içerik uygunluğu ayrıca değerlendirilmeli.

Bu ara rapor aday önerilerinin son kararı değildir; şu ana kadar ölçülen dört sorgunun sınırlı kaydıdır. Haftalık beş hedefine ulaşmak için kanıt eşiği düşürülmemelidir.
