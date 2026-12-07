# İlk pilot retrospektifi — 4 Kasım 2026

> **Arşiv (2026-12-07):** tarihsel kayıt; her turda okunmaz. Güncel kurallar `AGENTS.md` ve `docs/DECISIONS.md` içindedir.

## Özet

Dokuz farklı yakın dönem YouTube seti tarandı. Faydalı sonuç: kaynak metriklerini tarih/süre/gözlem anıyla kaydetme, exact set ile genel komşuları ayırma ihtiyacı ortaya çıktı. Ancak pilot ilk haliyle kullanıcının asıl ürün hedefini yeterince karşılamadı: aramaları DJ/set adı çevresinde fazla dar tuttu ve daha geniş, gerçek dinleme ihtiyacına yönelik query’lerin potansiyelini Spotify playlist rekabetiyle sistematik biçimde karşılaştırmadı. **TONI BA** ve **DJ Luane** eski set-led örnekleridir; bu yeni hedefe göre doğrulanmış playlist fırsatı değildir. **Brandan Duke** için aynı setle ilişkilendirilmiş bir Spotify kullanıcı playlisti bulundu; düşük rekabetli kısa listeden çıkarılmalıdır.

Bu, Spotify search volume’un pilotta ölçüldüğü veya ölçülebileceği anlamına gelmez. Spotify hacim/sıra verisi yoksa yeni süreç bunu açıkça `unknown/not available` bırakacaktır. Aşağıdaki bulgular dışarıdan bir trafik analizine değil, bu repo dosyalarındaki kendi iş akışımıza dayanır.

## Hatalar ve karşılaşılan sorunlar

### 1. Dar isim / query stratejisi — yüksek ürün etkisi

**Ne oldu:** Birçok öneri video kimliği, DJ, seri ve ay/yıl etrafında kuruldu: ör. `TONI BA | Techno DJ Set | SECTION. | October 2026`, `DJ Luane — Tech & Bass House | October 2026`, ilk taslaklardaki `Berlin Hypnosis`/`Afterdark`/`Radar` adları. Bunlar videoyu hatırlayan kişiye yarayabilir; ana keşif niyeti DJ’i bilmeyen daha geniş dinleyici kitlesini karşılamıyor. Kullanıcı 11:50’de tam bu sınırlamayı belirtti.

**Etki:** Yalnızca “exact artist/set playlisti var mı?” ölçümü, adı arayacak potansiyel dinleyici havuzunu ve theme-led fırsatı kaçırabilir. Bilinmeyen bir DJ adıyla sıfır Spotify sonucu görmek talep veya düşük rekabet kanıtı değildir.

**Düzeltme:** Tema + tür/kullanım bağlamı sorguları ana test olsun; broad baseline yanında anlaşılır medium-tail ifade seçilsin. DJ/set sorgusu exact-match kontrolü için destekleyici kalsın. Kaynakla temellenmeyen “Berlin Hypnosis”, “Afterdark”, “Radar” gibi konseptler kullanılmasın. Sonraki raporda mevcut TONI BA/Luane adları geniş talep kanıtlanana kadar onaylanmış ad olmayacak.

### 2. “Bir playlist bulma” ile arama hacmi ve pazar fırsatının karışması — yüksek ürün etkisi

**Ne oldu:** Erken aday seçiminde doğrudan aynı setin görülüp görülmemesine çok ağırlık verildi. Halbuki broad theme sorgusunun gerçek talebi ve onun karşısındaki güçlü sonuçlar ayrı test edilmeliydi. Spotify API/UI bize gerçek query search volume vermez; YouTube view sayılarını da Spotify araması gibi kullanamayız.

**Etki:** Aranmayan ama rakibi az bir ifade yanlışlıkla “gold mine”; çok rekabetli genel kelime ise büyüklük hissi nedeniyle yanlışlıkla fırsat olabilir.

**Düzeltme:** Her aday için demand proxy’leri, theme query’si ve Spotify kart rekabeti ayrı alanlarda raporla. Arama hacmini ölçtüğünü söyleme; talep için dayanak yoksa hipotez/unknown yaz. “Düşük rekabet” yalnızca belirtilen Playlists UI sorgularında görünür güçlü alternatif azlığı şeklinde, kapsamı belirtilerek kullanılmalı.

### 3. Spotify sorgu prosedürünün tutarsızlığı — yüksek veri etkisi

**Ne oldu:** İlk akışta bazı araştırmalar doğrudan Spotify filtre URL’lerini kullanmış veya `Playlists` sekmesine tıklandığını her sorguda izlenebilir biçimde kaydetmemişti. Kullanıcı arayüz adımını netleştirdi. Sonra üç sorgu gerçek UI akışıyla tekrar edildi: `TONI BA SECTION`, `DJ Luane`, `BRANDAN DUKE PLAYGRND`. Eski sorguların tamamı yeni yöntemle tekrar çalışılmış sayılmaz.

**Etki:** `All` içeriği, filtreli sonuçlar, yükleme sorunu ve gerçek “görünen playlist kartı yok” durumu karışabilir. “Sonuç yok” ifadesi denetlenemez hale gelir.

**Düzeltme:** Her query’de arama kutusuna girildi → yükleme beklendi → Playlists düğmesine tıklandı → görünen kartlar kaydedildi. Query status `completed` (görünür kart listesi boş olabilir) veya `access_issue`; aday `query_coverage` ise `complete`, `partial` veya `unknown` olur. Doğrudan URL veya `All` görünümü bu işlem yerine sayılmaz. Bu alanlar `MVP_KAPSAMI.md`, `AGENTS.md` ve `RESEARCH_PLAYBOOK.md` içinde aynı şekilde tanımlanmıştır.

### 4. Spotify erişimindeki blank/loading/consent sorunları — orta/yüksek kanıt etkisi

**Ne oldu:** Bazı Spotify sorguları `Loading`, boş görünüm, `about:blank` veya consent/oturum sorununa takıldı. Oturumsuz sandbox görünümü kullanıcının Premium hesabı değil; pilotta `sg-en` locale gösterildi.

**Etki:** Kartların yüklenmemesi rekabetsizlik gibi görünürse yanlış olumlu karar çıkar. Bir locale/oturumdaki ilk kartlar İngilizce konuşan tüm pazarı temsil etmez.

**Düzeltme:** Başarısız query `query_status=access_issue` olur; sınırlı bekleme/yeniden deneme sonrası sürüyorsa adayı durdur. Session, locale, zaman ve yükleme durumu kaydet. Yüklü ve Playlists filtresi tıklanmış sorguda boş kart listesi `completed` durumudur; yalnızca kontrol edilen query için görünür eşleşme olmadığını söyler. Bir adayın bütün sorgular tamamlanmadıysa `query_coverage=partial` veya hiçbiri tamamlanmadıysa `unknown` olur.

### 5. Direct match, theme competitor, Radio/Mix ve ilgisiz sonuçları ayırma riski — orta/yüksek kanıt etkisi

**Ne oldu:** Benzer DJ adı, genel techno playlisti, başka bir aynı-seri YouTube seti ve aynı video/seti izleyen Spotify playlisti farklı kanıt güçlerine sahiptir. İlk turda farklı SECTION./Meltdown YouTube videolarının Spotify direct competitor gibi sayılması riski oluştu. Spotify’ın `Radio`, `Mix`, `This Is` kartları da user-created set kopyası değildir. Brandan’da buna karşılık `PARTY ANTHEMS : BRANDAN DUKE PLYGRND` aynı 15 Ekim setiyle ilişkilendirildi.

**Etki:** Ya rekabet abartılır ya da gerçek kopya atlanır.

**Düzeltme:** Her kartı `exact_same_set`, `theme_competitor`, `genre_adjacent`, `word_match_only`, `spotify_created` veya `unknown` sınıfına koy. Direct eşleşme için aynı video/seri/tarih/açıklama/parça bağlamından somut kanıt göster; farklı YouTube videoları direct Spotify match değil.

### 6. Ham talep proxy’sini aşırı yorumlama — orta kanıt etkisi

**Ne oldu:** Views, likes, comments, artist monthly listeners ve rakip playlist saves aynı şey değildir. İlk taslaklarda “güçlü talep” dili zaman zaman YouTube ilgisini Spotify fırsatına fazla yaklaştırdı. Farklı tarama anlarında Brandan Duke için exact `219,599` ile yuvarlak `254K`, DJ Luane süresi için `1:00:00` ile üçüncü taraf oynatıcı `1:00:01` görüldü.

**Etki:** Kaynak ve timestamp silinirse trend/hacim hesaplanmış izlenimi doğar.

**Düzeltme:** Ham değer + platform + source + observed_at + yuvarlama bilgisi tut. İki güvenilir snapshot yoksa momentum hesaplama. Talep bölümü “YouTube ilgisi”, “Spotify ilgisi bilinmiyor”, “arama hacmi yok” ayrımını zorunlu kılar.

### 7. Tracklist kanıtı fazla kolay `var` yapılmış — orta hazırlık etkisi

**Ne oldu:** YouTube `Music 8 songs` gibi otomatik paneller veya üçüncü taraf tracklist kayıtları tam creator-resmi Spotify listesi gibi anlaşılabilir.

**Etki:** Playlistin ne kadar kolay hazırlanacağı olduğundan emin gösterilebilir.

**Düzeltme:** Durumu `creator_provided`, `third_party`, `partial_attribution`, `unknown` olarak yaz. `Music/Songs` panelini tam tracklist kanıtı sayma; parça eşleştirmeyi MVP dışında tut.

### 8. Kendi 97 playlist ile overlap doğrulanmadı — açık bilinmeyen

**Ne oldu:** Yalnızca birkaç profil listesi biliniyordu; listenin tam envanteri çıkarılmadı.

**Etki:** Tema/track overlap ve cannibalization kullanıcı tarafından incelenmeden “yeni” denemez.

**Düzeltme:** Tam liste görünümü veya kullanıcının verdiği export yoksa overlap alanı `unknown`. Adayı bu kontrol olmadan benzersiz ilan etme.

### 9. Dosya/karar tekilliği eksikti — repo/ajan riski

**Ne oldu:** İlk tur JSON, son kontrol JSON ve rapor farklı aday isimleri/karar seviyeleri tuttu; ham/ön çalışma ile kullanıcıya verilen nihai karar her zaman ayrışmadı. Kullanıcı düzeltmeleri geldikçe ek bölüm eklendi.

**Etki:** Sonraki ajan hangi dosyanın kanonik olduğunu, eski örneğin hâlâ öneri olup olmadığını karıştırabilir.

**Düzeltme:** `README.md` başlangıç sırası, `AGENTS.md` talimatı, `DECISIONS.md`, `RESEARCH_PLAYBOOK.md`, bu retrospektif ve pilot data README oluşturuldu. Yeni araştırma tarihe göre ayrı klasöre konur. Ham gözlem değiştirilmez; karar güncellemesi açık tarihli addendum olur. Mevcut data README ilk tur ile son kontrolü ayrıca etiketler.

## Bir sonraki pilot için kontrol kapıları

- [ ] Playlist adının DJ adını çıkarsak da İngilizce dinleme ihtiyacı anlaşılır mı? Anlaşılmıyorsa tema sorgusu üret.
- [ ] Her adayda en az bir broad baseline ve iki gerçek medium-tail sorgu var mı; bir exact/DJ sorgusu yalnız destekleyici mi?
- [ ] Her Spotify query’de Playlists sekmesine tıklandığı ve sonuçların yüklendiği kaydedilmiş mi?
- [ ] Talep proxy’si ile Spotify rekabeti ayrı yazılmış mı; gerçek search volume uydurulmamış mı?
- [ ] Theme results ile same-set, Spotify-created Radio/Mix ve salt kelime eşleşmeleri sınıflandırılmış mı?
- [ ] Zayıf query veya tam tracklist yokluğu `unknown` olarak mı duruyor?
- [ ] Kullanıcının listeleri tam taranmadıysa overlap da `unknown` mı?
- [ ] Kanıt yetersizse haftada beş hedefine rağmen aday önerilmemiş mi?

## Sonuç

İlk pilot bir fırsat doğrulama çalışması değil, discovery/research workflow öğrenmesidir. Bir sonraki pilotta ana çıktı DJ/set adını tekrarlamak değil, **insanların yazabileceği theme-led query + o query için ölçülebilir olduğu kadar sınırlı görünür rekabet + kaynakla desteklenen talep proxy’si** olmalıdır. Spotify search volume yokluğu ve oturum/locale sınırı her raporda görünmelidir.
