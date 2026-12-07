# Ajan çalışma talimatları

## Görev ve güncel amaç

Bu repo, kullanıcının kendi Spotify hesabında elle oluşturacağı playlistler için **arama niyeti ve görünür rekabet açısından araştırılmış fikirler** üretmeye hazırlanıyor. YouTube set/mix videoları keşif girdisidir; isimlendirme her zaman DJ/video başlığına kilitlenmemelidir. Önce insanların İngilizce yazabileceği genel ama anlamlı bir dinleme ihtiyacını (tema + tür, mood + kullanım bağlamı) ara; DJ/seri/tarih adını yalnızca ikincil arama ipucu olarak ekle.

Her yeni çalışmaya başlamadan önce `README.md`, `AGENTS.md`, `docs/DECISIONS.md`, `docs/MVP_KAPSAMI.md`, `docs/RESEARCH_PLAYBOOK.md`, `docs/RETROSPEKTIF_2026-11-04.md`, `docs/NEXT_RESEARCH_TASK.md`, `docs/PROJE_PLANI.md` ve yalnız gerekiyorsa tarihsel pilot raporunu bu sırayla oku. Eski bir pilot raporunun dili ile en son kullanıcı kararı çelişirse **en yeni kullanıcı kararı** geçerlidir. Mevcut pilot, geniş arama talebi doğrulaması değil, tarihsel set-led denemedir.

## Kullanıcı tercihleri

- İngilizce arama/kitle; başlangıç türleri trip-hop, downtempo, techno, house, R&B, trap ve komşu türler.
- Hedef: aranabilirliği olabilecek, müzikal olarak tutarlı ve Spotify’da görünür güçlü karşılığı sınırlı fikir. Ne aşırı genel bir tür sözcüğü ne de yalnızca DJ hayranlarının tanıyacağı tek video başlığı tek başına fırsattır.
- Yaklaşık beş playlist/hafta kapasitedir, çıktı kotası değildir.
- 2026-12-07 kullanıcı kararı: kullanıcı istediğinde Claude önerilen playlistleri kullanıcının Spotify hesabında açabilir ve parça ekleyebilir (Composio Spotify bağlantısı). Submission ve ödeme yapma.
- Kullanıcı müzik uygunluğunu dinleyerek kendisi kararlaştırır.

## Zorunlu araştırma yaklaşımı

1. Video veya başka bir izinli keşif kaynağından **dinleme ihtiyacını** türet; kaynağın kanıtlamadığı mood, ortam veya marka uydurma.
2. Query paketinde en az bir geniş baseline, iki anlaşılır medium-tail (`context/mood + genre/use case`) ve bir creator/set kimliği sorgusu ayır. Her sorguya intent seviyesi ve gerekçesi ekle. Tam YouTube başlığını varsayılan playlist adına dönüştürme.
3. Aranma potansiyelini ve rekabeti ayrı değerlendir. Spotify search volume, stream veya sıralama yüzdesi uydurma. YouTube views, Spotify talebi değil; rakip playlist saves de hedef query hacmi değil.
4. Spotify rekabeti için gerçek UI akışı zorunludur: **arama alanına terimi yaz → sonuçların yüklenmesini bekle → `Playlists` sekmesine tıkla → yalnız bu sekmedeki görünür playlist kartlarını incele**. `All` görünümü, dış web sonuçları veya doğrudan `/playlists` URL’si tek başına bu kontrolü tamamlamaz.
5. Her sorguda query, zaman, görünen locale/market, oturum durumu, `Playlists` sekmesine tıklama, yükleme durumu, görülen kartlar ve kaynağı kaydet. Query status yalnızca `completed` (query girildi, sonuç yüklendi, Playlists tıklandı ve görünür kartlar kaydedildi; boş kart listesi de bu durumda olabilir) veya `access_issue` (prosedür tamamlanamadı) olur. Planlanan query’lerin tamamı tamamlandıysa adayın `query_coverage=complete`; bir kısmıysa `partial`; hiçbiri tamamlanmadıysa `unknown`. “Yüklendi ama bu sorguda görünür sonuç yok” tüm kataloğun yokluğu/rekabet yok anlamına gelmez.
6. Sonuçları en az şu şekilde ayır: aynı set/video, aynı tema ve güçlü tür/use-case alternatifi, salt kelime benzerliği/irrelevant. Ayrıca user playlist ile Spotify-created `Radio`, `Mix`, `This Is` kartlarını ayır.
7. “Düşük görünür doğrudan rekabet” demek, belirtilen sorguların ve oturum/locale kapsamının görünür kartları için sınırlı bir gözlemdir. Bütün katalog, bütün İngilizce pazar, hacim veya başarı sonucu değildir.
8. Kanıt zayıfsa beşliyi doldurma; `beklet`, `ele` veya `yetersiz kanıt` seç.

Detaylı, tekrarlanabilir akış `docs/RESEARCH_PLAYBOOK.md` içindedir. Tür sorgusu kullanmayan haftalık keşif rutini (RSS izleme listesi, önerilen videolar zinciri, kopya kümeleri) `discovery/README.md` içindedir.
Bir sonraki araştırma işinin tam kapsamı ve teslimi `docs/NEXT_RESEARCH_TASK.md` içindedir; kullanıcı yeni yönlendirme vermedikçe uygulama kodu yazmak yerine o manuel pilotla başla.

## Veri ve rapor disiplini

- Her ham metrikte kaynak URL’si, birim, gözlem zamanı ve varsa yuvarlama/access notu tut. Farklı snapshot’ları tek değere düzleştirme.
- Spotify Music/Songs paneli tam tracklist değildir. Tracklist için `creator-provided`, `third-party`, `partial attribution`, `unknown` ayrımlarını kullan.
- Exact set rakibi için yalnız aynı sanatçı kelimesi yeterli değildir; video/seri/tarih/açıklama/tracklist eşleşmesini kaydet. Farklı YouTube videosu Spotify direct competitor değildir.
- Kullanıcının 97 public playlistinin tamamı karşılaştırılmadı; tam envanter yoksa overlap `unknown`.
- İlk pilot JSON’ları tarihsel kayıttır. Eski gözlemleri sessizce yeniden yazma; düzeltme yeni timestamp’li addendum veya yeni date folder’da olsun. Rapor ve JSON’daki aday kararı/adı/sonuç sayısı birbiriyle tutarlı kalsın.
- Kullanıcıya yönelik rapor dili Türkçe; playlist başlıkları ve arama query’leri İngilizce.

## Güvenlik ve kapsam

Spotify'da yalnız kullanıcının istediği playlistleri aç/düzenle; başka hesap değişikliği yapma. Geniş scraping, sürekli ranking izleme, audio indirme veya izinsiz ses/parça tanıma yapma. API sırlarını, tokenları ve kişisel oturum bilgilerini repoya yazma. Herhangi bir API, kalıcı veri saklama, scheduler veya otomasyon uygulamasından önce güncel resmi platform politikalarını/izinleri yeniden doğrula; eski plan notları kendi başına erişim izni değildir.

## Değişiklik yaparken

- Kaynak belgeyi güncelle ve README başlangıç haritasını, eğer repo yapısı/iş akışı değişiyorsa aynı commit içinde düzelt.
- Yeni araştırmayı `data/<YYYY-MM-DD>/` ve `reports/<YYYY-MM-DD>/` altında sakla; ham gözlemle sentezi ayır.
- Metrik/rekabet kararı için her iddiayı yakınında kaynağa bağla; başarının, Spotify arama hacminin veya organik sıralamanın garanti edildiğini yazma.
- Kod/uygulama yoksa bunu açıkça söyle; araştırma dokümanlarını çalışan ürün gibi sunma.
