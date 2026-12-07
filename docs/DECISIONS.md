# Karar kaydı

Son güncelleme: 7 Aralık 2026

Bu dosya kullanıcı tarafından belirlenen tercihleri, ürün varsayımlarından ayrı tutar. Daha yeni açık kullanıcı kararı olduğunda kayıt güncellenir; tarihsel pilot bulguları bu tercihlerin yerine geçmez.

## Kullanıcının kesin tercihleri

- **Kitle ve dil:** İngilizce arama yapan geniş dinleyici kitlesi.
- **Başlangıç türleri:** trip-hop, downtempo, techno, house, R&B, trap ve çevresindeki türler.
- **Kürasyon:** sistem aday/playlist fikri önerir; müzik uygunluğuna kullanıcı dinleyerek karar verir. 7 Aralık'tan beri kullanıcı istediğinde Claude listeyi kullanıcının hesabında açıp parça ekleyebilir (aşağıda).
- **Operasyon:** haftada beş playlist kapasite hedefi; her hafta beş zayıf fikri zorla üretmek değil.
- **Rekabet kontrolü:** Spotify’da sorguyu arama alanına yaz, sonuçlar gelince **Playlists** sekmesine tıkla ve yalnız playlist sonuçlarını incele. `/search/<sorgu>/playlists` adresi bunun eşdeğeridir (7 Aralık testi, aşağıda).
- **Arama niyeti:** 4 Kasım 11:50 geri bildirimiyle, yalnız DJ veya belirli seti tanıyanların arayacağı çok dar adlar yetersiz bulundu. Tercih, daha çok kişinin arayabileceği anlaşılır playlist arama niyeti ve bunun yanında düşük **gözlemlenmiş** rekabet. Genel ama aşırı rekabetli tür sözcüğü ile anlamsız derecede dar bir ad arasında gerçek bir orta alan aranmalı. DJ/set adı yardımcı unsurdur, zorunlu ana ad değildir.
- **İş modeli bağlamı:** Kullanıcı sanatçılardan playlist submission almayı kendisi yürütür; bu MVP submission sistemi, ödeme akışı veya otomatik müzik kararı içermez.

## 10 Kasım 2026 — kullanıcının hedef tanımı

Kullanıcının kendi ifadesiyle hedef: YouTube’da **popüler olmaya başlamış veya popüler olma şansı olan** set/playlist videolarını bulmak, **aynı başlıkla** Spotify playlisti açıp bu talepten faydalanmak, arayan kişinin listeyi bulup takip etmesiyle organik takipçi kazanmak ve yeterli takipçiye ulaşınca sanatçı submission’larıyla gelir elde etmek. Kullanıcı reponun bu hedefe göre **geliştirilmesini** istedi.

Bunun getirdiği değişiklikler:

- **Kod yazmak artık kapsamda.** “Uygulama kodu yerine manuel pilot” yönlendirmesi bu talimatla değişti. `pilot/` hattı hedefin aracıdır.
- **Video düzeyinde yükseliş** birinci sınıf sinyal oldu: `pilot/rising.py` (`rising` / `breakout` / `early` / `fading`).
- **Tür kapsamı** koddaki tek türden (downtempo/trip hop) çıkarıldı: `pilot/profiles.py` ile house, techno, R&B, trap.
- O tarihte değişmeyenler: yalnız öneri; Spotify hesabında yazma yok; Spotify rekabeti elle UI akışıyla; arama hacmi uydurulmaz; scheduler yok. (Spotify'a yazma ve rekabet kontrolü yöntemi 7 Aralık'ta değişti, aşağıda.)

### Ad kuralı — “aynı başlık” ile 4 Kasım kararı (10 Kasım’da kullanıcı karar verdi)

10 Kasım ifadesi “aynı başlıkla playlist” diyor; 4 Kasım 11:50 kararı ise yalnız DJ/seti tanıyanların arayacağı dar adları yetersiz bulmuştu. İkisi şu noktada ayrışır: video başlığı bir **tema** ise (`Dark Jazz & Trip-Hop // …`) başlığın aranan kısmını almak iki kararla da uyumludur; başlık bir **DJ/set kimliği** ise (`TONI BA | SECTION. | October 2026`) birebir kopyalamak 4 Kasım kararıyla çelişir.

**Kullanıcı kararı (10 Kasım 2026, 12:03 +03:00): “Videoya göre ikisi de.”** Tema videolarında ortak ifade, tanınmış DJ setlerinde birebir başlık önerilir; hangisinin hangisi olduğuna araç karar verir. Bu, 4 Kasım kararını daraltır: dar DJ adı hâlâ varsayılan değildir, ama DJ **tanınmışsa** birebir set başlığı geçerli bir addır.

Aracın uygulaması (`pilot/radar_lib.py: naming_mode`):

- `theme`: başlık, en az iki kanalın paylaştığı bir ifade taşıyor. Ad o ifadeyle başlar.
- `exact_title`: başlık bir DJ seti (`dj set`, `live set`, `b2b`, `boiler room`, `live at` vb.) **ve** kanal tanınmış. Ad videonun birebir başlığıdır.
- `hold_unknown_set`: set, ama kanalın tanındığına dair kanıt yok ve ortak tema da taşımıyor. Ad önerilmez.

**Tek kanallı videolar (kullanıcı, 10 Kasım 2026, 12:16 +03:00):** bir başlığı yalnızca tek kanalın kullanması fikrin kötü olduğu anlamına gelmez; potansiyeli varsa ve Spotify tarafı uygunsa denenebilir. Bu yüzden “en az iki kanal” bir eleme şartı değil, kanıt gücü ayrımıdır. Araç tek kanallı videoları `single_channel_candidates` altında ayrı listeler. Listeye girme eşiği ürün varsayımıdır: video abone sayısının en az 5 katı izlenmiş veya ifade autocomplete’te geçiyor (`SOLO_MIN_RATIO`).

“Tanınmış” ölçütü bir ürün varsayımıdır, kullanıcı kararı değildir: kanal 50.000+ abone veya kanal adı YouTube/Google autocomplete’te geçiyor. Abone sayısı Spotify’da arandığının kanıtı değildir; eşik `KNOWN_SUBS` sabitiyle değiştirilebilir. Birebir başlık adaylarında da aynı setin Spotify’da playlisti olup olmadığı elle kontrol edilir (Brandan Duke örneği). Yöntem: [`ORGANIK_BUYUME.md`](ORGANIK_BUYUME.md).

## 7 Aralık 2026 — kullanıcı kararları

- **Keşif yöntemi:** tür anahtar kelimesi havuzu aynı şeyleri buluyordu; artık birincil yol `discovery/` rutini (RSS izleme listesi → kanal medyanını aşan videolar → önerilen video zinciri → ≥3 kanallı kopya kümeleri → autocomplete doğrulaması). YouTube istekleri 429 alırsa limit aşılmaya çalışılmaz; ücretsiz/izinli yedekler (Composio YouTube Data API) kullanılır. `pilot/` tür profilleri ikincil.
- **Spotify'a yazma:** kullanıcı istediğinde Claude önerilen playlistleri kullanıcının Spotify hesabında açabilir ve parça ekleyebilir (Composio Spotify, kullanıcının kendi geliştirici uygulaması). Kapak yüklemesi geliştirici modundaki uygulamaya kapalı; kapakları kullanıcı yükler. Submission ve ödeme yapılmaz; başka hesap ayarı değiştirilmez.
- **Kendi listeleriyle karşılaştırma yok:** yeni fikirler kullanıcının mevcut listeleriyle karşılaştırılmaz, "mevcut listeyi güncelle" önerisi verilmez.
- **Rekabet kontrolü yöntemi (ölçüm, kullanıcı onayı):** oturumsuz en-US arayüzde `mafia techno`, `reggae soul blues`, `enigma inspired` sorgularında arama kutusuna yazıp `Playlists`'e tıklamak tarayıcıyı `open.spotify.com/search/<sorgu>/playlists` adresine götürdü ve ilk 10 kart her üç sorguda aynı sırayla geldi. Kullanıcı "aynı işi görüyorsa kalsın" dedi; bu adres sekme tıklamasına eşdeğer kabul edilir. Sonuçlar yine yalnız o locale/oturum için görünür kartlardır.

- **Keşif testi sonrası (kullanıcı seçimi, 7 Aralık 15:02 +03:00):** yabancı göz testinin doğrudan düzeltmeleri uygulanır ve açılan listelerin save sayısı haftalık kaydedilir (`discovery/followers.js`). **Yapılmayanlar:** tür × aktivite arama ızgarası (bırakılan tür havuzuna dönüş olur) ve YouTube/Spotify "boşluk skoru" (MVP'nin birleşik skor yasağı) seçilmedi.

- **Her turda yeni tema (kullanıcı isteği, 7 Aralık ~15:37 +03:00):** rutin "az ve tanıdık" şey bulmamalı. Uygulanan: (1) izleme listesi her tur yeni kopya kümelerinin kanallarıyla kendini genişletir, açılmış/kapalı temaların ve sessiz kanalların kanalları emekliye ayrılır (`weekly.py refresh`); (2) tohum döndürme: her tur farklı bir kapı (bölge/dil, başlık kalıbı, dönem, aktivite desteleri, `seed_decks.json`) — tür kelimesi havuzu değildir. "Önerilen videolar" Data API'de olmadığı için 429 yedeği Composio ifade aramasıdır; proxy/kimlik gizleme yok. Son karar (7 Aralık 16:00 +03:00): yedek sırası önce ücretsiz yollar (watch sayfası, Composio arama), takılırsa TinyFish (≈0,05 $/tohum), o da olmazsa Apify önerilen video tarayıcısı (≈0,17 $/tohum, aylık 5 $ ücretsiz kredi).

### Gelir modeli notu

Submission’ı kullanıcı yürütür; repo bu akışı içermez. Spotify koşulları yerleşim karşılığı ödeme almayı yasaklar; izinli yol değerlendirme/geri bildirim için ödeme yapan platformlardır. Ayrıntı ve belirsizlikler `ORGANIK_BUYUME.md` içinde.

## Ürün varsayımları (kullanıcı kararı değil)

- YouTube setleri, belirli bir ortam/tür ihtiyacını keşfetmek için faydalı bir başlangıç kaynağıdır.
- `ROOFTOP LOUNGE - Cool Music`, atmosfer + daha genel dinleme ifadesini birlikte test etmeye yarayan başarılı örnektir; tek başına nedensellik, anahtar kelime hacmi veya sıra kanıtlamaz.
- Spotify’ın arama hacmi/ranking verisi mevcut değilse “searchable” hipotezi sadece gerekçeli proxy’lerle değerlendirilir. Arama hacmi ölçülmüş gibi sayı veya yüzde üretilmez.
- Yalnızca arama sonuçlarındaki görünür rakip kartları, belirtilen sorgu ve erişim bağlamı için sınırlı rekabet sinyali sağlar; tam katalog veya global İngilizce pazar iddiası değildir.

## Karar tarihi ve kapsam değişikliği

İlk 4 Kasım pilotu DJ/set-led keşfe fazla ağırlık verdi. 11:50’deki kullanıcı düzeltmesiyle bir sonraki araştırmanın esas sorusu **“Bu DJ setini kim arar?”** değil, **“Dinleyici hangi anlaşılır tür + mood/ortam/kullanım ifadesini arayabilir ve bu sorguda güçlü görünür alternatifler ne kadar?”** olarak güncellendi. Eski TONI BA ve DJ Luane isimleri bu yeni ölçütü karşılamış kabul edilmez; broad/medium-tail query’leri ayrıca test edilmeden onaylı fırsat değillerdir.
