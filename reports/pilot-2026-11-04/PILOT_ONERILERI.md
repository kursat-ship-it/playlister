# Playlister — İlk gerçek aday pilotu

4 Kasım 2026 · Manus AI

**Kapsam uyarısı (kullanıcının 4 Kasım 11:50 geri bildirimi):** Bu ilk pilot DJ/set başlığına ve aynı set için Spotify playlisti aramaya fazla dar odaklandı. İnsanların yazabileceği daha geniş ama anlamlı tema + tür/kullanım query’lerinin talebi ve playlist rekabeti birlikte test edilmedi. Bu nedenle aşağıdaki TONI BA ve DJ Luane adları güncel hedefe göre onaylı playlist önerileri değildir; broad/medium-tail search intent ayrıca incelenmelidir. Brandan Duke için aynı sete bağlı kullanıcı playlisti görülmüştür; düşük rekabetli fırsat olarak ele alınmamalıdır. Dokuz videoluk pilotun hataları ve yeni iş akışı [`retrospektifte`](../../docs/archive/RETROSPEKTIF_2026-11-04.md) ve [`araştırma playbook’unda`](../../docs/RESEARCH_PLAYBOOK.md) belgelenmiştir.

## Tarihsel set-led pilot adayları — güncel geniş arama hedefi doğrulanmamıştır

### 1. TONI BA — Set-led pilot örneği; theme query doğrulanmadı

**Kaynak video:** [TONI BA | Techno DJ Set | SECTION. | October 2026](https://www.youtube.com/watch?v=JtI-kxSZs7k).

Video 17 Ekim 2026’da yayımlanmış. 4 Kasım sabahı Türkiye saatiyle 11:06–11:11 arasında yapılan gözlemde **25.898 görüntülenme ve 549 beğeni** görüldü; süre **1:04:34**. Bu, yeni bir set için dikkate değer YouTube ilgisi. Spotify’da aynı miktarda talep olduğunu veya görüntülenmenin hızlanacağını göstermez. [1]

Önerilen İngilizce playlist adı: **`TONI BA | Techno DJ Set | SECTION. | October 2026`**. Daha kısa alternatif: `TONI BA — SECTION. Techno Set, October 2026`. DJ ve seri adını korumak önemli: videoyu gören kişinin Spotify’da hatırlayıp araması beklenen kimlik bunlar. Videoda olmayan “Berlin Hypnosis” gibi yeni bir isimle bu avantajı kaybetmeyelim.

### Spotify kontrolü ne gösterdi?

Son kontrolde Spotify’ın playlist filtresiyle `TONI BA SECTION`, `TONI BA Techno` ve `TONI BA` sorguları açıldı. Gözlenen sonuçlarda **aynı DJ + SECTION. + bu seti karşılayan doğrudan playlist teyit edilmedi**. Görülen yakın kelime eşleşmeleri farklı içeriklere aitti; örneğin “Tonis Banger (No Techno)” pop/rock ağırlıklıydı, diğer incelenen genel techno listesi de TONI BA/SECTION. seti değildi. [2] [3] [4] [5] [6]

Bu, kontrol edilen dar kapsamda düşük doğrudan rekabet işaretidir; “Spotify’da hiçbir rakip yok” sonucu değildir. Aramalar oturum açılmamış bulut tarayıcısında yapıldı, bütün katalog taranmadı ve kişiselleştirme/ülke bağlamı kullanıcının hesabından farklı olabilir. Başka SECTION. YouTube setlerinin varlığı Spotify’da aynı sete ait playlist bulunduğu anlamına gelmez.

### Hazırlama açısından durum

Setlist.ID’de bu videoya bağlı **21 tanımlanmış parça** kaydı bulundu. Bu, listeyi hazırlamak için somut bir başlangıç sağlar. Kayıt üçüncü taraf kaynağıdır; bütün parçaların doğru remix/sürümle Spotify’da bulunacağını veya tüm setin eksiksiz çözüldüğünü garanti etmez. [7]

Bilinen “HARD TECHNO”, “Warsaw Dark Dub Techno” ve “Wasteland Drive” listelerinle tür yakınlığı var. Fakat TONI BA/SECTION. arama niyeti daha özel. Profilindeki bütün listeleri incelemediğimiz için aynı seti zaten listelemediğinden son kez emin olmalısın.

**Tarihsel pilot kararı (11:50 kapsam düzeltmesinden önce):** Bu set o turdaki en iyi set-led inceleme adayı olarak işaretlenmişti. Bu karar, DJ’den bağımsız broad/medium-tail theme query talebini ve rekabetini doğrulamaz. Yeni hedef için ayrı sorgu araştırması yapılmadan playlist adı onaylı sayılmaz.

### 2. DJ Luane — Tarihsel set-led örnek; geniş query doğrulanmadı

**Kaynak video:** [Best tech and bass house October 2026 by DJ Luane](https://www.youtube.com/watch?v=o2eVMxbAhrM).

Video 18 Ekim 2026’da yayımlanmış. Aynı sabahki gözlemde **11.710 görüntülenme, 56 beğeni ve 27 yorum**, ayrıca **1:00:00** video süresi görüldü. 1001Tracklists’te aynı sete bağlı **27 giriş** var. Parça kaynağının oynatıcısı süreyi 1:00:01 gösteriyor; raporda YouTube’un 1:00:00 değeri korunuyor. [8] [9]

İlk pilotta düşünülmüş set-led İngilizce ad **`DJ Luane — Tech & Bass House | October 2026`** idi. Bu isim DJ/tür/ay kimliğini korur ama arama niyetini büyük ölçüde bu DJ’i veya seti bilenlere bırakır; bu nedenle yeni broad/medium-tail hedef için onaylı başlık değildir.

### Rekabet neden hâlâ koşullu?

Önceki turdaki dar exact-title ve DJ + tür kontrolleri tümüyle UI tıklamasıyla doğrulanmamıştı. O turda `DJ Luane` ve `DJ Luane October` sayfalarının kart göstermemesi erişim/yükleme belirsizliğiydi, sıfır sonuç kanıtı değildi. Sonraki manual UI tekrarında temel `DJ Luane` query’si kart üretti; tam `DJ Luane October` query’si bu prosedürle tekrar çalıştırılmış değil. `bass house October 2026` ayrı playlist query’si olarak görünür sonuç verdi. [10] [11] [12] [13] [14] [29]

UI tekrar kontrolünde `DJ Luane` → `Playlists` araması `This Is DJ Luane`, `DJ Luane Mix` ve `DJ Luane Radio` gibi Spotify-created kartlar da gösterdi; bunlar kullanıcı tarafından oluşturulmuş Ekim-set kopyası değildir. Görünen kartlarda October 2026 setinin aynısı yoktu, ancak geniş theme query’leri bu eski pilotta sınanmadı. Daha geniş `Bass House 2026` gibi playlistler tür komşusu olabilir; eski rapordaki save sayısı query hacmi değildir. [16] [29]

**Tarihsel pilot kararı:** Önceki turda koşullu inceleme adayıydı. Güncel ürün hedefinde broad/medium-tail araması ayrıca doğrulanmadı; şu an kullanıcıya playlist açma önerisi değildir.

## Neden diğerlerini ilk önerilere almadım?

**Brandan Duke / PLAYGRND:** 15 Ekim tarihli video için önceki birincil gözlem 219.599 görüntülenme gösterdi; tekrar tarayıcı görünümü yaklaşık 254 bin gösterdi, fakat bu farklı gözlemlerden güvenilir büyüme hızı çıkarmıyoruz. Daha önemlisi, Spotify’da **“PARTY ANTHEMS : BRANDAN DUKE PLYGRND”** adlı kullanıcı listesi bulundu. Açıklaması aynı 15 Ekim Brandan Duke setini izlediğini belirtiyor. Bu doğrudan alternatif nedeniyle videoyu “erken yakalanmış boşluk” olarak önermiyorum. Rakibin gücünü ölçmedik; elenmesi bu pilotun düşük rekabet tercihine dayanıyor. [17] [18]

**Cheriii / SECTION.:** 26 Ekim tarihli, 56:21 uzunluğunda set için 3.105 görüntülenme görüldü. İlk turda `Cheriii`, `SECTION Cheriii` ve `Cheriii Homo Erotic` native aramalarında aynı set playlisti görünmedi. Tarih ve ayırt edici kimlik iyi, fakat talep işareti ana adaydan daha mütevazı; **izleme listesine alıyorum**. YouTube’un “Music 8 songs” paneli yalnızca bazı müzik atıflarını gösterir, tam tracklist bulunduğu anlamına gelmez. [19] [20] [21] [22]

**Jacksy / Meltdown:** 724 görüntülenme ve bilinmeyen tracklist, şu aşamada güçlü talep gerekçesi değil. **İzle**, ama sırf iki sorguda aynı set görünmedi diye yeni playlist önermiyorum. [23]

**Dj Molteni ve Jimi Falconer:** Sırasıyla 267 ve 48 görüntülenme, bu pilotta öncelik vermeye yetecek ilgi kanıtı değil. **Şimdilik ele.** Jay Bling’de 4.561 görüntülenme olsa da süre ve Spotify doğrudan rekabet kontrolü belirsiz; **beklet**. Tohrchu ise kesin tarih ve tür uyumu açısından pilotun önceliklerini karşılamadı. Bu gözlemler adayların asla büyümeyeceği anlamına gelmez. [24] [25] [26] [27]

Trip-hop/downtempo tarafında bu turda yeterince güçlü ve güncel aday çıkmadı. Keşifte gerçek DJ/set kimliğine ağırlık verildi; bu, kullanıcının faceless veya derleme mixleri yasakladığı anlamına gelmiyor. Sonraki turda bu türlerin farklı video adlandırmalarını kapsamak gerekir.

## Pilotun projeye etkisi

İlk tarama, öneri sisteminin beş sonucu zorla doldurmaması gerektiğini doğruladı. Bir videonun başlığının Spotify’da görünmemesi tek başına yeterli değil; ilgi kanıtı, gerçek arama niyeti ve hazırlanabilirlik de birlikte değerlendirilmelidir.

İkinci ders, isim önerisinin videonun hatırlanabilir kimliğini koruması. Sete özgü fırsatta yaratıcı ama yeni bir playlist adı, tam da yakalamaya çalıştığımız arama niyetinden uzaklaştırabilir.

Üçüncü ders, yüklenmeyen Spotify sorgusunu “rekabet yok” diye kaydetmemek. Güncel schema’da query status `completed` (Playlists görünümü yüklü, kartlar kaydedildi; boş liste olabilir) veya `access_issue`; aday düzeyindeki `query_coverage` ise `complete`, `partial` ya da `unknown` olur. Genel tema/genre listeleri ve aynı video/seti eşleyen doğrudan rakipler ayrı tutulur.

Bu pilotta playlist oluşturulmadı, hesapta değişiklik yapılmadı ve periyodik tarama kurulmadı. Sonuçlar 4 Kasım 2026 tarihli araştırma gözlemleridir; takipçi ve dinleyici getirisi garantisi değildir.

## References

[1]: https://www.youtube.com/watch?v=JtI-kxSZs7k "TONI BA — SECTION. October 2026 YouTube seti"
[2]: https://open.spotify.com/search/TONI%20BA%20SECTION/playlists "Spotify — TONI BA SECTION playlist araması"
[3]: https://open.spotify.com/search/TONI%20BA%20Techno/playlists "Spotify — TONI BA Techno playlist araması"
[4]: https://open.spotify.com/search/TONI%20BA/playlists "Spotify — TONI BA playlist araması"
[5]: https://open.spotify.com/playlist/1PQh2Ff8nUUDu72iayddHN "Tonis Banger — No Techno playlisti"
[6]: https://open.spotify.com/playlist/4y0jBWG5DrXlIu709Xp2m5 "Genel techno arama eşleşmesi"
[7]: https://setlist.id/tracklist/youtube/JtI-kxSZs7k "TONI BA — Setlist.ID parça kaydı"
[8]: https://www.youtube.com/watch?v=o2eVMxbAhrM "DJ Luane — Best tech and bass house October 2026"
[9]: https://www.1001tracklists.com/tracklist/22s75wq1/dj-luane-best-tech-and-bass-house-tracks-october-2026-10-18.html "DJ Luane — 18 Ekim 2026 parça kaydı"
[10]: https://open.spotify.com/search/Best%20tech%20and%20bass%20house%20October%202026 "Spotify — DJ Luane set başlığı ilk tur araması"
[11]: https://open.spotify.com/search/DJ%20Luane%20tech%20house "Spotify — DJ Luane tech house ilk tur araması"
[12]: https://open.spotify.com/search/bass%20house%20October%202026/playlists "Spotify — Bass house October 2026 playlist araması"
[13]: https://open.spotify.com/search/DJ%20Luane/playlists "Spotify — DJ Luane yüklemesi tamamlanamayan sorgu"
[14]: https://open.spotify.com/search/DJ%20Luane%20October/playlists "Spotify — DJ Luane October yüklemesi tamamlanamayan sorgu"
[15]: https://open.spotify.com/playlist/3rVKBMuXhjYl0rIEd2FaML "This Is DJ Luane playlisti"
[16]: https://open.spotify.com/playlist/6ViSThD6IjBMKBnmtzDipB "Bass House 2026 playlisti"
[17]: https://www.youtube.com/watch?v=SkGpb7CnjwQ "Brandan Duke — PLAYGRND hip-hop, R&B ve dancehall seti"
[18]: https://open.spotify.com/playlist/1ZBP4z9jOa029HNciYwKKo "PARTY ANTHEMS — Aynı Brandan Duke setine bağlı playlist"
[19]: https://www.youtube.com/watch?v=dgs6F8ffBJ8 "Cheriii — SECTION. October 2026 seti"
[20]: https://open.spotify.com/search/Cheriii "Spotify — Cheriii araması"
[21]: https://open.spotify.com/search/SECTION%20Cheriii "Spotify — SECTION Cheriii araması"
[22]: https://open.spotify.com/search/Cheriii%20Homo%20Erotic "Spotify — Cheriii Homo Erotic araması"
[23]: https://www.youtube.com/@jacksy_music "Jacksy — Resmi kanal video listesi"
[24]: https://www.youtube.com/watch?v=l1x0-6pfb58 "Dj Molteni — October 2026 Session Mix"
[25]: https://www.youtube.com/watch?v=U2moQYha1Xo "Jimi Falconer — Plethora Muzik seti"
[26]: https://www.youtube.com/watch?v=42Z5taLxYiw "Jay Bling — Clean Afrohouse ve R&B mixi"
[27]: https://www.youtube.com/watch?v=Ms7Om_mPo3o "Tohrchu — Off-Piste Trax Episode 10"


## Spotify arama yöntemi — UI tekrar kontrolü (4 Kasım 2026)

Kullanıcının düzeltmesi üzerine rekabet kontrolü arayüz akışıyla tekrar uygulandı: Spotify arama alanına sorgu yazıldı, sonuçların yüklenmesi beklendi ve görünür `Playlists` sekmesine tıklandı. Yalnız bu sekmedeki playlist kartları sayıldı. Bu not, önceki pilotta bazı sorguların filtreli URL üzerinden açılmış olabileceği ve bütün kontrollerde sekme tıklamasının kanıtlanmadığı sınırlamasını giderir; aşağıdaki üç tekrar gözlemini ise yalnız dar ve misafir oturumu kapsamı için doğrular. Aramalar kullanıcı Spotify hesabıyla yapılmadı; sayfa oturumsuz bulut tarayıcısındaydı ve arayüz `sg-en` bölge/locale bağlamı gösterdi. Bu, kullanıcının Spotify Premium hesabının kişiselleştirmesini veya İngilizce konuşan bütün pazarları temsil etmez.

- **`TONI BA SECTION` → `Playlists`:** Görünen üst playlist kartları `TONY BAKER COLLECTION`, `Got Money — Lil Wayne ft. T-Pain…`, `Toni Basil — Street Beat`, `Toni Lixx collection` ve Toni Braxton koleksiyonlarıydı. Bu görünür kartların hiçbiri TONI BA + SECTION. techno setiyle eşleşmiyor. Bu sorguda aynı set eşleşmesi görülmedi; tüm Spotify kataloğunda hiç yoktur sonucu çıkarılmaz. [28]
- **`DJ Luane` → `Playlists`:** Görünen kartlar arasında Spotify’ın `This Is DJ Luane`, `DJ Luane Mix` ve `DJ Luane Radio` listeleri; ayrıca `Home in Havaianas: Vol. 2 by DJ Luane` vardı. Bunların hiçbiri Ekim 2026 tech/bass-house setinin başlığı veya aynı-set karşılığı olarak görünmedi. Daha önce bu temel sorgu için görülen yükleme belirsizliği bu manuel kontrolde giderildi; ancak bu sonuç `DJ Luane October 2026` veya tam video başlığını da kontrol etmiş sayılmaz. Spotify tarafından oluşturulan Mix/Radio/This Is kartları bağımsız kullanıcı set kopyasıyla karıştırılmamalıdır. [29]
- **`BRANDAN DUKE PLAYGRND` → `Playlists`:** İlk sonuç `PARTY ANTHEMS : BRANDAN DUKE PLYGRND` adlı, Sydney Gael sahibindeki kullanıcı playlistiydi. Önceki playlist sayfası incelemesinde açıklamanın 15 Ekim 2026 PLAYGRND Brandan Duke setini izlediği görülmüştü; bu nedenle aynı-set doğrudan rakip sonucu teyit edildi. Aynı sonuç kümesindeki `HIP-HOP, POP, DANCEHALL ... | PLAYGRND SERIES | BRANDAN DUKE` ise farklı içerik/başlıkta ayrı bir playlist; aynı sete ait olduğuna dair kanıt yok ve doğrudan rakip sayılmamalı. [30] [18]

Bu tekrar, **DJ Luane'nin temel aramasındaki** erişim belirsizliğini daraltıyor, TONI BA için bir gerçek playlist sekmesi sonucu sağlıyor ve Brandan Duke doğrudan rakip gözlemini aynı UI prosedürüyle doğruluyor. Eski rapordaki bütün sorgular baştan tıklamalı yöntemle yeniden yürütülmüş değildir; doğrudan kontrol edilmeyen exact başlık/tür sorguları ve tam katalog hâlâ belirsizdir. Bundan sonraki MVP ve pilotlarda her rekabet sorgusu için sırayla **arama alanına sorguyu gir → sonuçları yükle → `Playlists` sekmesine tıkla → görünen kartları kaydet → exact/semantik/uyuşmayan ve Spotify üretimi/user playlisti ayrımını yap** adımları zorunlu uygulanacaktır. Sonuçlar yüklenip Playlists sekmesi açılmış ama görünür playlist kartı yoksa query `completed` ve `visible_results=[]` olur; sonuç/sekme yüklenemediyse `access_issue` olur. İkisi de tüm katalogda “rekabet yok” anlamına gelmez.

[28]: https://open.spotify.com/search/TONI%20BA%20SECTION/playlists "Spotify UI — TONI BA SECTION, Playlists filtresi"
[29]: https://open.spotify.com/search/DJ%20Luane/playlists "Spotify UI — DJ Luane, Playlists filtresi"
[30]: https://open.spotify.com/search/BRANDAN%20DUKE%20PLAYGRND/playlists "Spotify UI — BRANDAN DUKE PLAYGRND, Playlists filtresi"
