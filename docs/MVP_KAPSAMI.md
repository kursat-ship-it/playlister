# Playlister MVP Kapsamı v0.3

> **7 Aralık 2026 notu:** Bu belge 4 Kasım kapsamıdır. Daha yeni kararlar [`DECISIONS.md`](DECISIONS.md) içindedir ve çeliştiği yerde onlar geçerlidir: kullanıcı istediğinde Spotify'da liste açma/parça ekleme, `/search/<sorgu>/playlists` adresinin `Playlists` sekmesine eşdeğer sayılması, tür sorgusuz `discovery/` rutini. `pilot/score.py` skoru yalnız sorguları kendi içinde sıralamak için iç yardımcıdır; kullanıcıya fırsat puanı olarak sunulmaz.

Son güncelleme: 4 Kasım 2026

## 1. Ürün amacı

Playlister, yeni YouTube set/mix videolarını keşif kaynağı olarak kullanıp İngilizce dinleyicilerin yazabileceği **anlamlı playlist arama niyetleri** bulur. Amaç sadece bir DJ’i veya tek videoyu tanıyanların arayacağı adı tekrar etmek değildir. Öncelik, insanların arayabileceği bir müzik ihtiyacıyla (mood, ortam veya kullanım + tür) Spotify’da görünen güçlü alternatifleri karşılaştırmaktır. Aşırı genel tür sözcüğü de sırf yeni bir DJ adına bağlı, talep işareti olmayan dar sorgu da tek başına iyi fırsat sayılmaz.

İki boyut ayrı değerlendirilir: (1) arama niyeti/talep için hangi somut proxy’ler var, (2) belirlenen Spotify query’sinin görünür playlist sonuçlarında ne tür alternatifler çıktı? Spotify arama hacmi, sorgu sayısı, rank yüzdesi veya aday playlist stream’i mevcutmuş gibi üretilmez. “Geniş talep + düşük rekabet” hipotezi açıklamalı ve belirsizlikleriyle sunulur; başarı veya organik büyüme vaadi değildir.

Sistem yalnızca aday fikri önerir. Kullanıcı müziği dinler, playlisti kendi Spotify hesabında elle oluşturur ve yayın kararını verir. Haftada yaklaşık beş liste kapasite varsayımıdır; her çalışmada beş fikir üretme şartı değildir.

## 2. Kullanıcı kapsamı

İngilizce dinleyici; başlangıç türleri trip-hop, downtempo, techno, house, R&B, trap ve yakını. Yalnız tek bir ülkeye özgü ranking iddiası yok. Kullanıcının `ROOFTOP LOUNGE - Cool Music` listesi atmosfer + daha genel dinleme ifadesi için referans örneğidir; 4 Kasım 2026 incelemesinde 15.809 saves ve 87 songs gösteriyordu. Kullanıcının listenin zamanla büyüdüğü gözlemi doğrudan Spotify arama hacmi, belli keyword sırası veya YouTube kaynağı kanıtı sayılmaz.

Kullanıcı listeyi kendi hesabında dinleyip değerlendirir. MVP’de Spotify Premium, kullanıcı hesabı oturumu veya yazma izni kullanılması varsayılmaz; kullanıcının masaüstü cihazı gerekmez.

## 3. Kapsam dahilinde

MVP yeni/son dönem YouTube DJ set/mix videolarını ve bunlardan çıkarılabilecek theme-led fırsatları araştırır. Her adayda hem daha geniş anlaşılır query’ler (mood/ortam/kullanım + tür) hem de gerekirse DJ/seri/exact-set query’leri olur. Theme-led ifade ana fırsat olabilir; video başlığı playlist adına otomatik kopyalanmaz. Videoda temellenmeyen başlık, seri veya kullanım amacı uydurulmaz.

MVP kaynak tarihini ve ham görünür YouTube sayaçlarını, adayın dinleme niyetini, arama query’lerini, talep proxy’lerini, Spotify playlist sonucu sınıflarını, belirsizlikleri, İngilizce önerilen adı ve insan kararını gösterir. Talep proxy’leri ile rekabet ölçümü birbirinden ayrıdır.

## 4. Query ve başlık ilkesi

Her adayda sınırlı bir query paketi hazırlanır: geniş tür/need baseline; iki doğal medium-tail tema query’si; gerektiğinde bir kullanım/mood alternatifi; bir DJ/seri/exact-set kontrolü. Her query `broad`, `medium_tail`, `source_identity` veya `exact` olarak işaretlenir ve neden gerçekçi olduğu yazılır. Başlık öncelikle dinleme ihtiyacını ifade eder; DJ/seri/tarih yardımcı unsur olabilir. Arama hacmi olmadığı için bu hiyerarşi gerçek volume ölçümü değil, açıkça belirtilen araştırma tasarımıdır.

İyi başlığın DJ adı çıkarıldığında da dinleyiciye ne dinleyeceğini anlatması beklenir; set-led adayda DJ/seri adının gerekli olduğu ayrıca gerekçelendirilir. Ana başlığın broad tür sözcüğü etrafında aşırı kalabalık olma ihtimali varsa, kaynakla tutarlı medium-tail context/mood ekle; anlamsız ya da uydurma uzun sözcük dizisiyle yapay düşük rekabet üretme.

## 5. Spotify rekabet kontrolü

Her gerçekçi query şu UI akışıyla tek tek incelenir:

1. Spotify arama alanına sorguyu gir.
2. Sonuçların yüklenmesini bekle.
3. Görünür sonuç türlerinden `Playlists` sekmesine açıkça tıkla.
4. Yalnız bu sekmedeki görünür playlist kartlarını oku; mümkünse en yakın rakibin sahip/açıklama/içerik sayfasını aç.
5. Query, tıklama/yükleme durumu, gözlem zamanı, locale/market, oturum bağlamı ve görülen playlistleri kaydet.

`All` görünümü, web araması/snippet veya playlist adıyla benzer başka bir YouTube videosu bu kontrolün yerine geçmez. `Loading`, blank, consent/timeout veya sonuç/sekme yüklenememesi `access_issue` olur; “sonuç yok” ya da “rekabet yok” değildir. Oturumsuz bulut Spotify sonuçları kullanıcının hesabı/ülkesiyle aynı değildir.

Durum alanları tutarlı olsun: query düzeyinde `query_status=completed` yalnızca sorgu girilip sonuç yüklendikten ve `Playlists` sekmesine tıklanıp görünen kartlar (kart yoksa boş liste) kaydedildikten sonra verilir; akış tamamlanamazsa `query_status=access_issue`. Aday düzeyinde planlanan tüm sorgular tamamlandıysa `query_coverage=complete`, bazıları tamamlandıysa `partial`, hiçbiri tamamlanmadıysa `unknown` kullanılır. `completed` ve boş görünür kart listesi, yalnız o query/oturum için “görünen playlist eşleşmesi yok” demektir.

Her kart ayrı sınıflanır: `exact_same_set`, `theme_competitor`, `genre_adjacent`, `word_match_only`, `spotify_created` (`Radio`, `Mix`, `This Is` gibi) veya `unknown`. Kullanıcı tarafından hazırlanan liste ile Spotify tarafından üretilen liste karıştırılmaz. Farklı video/aynı DJ/aynı seri tek başına aynı set playlisti kanıtı değildir. “Kontrol edilen sorgularda güçlü görünür alternatif az” kapsamlı düşük rekabet iddiası değildir.

## 6. Talep ve kanıt sınırları

YouTube views/likes/comments, o video/kanaldaki YouTube ilgisidir; Spotify search volume değildir. Spotify’daki rakip playlist saves, rakip liste bağlamıdır; hedef query hacmi değildir. Yorumlar, title patterns veya bağımsız video tekrarları yardımcı proxy olabilir; her biri kaynağı/tarihiyle belirtilir ve nedensellik iddiası oluşturmaz. Bir YouTube sayfası “Music/Songs” paneli gösteriyorsa bu tek başına tam tracklist değildir. Üçüncü taraf tracklist, resmi Spotify playlist veya bütün parçaların Spotify’da bulunduğu anlamına gelmez.

Her aday için talep değerlendirmesi `destekleyici sinyal`, `makul ama zayıf hipotez` ya da `kanıt yetersiz`; Spotify rekabeti `güçlü doğrudan alternatif görüldü`, `tema/genre alternatifi var`, `kontrol edilen görünür sonuçlarda güçlü alternatif az`, ya da `unknown` olarak ayrı verilir. Tek numeric bileşik puan yoktur.

## 7. Aday kartı zorunlu alanları

Her kart şunları içerir: kaynak URL’si, video tarihi/süresi ve ham views/likes/comments (kaynak + gözlem zamanıyla); hedef genre; `theme-led`/`set-led`; listening need; önerilen İngilizce isim ve gerekçesi; query listesi ve niyet seviyesi; her query için arama alanına girme, `Playlists` tıklama, yükleme durumu ve gözlem context’i; her görünür sonuç için başlık/URL/sahip/sınıf/kanıt; talep proxy’leri; Spotify volume’un mevcut olmadığı notu; tracklist durumu (`creator_provided`, `third_party`, `partial_attribution`, `unknown`); kullanıcı mevcut listeleriyle overlap (tam envanter yoksa `unknown`); bilinmeyenler; `incele`, `beklet`, `ele`, `yetersiz kanıt` kararı ve kaynak güvenini anlatan confidence.

## 8. Kapsam dışı

- Kullanıcı istemeden Spotify’da playlist oluşturma, güncelleme, parça ekleme/çıkarma (istek üzerine yapılabilir: 7 Aralık kararı).
- Tam otomatik tracklist/parça eşleme veya ses indirme/tanıma.
- Artist submission, ödeme, otomatik editoryal başvuru veya küratörlük kararı.
- Geniş ölçekli scraping, sürekli Spotify ranking izlemesi, 7/24 scheduler veya performans dashboard’u.
- Onaysız YouTube türetilmiş growth/momentum score, Spotify volume tahmini ya da birleşik YouTube + Spotify puanı.
- Beş aday kotasını doldurmak için zayıf fikir uydurma.

## 9. Kabul testleri

1. Theme-led varsayılanında playlist adı DJ adını çıkarsak da anlaşılır bir İngilizce dinleme ihtiyacını ifade etmeli. Sadece fanların yazacağı başlık varsa medium-tail tema sorgusu gösterilmeden aday “yüksek arama potansiyelli” olamaz.
2. Query setinde broad baseline, en az iki doğal medium-tail ve gerekliyse ayrı source/exact sorgusu bulunmalı; her query intent seviyesi ve gerekçeyle saklanmalı. Tam video başlığı varsayılan playlist adı olmamalı.
3. Her Spotify rekabet query’sinde arama alanına girme, sonuçları bekleme ve `Playlists` sekmesine gerçekten tıklama kaydı bulunmalı. Akış tamamlanmadıysa `query_status=access_issue` olur.
4. Yüklenmiş ve filtreye tıklanmış sayfanın boş kart listesi `query_status=completed`, `visible_results=[]` olarak kaydedilir; yalnızca kontrol edilen görünür query sonucu boş demektir, “rekabet yok” değil. Yükleme hatası `access_issue` olur.
5. Exact set, aynı theme ihtiyacı, genre komşusu ve salt kelime eşleşmesi ayrı sınıflanmalı; Spotify `Radio/Mix/This Is` kullanıcı set playlisti diye sunulmamalı.
6. Different YouTube video aynı Spotify direct match sayılmamalı. Direct match için video/seri/tarih/açıklama/parça bağlamından kanıt gösterilmeli.
7. Spotify search volume, sıra yüzdesi, stream veya başarı olasılığı alanı üretilemez; bulunmayan verinin durumu görünür olmalı.
8. Her talep metriği platform, kaynak, birim ve timestamp taşır; tek YouTube view snapshot’ından büyüme hesabı yapılmaz.
9. `Music/Songs` paneli tam tracklist doğrulaması sayılamaz; tracklist kaynağı/sınıfı açık tutulur; otomatik parça eşleme yoktur.
10. Kullanıcının mevcut public playlist’leri tam incelenmediyse exact/tema overlap `unknown` olur; otomatik benzersizlik sonucu verilmez.
11. Görünür rekabet ölçümü yalnız query + locale/market + oturum kapsamını anlatır; “tüm kataloğu taradık/rekabet yok” iddiası üretmez.
12. Adayın kanıtı yetersizse çıktı sıfır olabilir; haftada beş hedefi bu kapıları düşürmez.
13. Onay, yalnızca kullanıcının sonraki manuel dinleme/kürasyon kararıdır; Spotify’da yazma veya başarı garantisi değildir.

## 10. Kaynak ve devam

Başarılı örnek: [ROOFTOP LOUNGE - Cool Music](https://open.spotify.com/playlist/76z1G3i9oZJr5eTT0rQFl5). Kullanıcı profili: [public profile](https://open.spotify.com/user/97w1e30bt9avssp4gsls5i7lr); 97 liste sayısı tarihli bir gözlemdir, tam envanter olarak kullanılmaz.

Kullanıcı tercihleri [`DECISIONS.md`](DECISIONS.md), uygulama adımları [`RESEARCH_PLAYBOOK.md`](RESEARCH_PLAYBOOK.md), ilk pilot hataları [`RETROSPEKTIF_2026-11-04.md`](archive/RETROSPEKTIF_2026-11-04.md) ve tarihsel pilot çıktısı [`reports/pilot-2026-11-04/PILOT_ONERILERI.md`](../reports/pilot-2026-11-04/PILOT_ONERILERI.md) içindedir.
