# Playlister — Keşif radarı planı v0.2

4 Kasım 2026 · Hazırlayan: Manus AI

Playlister’ın ilk sürümü, yeni YouTube set/mix videolarından **talep işareti bulunan, Spotify’da ihtiyacı iyi karşılanmayan ve kullanıcının playlist oluşturmasına değecek fikirleri** bulacak. Sistem öneri verir; playlisti kullanıcı kendi hesabında oluşturur. Hedef haftada yaklaşık 5 iyi seçimdir, kaliteden bağımsız 5 liste üretmek değildir.

## 1. Kesinleşen kapsam

Başlangıç türleri triphop, downtempo, techno, house, R&B, trap ve yakın türlerdir. Playlist isimleri ve hedef aramalar İngilizce olacak. “İngilizce kitle”, tek bir ülkede herkese aynı Spotify sonuçlarının gösterildiği anlamına gelmez; değerlendirmelerde arama bağlamı açık tutulacak.

İlk sürüm yalnızca keşif, aday incelemesi ve gerekçeli öneri sunacak. Otomatik playlist oluşturma/güncelleme, tam parça eşleştirme modülü, artist submission yönetimi, ödeme ve müzik dinleme kararı kapsam dışında. Kullanıcı submission tarafını kendisi yönetiyor; bu alanda ek araştırma veya entegrasyon yapılmayacak.

Kullanıcının Spotify Premium hesabı var. Masaüstü cihazı yok; araştırma ve geliştirme Manus’ın bulut/sandbox ortamında yapılacak. Bu aşamada Spotify yazma yetkisi, yerel tarayıcı veya cihaz bağlantısı gerekmiyor. İleride periyodik çalışacak ürünün host/scheduler’ı ayrıca seçilecek; sandbox’ta dosya bulunması 24/7 çalışan sistem kurulduğu anlamına gelmez.

## 2. Mevcut listelerden ne öğrendik?

Başarılı örnek **ROOFTOP LOUNGE - Cool Music**. Herkese açık sayfa 4 Kasım 2026 incelemesinde **15.809 saves**, **87 şarkı** ve yaklaşık **5 saat 30 dakika** gösterdi. Açıklama Deep House, Organic House ve Afro House’ı; rooftop bars, sunset lounges ve day-to-night gibi kullanım bağlamlarını birlikte taşıyor. Sayfa listede düzenli güncelleme yapıldığını belirtiyor. “Saves”, sayfanın gösterdiği etikettir; stream veya aktif dinleyici sayısı değildir. [1]

Kullanıcı bu büyümenin yıllar içinde gerçekleştiğini belirtti. `cool music` veya `lounge playlist` aramalarında ilk 5’te olabileceğini düşünüyor; bu sıralama tarafımızdan doğrulanmadı. İlk kaynak YouTube videosu ve playlistin oluşturulduğu tarih bilinmiyor. Bu nedenle “şu sürede şu dönüşümle büyüdü” veya “başarıyı bu anahtar kelime sağladı” diyemeyiz.

Önemli hipotez: Başlık hem belirgin bir atmosferi — rooftop lounge — hem daha genel bir dinleme niyetini — cool music — karşılıyor. Başarı yalnızca bir video ismini erken kullanmaktan değil, uzun ömürlü bir dinleme ihtiyacını karşılamaktan da gelmiş olabilir. Bu bir çalışma hipotezidir, nedensellik kanıtı değildir.

Profilin herkese açık önizlemesinde **97 public playlist** ve **1.934 profil takipçisi** görüldü. Görünür örnekler arasında “HARD TECHNO 175 BPM | Bioluminescent Deep Sea Abyss Industrial”, “Chill Evening Yoga + Meditation | Wind Down Relaxing Stretch”, “Warsaw Dark Dub Techno Set”, “Wasteland Drive — Post-Industrial Dark Techno Mix” ve “AFRO HOUSE SUNSET MIX 2026” bulunuyor. Bunlar tür + mekân/atmosfer veya kullanım amacıyla adlandırma yaklaşımını gösteriyor. [2]

İnceleme, profil önizlemesindeki başlıklar ve başarılı listeyle sınırlıdır; 97 listenin tamamı tek tek analiz edilmedi. Diğer listelerin yaşları ve kaynak videoları bilinmediğinden düşük görünen sayaçları “başarısız” veya tür farkını performans nedeni saymıyoruz. Yeni önerilerde kullanıcının mevcut listeleriyle aynı ihtiyaca tekrar hizmet edip etmediği kontrol edilecek.

## 3. İki ayrı fırsat arayacağız

**Sete özgü erken fırsat:** Yeni bir videonun ayırt edici DJ/seri/mekân başlığı ilgi görüyor ama aynı seti karşılayan Spotify listesi görünmüyor. Burada avantaj erken fark etmek ve doğru arama niyetini yakalamak. Video eskirse fırsatın zamanlaması zayıflayabilir.

**Uzun ömürlü tema fırsatı:** Yeni set, daha genel ama yeterince belirgin bir dinleme ihtiyacını görünür kılıyor. Dinleyici videonun tam adı yerine atmosferi veya bağlamı arayabilir. Başarılı Rooftop örneği bu ikinci yolun da test edilmeye değer olduğunu düşündürüyor. Bu yaklaşım YouTube set keşfinin yerine geçmeyecek; onun içinden çıkan ayrı bir öneri türü olacak.

Örneğin `rooftop lounge` bir bağlamdır, `house music` ise çok geniş bir türdür. Dar olmak tek başına iyi değildir: hiç aranmayan tuhaf bir başlıkta rakip az olabilir. Aradığımız şey **anlaşılır ve hatırlanabilir ihtiyaç + ilgi kanıtı + zayıf karşılık** birlikteliği.

İlk pilotta iki fırsat tipi ayrı etiketlenecek. Hangisinin daha iyi çalıştığını geçmiş tek bir başarılı listeye bakarak peşinen seçmeyeceğiz.

## 4. YouTube keşfi

Keşif iki kanaldan çalışır: bilinen uygun kanalların son yüklemeleri ve yeni kanallar için tür/bağlam tabanlı aramalar. Kanalın `uploads` playlisti, son yüklemelerde arama indeksinin gecikmesine bağımlılığı azaltır. `search.list` tarih, video türü, sıralama ve süre filtreleri sağlar; yalnızca arama sonucu kullanmak bütün yeni yüklemeleri gördüğümüz anlamına gelmez. [3] [4]

Başlangıç tarih penceresi önerisi son **2–30 gün**. İlk 48 saatteki videolar “erken izleme”, sonraki günler “inceleme” olabilir. Bir yıldan eski milyon izlenen içerik ana keşif dışında kalır. Fakat yaş tek başına ret nedeni olmaz; hâlâ karşılanmamış belirgin bir ihtiyaç varsa kullanıcı elle değerlendirebilir.

Uzun set/mix içerikleri ana kapsamdır. API’nin `long` filtresi 20 dakikadan uzun videoları seçer. Tek şarkı klipleri, Shorts, tekrar yüklemeler ve 24/7 radyo yayınları başlangıçta dışarıda tutulur. Türler arasında terminoloji farklıdır: techno/house için `DJ set`, `live set`, `mix`; triphop/downtempo için `session`, `mix`, `listening session`; R&B/trap için `DJ mix`, `session` gibi ifadeler denenebilir. Bunlar test edilecek sorgu aileleridir, çalıştığı kanıtlanmış adaylar değildir.

İlk gözlemde video URL’si, yayın zamanı, kanal, süre ve ham kamuya açık sayaçlar kaydedilir. `videos.list`, `viewCount`, `likeCount`, `commentCount` gibi alanları sağlar. Seçilen adaylar sonraki gözlemlerde yeniden okunur; eksik veri sıfır diye yazılmaz. [5]

Yeni video + yüksek toplam izlenme yeterli değildir. İnsan incelemesinde bunun kanalın beklenen ilgisi mi, dikkat çekici yeni bir içerik mi, yeniden yükleme mi veya başka tanıtımla açıklanabilir bir artış mı olduğu düşünülür. Güvenilir tarihli gözlem yoksa “son 24 saatte büyüdü” ifadesi kullanılmaz.

## 5. Talep var mı?

YouTube izlenmesi, Spotify playlist arama hacmi değildir. Spotify’dan belirli bir playlist sorgusu için güvenilir arama hacmi aldığımızı varsaymayacağız. Talebi doğrudan ölçemediğimiz yerde **talep sinyali** ve **güven seviyesi** sunacağız.

İlk işaret, videonun yakın dönem kamuya açık ilgisidir. İkinci işaret, dinleyicinin hatırlayıp Spotify’da yazabileceği belirgin bir isim veya kullanım bağlamıdır. Üçüncü işaret, varsa açıklama/yorumlarda tracklist, Spotify karşılığı veya benzer dinleme ihtiyacı isteyen insanların görünür ifadeleridir. Böyle bir yorum görülmediyse uydurulmaz; görülmemesi de tek başına talep yok demek değildir.

Tema fırsatında farklı bağımsız videolarda aynı dinleme bağlamının görünmesi hipotezi güçlendirebilir. Tekrarlanan kanallar veya aynı içeriğin kopyaları bağımsız kanıt gibi sayılmaz. Spotify’da tema için sonuç bulunması da yalnızca kavramın kullanıldığını gösterir; sorgu hacmini kanıtlamaz.

Talep değerlendirmesi “destekleyici kanıt var”, “makul ama zayıf hipotez” veya “kanıt yetersiz” şeklinde anlatılır. Milyon izlenen her set gold mine değildir; düşük rekabetli her başlık da talep değildir.

## 6. Rekabeti nasıl kontrol edeceğiz?

Her aday için birkaç gerçekçi İngilizce sorgu seçilir: tam anlamlı başlık, DJ + seri/mekân ve ayırt edici tema + tür. İnsanların yazmayacağı çözünürlük ve tanıtım ibareleri ayıklanır. Aşırı uzun başlığın tamamına birebir arama yapıp sonuç bulamamak “boş pazar” sayılmaz.

Kontrolde üç rakip türü ayrılır: aynı seti karşılayan liste, aynı dinleme ihtiyacına güçlü alternatif sunan liste ve yalnızca kelimeleri benzeyen ama farklı içerik olan liste. DJ/kanalın kendi Spotify playlisti varsa açıkça gösterilir. Kullanıcının mevcut listesi zaten ihtiyacı karşılıyorsa yeni liste açmak yerine mevcut listeyi koruma veya farklılaştırma seçeneği önerilir.

**Manuel Spotify aramasında zorunlu akış:** Spotify arama alanına gerçekçi bir sorgu yazılır; arama sonuçlarının yüklenmesi beklenir; sonra sonuç kategorilerinden `Playlists` sekmesine tıklanır. Yalnız bu filtre görünümündeki playlist kartları rekabet için değerlendirilir; varsayılan `All` görünümünden tek başına sonuç çıkarılmaz. Doğrudan `/playlists` URL'si, web indeksi veya snippet tek başına UI kontrolünün yerine geçmez. Görünür playlistin başlığı yanında sahibi, açıklaması ve gerekiyorsa parça içeriği açılarak aynı set olup olmadığı ayırt edilir. Spotify tarafından oluşturulan `Radio`, `Mix` ve `This Is` listeleri, kullanıcı kürasyonlu aynı-set listeleriyle karıştırılmaz. Her arama için kullanılan sorgu, `Playlists` sekmesinin gerçekten tıklandığı, tarih, erişim/market bağlamı ve gözlenen kartlar kaydedilir. Sekme veya kartlar yüklenmezse rekabet sonucu `unknown` kalır.

Arama, sınırlı ve kullanıcı tetiklemeli bir API sorgusu veya sandbox’taki herkese açık Spotify arayüzünde manuel inceleme olarak yapılabilir. Güncel API belgelerinde arama üst sayfa boyutu 10; bu sonuç kümesi bütün rakiplerin envanteri değildir. Başka kullanıcıların playlist içeriği API’den tam erişilebilir olmayabilir. [6] [7]

Her sonuçta sorgu, kontrol tarihi ve erişim bağlamı belirtilir. Oturum açılmamış bulut tarayıcısı, kullanıcının hesabıyla aynı kişiselleştirmeyi ve ülke bağlamını vermeyebilir. “Global İngilizce kitlede kesin ilk 5” gibi bir sonuç çıkarılmaz.

Karar dili: “güçlü doğrudan alternatif bulundu”, “rekabet belirsiz” veya “kontrol edilen sorgularda güçlü doğrudan alternatif görülmedi”. Son ifade rekabetin sıfır olduğunu veya üst sıralara çıkılacağını garanti etmez. Geniş Spotify scraping’i, tüm playlistleri indeksleme ve sürekli arama sırası takibi planlanmıyor. Spotify’ın genel arama açıklaması da playlist aramasının tam formülünü vermiyor. [8] [11]

## 7. Hangi aday önerilecek?

Adayı önermek için şu koşullar birlikte değerlendirilir: hedef tür/kitleye uygunluk, yeni set veya anlamlı erken fırsat, anlaşılır arama niyeti, destekleyici talep işareti, güçlü doğrudan alternatif bulunmaması ya da iyi bir farklılaşma gerekçesi ve playlisti kullanıcının makul çabayla hazırlayabilmesi.

Parça çıkarımı bu sürümde yapılmayacak. Yalnızca açıklamada tracklist bulunup bulunmadığı, bir resmi playlist bağlantısı olup olmadığı veya hazırlamanın belirsiz olacağı not edilir. “Tracklist mevcut” ile “bütün parçalar Spotify’da doğrulandı” ayrı şeylerdir.

İyi adayın neden iyi olduğu bir paragrafta açıklanabilmeli. Sistem üç karar sunar: **incelemeye değer**, **izlemeye al** ve **ele**. “Gold mine adayı” fırsat etiketi olabilir; kesin büyüme veya gelir vaadi değildir. Sayısal tek puan yerine kanıt ve belirsizlik görünür tutulur.

Haftalık hedef yaklaşık 5 seçim. Yeterince güçlü aday bulunmazsa liste sayısı düşer. Zayıf fikirler yalnızca kotayı doldurmak için önerilmez. Kullanıcı, aynı tür veya ihtiyaca çok yakın öneriler arasından seçim yapar; tür dağılımı ilk pilotta keşfe açık bırakılır.

## 8. Öneri kartının içeriği

Her kartta kaynak video ve kanal bağlantısı, yayın tarihi, ilk/son gözlem zamanı ve görülen ham sayaçlar bulunur. Bunun yanında fırsat tipi, hedef tür, önerilen İngilizce playlist adı ve alternatif ad yer alır. Bunlar YouTube’ın resmi metrikleri veya Spotify onaylı isimler diye sunulmaz.

Kart ayrıca şu soruları yanıtlar: Dinleyici Spotify’da ne yazabilir? Talep düşündüren somut işaret nedir? Hangi sorgular kontrol edildi? Hangi doğrudan rakipler görüldü? Kullanıcının mevcut listeleriyle çakışıyor mu? Tracklist için görünür başlangıç noktası var mı? Karar neden “incele”, “izle” veya “ele”? Hangi bilgi eksik?

Kanıt bulunamadığında kart boşluğu dürüstçe gösterir. Tahmini arama hacmi, uydurma 24 saatlik büyüme, doğrulanmamış rakip takipçi sayısı veya bütün parçalara erişilmiş izlenimi eklenmez.

Kartların açıklaması kullanıcıya Türkçe sunulabilir; önerilen playlist adları ve Spotify sorguları İngilizce olur. Böylece karar vermek kolaylaşırken hedef kitle korunur.

## 9. Platform erişimini nasıl sınırlandıracağız?

YouTube ham sayaçlarından otomatik büyüme hızı, yaş-normalize oran veya kanal puanı üretmek türetilmiş metriktir. Güncel ek politika yolu belirli analitik metriklere şartlı izin veriyor; Playlister’ın somut kullanımı kendiliğinden izinli sayılmaz. Uygunluk doğrulanana kadar ham gözlemler ve insan incelemesi kullanılır. YouTube ve Spotify verileri tek birleşik fırsat skoruna katılmaz. [9] [10]

Spotify politika ve erişim kısıtları da geliştirmenin başında kontrol edilir. Premium sahibi olmak tek başına Web API izni sağlamaz. Keşif amaçlı dar arama akışı, otomatik hesap yazması olmayan bu kapsam ve ticari amaç birlikte değerlendirilir. API erişimi yoksa otomatik tarama varmış gibi davranılmaz; sınırlı manuel araştırma desteğiyle pilot yapılabilir. [9] [11]

Bu sürüm YouTube sesini indirmez, ses tanıma yapmaz, platformları birlikte oynatmaz ve Spotify metadata’sını varsayılan olarak LLM’e göndermez. Submission ve ödeme konularının kapsamdan çıkarılması, kullanıcının bu konuda verdiği açıklamayla uyumludur; bu plan mevcut submission faaliyetlerine bir uyum onayı vermeye çalışmaz.

## 10. Teknik mimari

İlk ürün tek küratöre yöneliktir. Kaynaklar, keşif, gözlemler, insan incelemesi ve öneri kayıtları ayrı mantıksal bileşenlerdir. İlk araştırma prototipi sandbox’ta yürütülebilir. Kullanıcıya kalıcı bir panel ve periyodik tarama gerekirse uygun yönetilen uygulama/host ve uygulamaya ait scheduler seçilir. Bu aşamada platform veya ücretli barındırma satın alma kararı verilmedi.

Gereken temel kayıtlar: kaynak kanal/sorgu, video kimliği ve güncel metadata, zaman damgalı ham gözlem, kullanıcı karar/gerekçesi, sorgu kontrol notu, önerilen ad ve kullanıcının seçip seçmediği. Kaynak verisi ile kullanıcı yorumu ayrılır. Aynı video veya aynı ihtiyacı tekrar tekrar önermeyi önlemek için kimlik ve insan denetimli benzerlik kontrolü bulunur.

Yetkisiz/kamuya açık YouTube API verisi gerekli ve sınırlı tutulur; 30 günlük silme/yenileme kuralları uygulanır. Eski gözlem yeni zaman damgası yazarak yenilenmiş gibi gösterilmez. Onaylı ek politika altında istatistikler için farklı saklama yolu olabilir; uygunluk olmadan uzun tarihçe biriktirme planı yapılmaz. [9] [10]

API anahtarları ve tokenlar repoya konulmaz. Spotify yazma scope’ları istenmez. Manus oturum bağlantılarının bağımsız ürün sunucusuna kendiliğinden geçtiği varsayılmaz. Hata halinde eksik veri “rekabet yok” veya “sıfır izlenme” sayılmaz; tekrar deneme sınırı ve gözlem zamanı görünür olur.

Başlangıç sıklığı önerisi kaynak kanalları günde birkaç kez, yeni kanal keşfini günde bir kez kontrol etmek; yalnızca seçilen adayları daha sık yeniden okumaktır. Gerçek API kotası ve maliyet doğrulanmadan bu sıklık taahhüt edilmez. Güncel YouTube kota belgeleri arama için ayrı günlük varsayılan çağrı sınırları gösteriyor; eski maliyet varsayımları kullanılmayacak. [12]

## 11. Pilot ve öğrenme döngüsü

Öneri formatı küçük bir manuel pilotla test edildi. 4 Kasım 2026’da dokuz farklı video incelendi; Spotify kontrol yöntemi kullanıcı geri bildirimiyle netleştirildikten sonra TONI BA, DJ Luane ve Brandan Duke sorguları görünür `Playlists` sekmesi seçilerek ayrıca tekrar kontrol edildi. Güncel pilot kararı ve erişim sınırlamaları [pilot raporunda](../reports/pilot-2026-11-04/PILOT_ONERILERI.md) bulunur. Bu tek tur haftalık üretim veya başarı kanıtı değildir. Sonraki denemede kullanıcıya kanıtı yeterli bir kısa liste sunulur; yaklaşık 5 seçim hedeflenebilir veya daha azı kabul edilir.

Kullanıcının geri bildirimi “seçtim / seçmedim” ve kısa gerekçeden oluşur: talep zayıf, resmi rakip var, müzik uygun değil, isim fazla genel, mevcut listeme benziyor, hazırlaması zor veya zamanlama kaçtı. Bunlar ilk kuralların iyileştirilmesinde kullanılabilir; tek başarılı örnekten öğrenilmiş model veya doğrulanmış genre ağırlıkları varmış gibi davranılmaz.

İlk başarı ölçütleri, önerilerin karar vermeye yetecek kanıt taşıması, araştırma süresinin azalması, kullanıcının seçtiği adaylar ve tekrar/yanlış rakip eşleştirme sayısıdır. Spotify’ın güncel API playlist şemalarında stream veya takipçi alanı bulunmadığından otomatik büyüme dashboard’u vaat edilmez. Kullanıcı kendi hesabında erişebildiği sayıları uygun koşullarda manuel gözlemleyebilir. [6] [7]

Büyüme haftalık üretim hızından daha uzun sürede değerlendirilir. Rooftop listesi yıllar içinde büyüdüğü için pilotun kısa sürede aynı sonuca ulaşması beklenmez. Takipçi artışının yalnızca Spotify aramasından geldiği de kanıtlanamaz; dış paylaşım, mevcut profil kitlesi ve başka trafik etkili olabilir.

## 12. Geliştirme sırası

**Aşama 1 — araştırma prototipi:** Hedef türler için başlangıç kanal/sorgu seti, ham gözlem ve öneri kartı. Spotify kontrolü sınırlı manuel araştırma olabilir. Çıkış: kullanıcıya gerçekten karar verdirebilen aday örnekleri.

**Aşama 2 — tekrar kullanılabilir radar:** Kaynak ve aday kayıtları, yeni/izle/incele/ele/seçildi durumları, kaynak-zaman etiketleri ve mevcut listeyle çakışma notu. Çıkış: aynı fikri tekrar önermeyen ve kullanıcı geri bildirimini tutan çalışma alanı.

**Aşama 3 — uygunluk doğrulanınca periyodik çalışma:** Desteklenen API erişimi, kota/hata yönetimi, veri silme/yenileme ve kalıcı scheduler. Çıkış: sohbet açık olmadan güncel adayları toplayabilen dar kapsamlı sistem.

**Aşama 4 — yalnız ihtiyaç ve izin varsa geliştirme:** YouTube-only analitik göstergeler, yeni kaynaklar ve daha iyi öneri açıklamaları. Otomatik playlist oluşturma veya submission yönetimi bu yol haritasının taahhüdü değildir; ayrı kullanıcı talebi gerektirir.

Kısa teknik gereksinimler ve test edilebilir kabul koşulları [MVP kapsamı](MVP_KAPSAMI.md) belgesinde tutulur. Bütçe henüz verilmedi; uygulama barındırması ve ücretli veri/model hizmetleri kullanmadan önce maliyet seçimi netleştirilecek. Manuel ilk aday denemesi için kullanıcıdan masaüstü cihazı veya Spotify yazma yetkisi istenmeyecek.

## References

Gözlem ve kaynak erişim tarihi: 4 Kasım 2026. Profil incelemesi oturum açılmamış sandbox tarayıcısında yapıldı; sayaçlar ve görünür içerik zamanla değişebilir.

[1]: https://open.spotify.com/playlist/76z1G3i9oZJr5eTT0rQFl5 "ROOFTOP LOUNGE - Cool Music — Kullanıcının başarılı playlisti"
[2]: https://open.spotify.com/user/97w1e30bt9avssp4gsls5i7lr "Kok0u — Spotify herkese açık profil önizlemesi"
[3]: https://developers.google.com/youtube/data/reference/rest/v3/search/list "YouTube Data API — Search list"
[4]: https://developers.google.com/youtube/data/reference/rest/v3/channels "YouTube Data API — Channels resource"
[5]: https://developers.google.com/youtube/data/reference/rest/v3/videos/list "YouTube Data API — Videos list"
[6]: https://developer.spotify.com/documentation/web-api/reference/search "Spotify Web API — Search for Item"
[7]: https://developer.spotify.com/documentation/web-api/reference/get-playlist "Spotify Web API — Get Playlist"
[8]: https://support.spotify.com/us/artists/article/spotify-search-ranking/ "Spotify search ranking"
[9]: https://developers.google.com/youtube/terms/developer-policies "YouTube API Services — Developer Policies"
[10]: https://developers.google.com/youtube/terms/derived-metrics-policy "Additional policies for derived metrics and data storage"
[11]: https://developer.spotify.com/policy "Spotify Developer Policy"
[12]: https://developers.google.com/youtube/data/determine_quota_cost "YouTube Data API — Quota Calculator"
