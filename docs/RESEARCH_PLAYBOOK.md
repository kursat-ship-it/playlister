# Araştırma playbook’u — aranabilir niyet ve Spotify rekabeti

Bu rehber bir keşif oturumu veya aday bazlı manuel pilot içindir. Her araştırmacı aynı adımları, belirsizliği gizlemeden uygular. Kullanıcı tercihleri için önce [`DECISIONS.md`](DECISIONS.md), 4 Kasım pilot hataları gerekirse [`archive/RETROSPEKTIF_2026-11-04.md`](archive/RETROSPEKTIF_2026-11-04.md) içindedir.

## 1. Adayı DJ isminden değil dinleme ihtiyacından kur

YouTube seti videoyu keşfetmeye yarar; Spotify’da hedeflenen isim sadece video adının tekrarı olmak zorunda değildir. Önce şu cümleyi tamamla: **“Dinleyici bu playlisti hangi durumda, hangi mood veya müzik türü için arar?”** Yanıt videonun açıklaması, müziği, serisi veya kullanıcı referansıyla desteklenmiyorsa bu yalnız hipotezdir.

Her adayda fırsat tipini seç:

- **Theme-led (varsayılan öncelik):** Anlaşılır, daha geniş dinleme niyeti; ör. atmosfer/kullanım + tür. DJ adı liste isminde ikincil olabilir veya hiç olmayabilir. Kullanıcıdaki `ROOFTOP LOUNGE - Cool Music` örneği, bir bağlamı daha genel bir ifadeyle bir araya getirmenin test edilebilirliğini gösterir; başarı formülü kanıtı değildir.
- **Set-led (ikincil):** Belirli DJ/seri/setin arandığı dar karşılık. Yalnızca belirli setin kendisi için anlamlı arama veya keşif sinyali varsa kullan; yalnız “Spotify’da bu exact başlık görünmedi” diye talep var sayma.

## 2. Query niyetini üç genişlikte tasarla

Spotify’dan arama hacmi alınmadığı için bir sorgunun volume’u doğrudan ölçülmez. Her aday için küçük ve gerçekçi bir sorgu paketi hazırla; kelime varyantlarını yapay biçimde çoğaltma.

1. **Broad baseline:** Tür/temel ihtiyaç (ör. `deep house`); bunun geniş olup yüksek rekabet gösterebileceğini test et.
2. **Medium-tail — ana hedef:** İhtiyaç + ortam/mood/kullanım + türün doğal bir birleşimi (ör. `sunset deep house`, `late night trip hop`, `chill R&B background`). İfade, gerçekten yazılabilir görünmeli ve videonun/tema kanıtının dışına çıkmamalı.
3. **Adjacent medium-tail:** İkinci yakın ama farklı kullanım veya tür ifadesi; ilk sözcüğün eşanlamlısını ekleyip yeni kanıt varmış gibi sayma.
4. **Source identity:** DJ + seri/venue veya anlamlı set kancası; bu dar exact/source rakibini kontrol eder, broad demand yerine geçmez.
5. **Exact title:** Yalnız set-led doğrulama için. Tam video başlığında sonuç çıkmaması broad arama boşluğu veya talep değildir.

Her query için `intent_tier` (`broad`, `medium_tail`, `source_identity`, `exact`), neden doğal olduğu ve talep dayanağını kaydet. **Ana playlist adı medium-tail ihtiyacını ilk bakışta anlatmalı**; DJ/ay/tarih eklenmesi isim sadece hayran aramasına dönüşmemeli. Kaynakta olmayan marka, seri, mekân veya “viral/2026 best” iddiası uydurma.

## 3. Potansiyel arama talebini dürüstçe değerlendir

Spotify query search volume, playlist search rank percentile, stream veya dönüşüm verisi uydurma. Talep bulgularını üç düzeyden biriyle anlat: `destekleyici sinyal`, `makul ama zayıf hipotez`, `kanıt yetersiz`.

Destekleyici proxy örnekleri (her biri platformu/kapsamı/tarihiyle kaydedilir):

- Video başlığı/açıklaması veya birden fazla bağımsız içerikte tekrar eden anlaşılır mood/ortam/use-case ifadesi.
- YouTube’daki ham, yakın dönem ilgi (views/likes/comments) — **YouTube ilgisi** olarak, Spotify talebi değil.
- Dinleyici yorumlarında tracklist, Spotify karşılığı veya benzer bir dinleme ihtiyacı isteme; yoksa uydurma.
- Kullanıcı playlist geçmişi veya kullanıcı tarafından verilen bir başarı örneği — ilham/hipotez; tek başına keyword volume/ranking nedenini kanıtlamaz.
- İzinli olduğunda zaman ve coğrafyası belli harici arama eğilimi; bu da Spotify’a özel query volume değildir ve kaynağı ayrıca doğrulanmalıdır.

Rakip playlist saves takipçi kitlesinin görünür büyüklüğü için bağlam olabilir; **hedef sorgunun search volume’u** sayılmaz. Tek YouTube view snapshot’ı büyüme hızı değildir. Kaynaklar farklı sayaç verirse ikisini de, timestamp ve hangi canonical kaydı kullandığını koru.

## 4. Spotify rekabetini zorunlu UI adımıyla kontrol et

Her gerçekçi query’yi ayrı kontrol et:

1. Spotify’ın herkese açık **arama** sayfasını aç.
2. Query’yi arama kutusuna yaz ve Enter/arama işlemini yap.
3. Sonuçlar yüklenene kadar bekle; yüklenmiyorsa en fazla sınırlı yeniden deneme yap, yüklenme hatasını kaydet.
4. Sonuç türleri içinden **`Playlists`** sekmesine açıkça tıkla. `All` sayfasında görünen playlist bölümünü filtrelenmiş sonuç gibi sayma.
5. Sadece filtrede görünen kartları incele. Mümkünse hedefe en yakın birkaç kartın playlist sayfasını açıp sahibi, açıklama, tarih ve görünür içerikle ilgili kanıtı kontrol et.
6. Query, sekme tıklaması, sonuç/yükleme durumu, zaman, locale/market ve oturum durumu; kart adı/URL/sahip/açıklama özeti ile sakla. Screenshot/HTML kanıtını yalnız proje klasörüne kalıcı olarak koymaya ihtiyaç varsa kaydet; içeriği gereksiz çoğaltma.

`query_status` sözlüğünü şu şekilde kullan: `completed` = sorgu kutuya girildi, sonuçlar yüklendi, `Playlists` sekmesi tıklandı ve görünür kartlar kaydedildi (kart çıkmadıysa `visible_results=[]`); `access_issue` = sayfa/sonuç/sekme prosedürü tamamlanamadı. Query paketi için aday düzeyi `query_coverage=complete` (planlananların tümü completed), `partial` (bazıları completed, bazıları access_issue), `unknown` (hiçbiri completed) olur. Yüklü boş sonuç `completed` sayılır, ama yalnızca o query’nin görünür sonucunu açıklar; katalog yokluğu kanıtı değildir.

Doğrudan `open.spotify.com/search/<sorgu>/playlists` adresini açmak 1–4. adımlara eşdeğerdir (2026-12-07 testi: aynı adres, aynı kartlar; `DECISIONS.md`). Otomatik kontrol `discovery/spotify_search.js` ile yapılır ve her sorgu için `status` (`completed`/`suspect`/`access_issue`), zaman, locale, oturum ve kartları (Spotify'ın kendi listeleri `spotify_owned` ile ayrılmış) kaydeder. Dış web snippet’i bu kontrolün yerine geçmez. Sonuç sayfasının ülke ve oturum bağlamı kullanıcının hesabıyla aynı olmayabilir; örneğin oturumsuz sandbox locale’si kullanıcı hesabı değildir.

### Kart sınıflandırması

- `exact_same_set`: Aynı DJ/seri/olay/tarih ve parçalar/açıklama ile aynı videoyu izleyen kullanıcı playlisti.
- `theme_competitor`: Aynı aranabilir dinleme ihtiyacına güçlü ve gerçek playlist alternatifi.
- `genre_adjacent`: Aynı tür genişliğinde ama başka mood/use-case veya daha genel içerik.
- `word_match_only`: İsimde kelime benziyor, içerik ilgisiz.
- `spotify_created`: Spotify’ın `Radio`, `Mix`, `This Is`/benzeri otomatik playlisti; ayrı işaretle, kullanıcı set kopyası sayma.
- `unknown`: Sayfa açılmadı veya içerik teyit edilemedi.

**Farklı YouTube videosu aynı Spotify seti değildir.** Bir direct match için video ID, playlist açıklaması/creator, set tarihi veya tracklist’ten iki anlamlı eşleşme göstermek tercih edilir. Sadece aynı DJ/seri adı yetmez. Buna karşılık broad theme sorgusunda exact video aramaktan çok theme_competitor’lar önem kazanır.

### Rekabet karar dili

Sadece kontrol edilen, başarıyla yüklenmiş sorguların görünür sonuçlarına ilişkin yaz:

- `güçlü aynı-set playlisti görüldü`
- `tema için güçlü görünür alternatifler var`
- `kontrol edilen sorgularda güçlü görünür alternatif az`
- `unknown / erişim nedeniyle tamamlanamadı`

“Rakip yok”, “boş pazar” ve “düşük rekabet garantisi” kullanma. Az/uyuşmayan sonuç tek başına talep de kanıtlamaz.

## 5. Adayı öner / beklet / ele

**İncele** için birlikte değerlendir: (1) İngilizce insan arama niyeti anlaşılır, (2) medium-tail ifade broad kadar genel değil ama sırf DJ fandomuyla sınırlı da değil, (3) talep yönünde somut ve açıklanabilir proxy var, (4) aynı theme sorgularındaki güçlü görünür alternatifler sayfa/sahip/içerikle kontrol edildi, (5) playlist hazırlanabilirliği en azından makul ve kullanıcının mevcut listeleriyle olası overlap görünür.

- Broad phrase için çok sayıda güçlü tema rakibi varsa, rastgele uzun başlık üretme; gerçek ve kaynakla tutarlı bir mood/context/modifier dene, sonra sorguyu yeniden kontrol et.
- Rekabet az ama phrase kullanıcıya anlamsız veya talep kanıtı çok zayıfsa ele/beklet.
- DJ query sonuçlarında yalnız Spotify Radio/Mix/This Is varsa bunları doğrudan kullanıcı playlisti rekabeti diye sunma.
- Bir query yüklenmediyse `query_status=access_issue`; aday düzeyindeki `query_coverage` kurallarına göre `partial`/`unknown` olabilir. Bunu “az rekabet” kanıtı gibi kullanma. Yüklenmiş Playlists sekmesinde boş kart listesi `completed` olur ve yalnız o query’de görünür eşleşme olmadığı şeklinde raporlanır.
- Haftalık beş hedefini doldurmak için kanıt eşiklerini düşürme.

## 6. Kaydedilecek minimum alanlar

`candidate_id`, `source_url`, `published_at`, `observed_at`, `genre`, `opportunity_type`, `listening_need`, `recommended_name`, `name_rationale`, `queries[]` (query, intent tier, input/click/load status, context, timestamp), `demand_proxies[]` (metric, source, time, scope), `spotify_search_volume=unknown/not available`, `playlist_results[]` (title, url, owner, class, evidence), `competition_summary`, `tracklist_status` (`creator_provided`, `third_party`, `partial_attribution`, `unknown`), `own_playlist_overlap`, `limitations`, `verdict`, `confidence`.

`confidence` kaynak/kanıt kalitesini anlatır, başarı olasılığı değildir. İnsanların dinleme kararını sistem vermez; Spotify’da liste yalnız kullanıcı istediğinde açılır.

## 7. Kontrol listesi (yeni ajanın self-review’ı)

- Başlık yalnız DJ fanı aramasına mı dayanıyor? Evetse theme query’si bulunmadan “potansiyeli yüksek” deme.
- Her query için arama kutusu + Playlists sekmesi gerçekten kullanıldı mı?
- Başarısız yükleme ile yüklendi fakat uygun sonuç görünmedi durumları ayrı mı?
- Demand evidence, YouTube signal ve Spotify competition birbirine karışıyor mu?
- Spotify-created playlistleri user playlist sanmış olabilir misin?
- Aynı seri adıyla farklı YouTube setini direct match saymış olabilir misin?
- Result listesi tüm katalog gibi sunuluyor mu? Kaynak/snapshot/location belirtilmiş mi?
- Tracklist panelini yanlışlıkla tam liste saymış mısın?
- Kullanıcının 97 listesi tam incelenmeden overlap için `unknown` yazılmış mı?
- Çıktı playlist yaratıyor veya haftalık beşliğe zayıf aday ekliyor mu? Etmemeli.
