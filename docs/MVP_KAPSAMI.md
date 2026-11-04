# Playlister MVP Kapsamı

## 1. Amaç ve ürün özeti

Playlister MVP, kullanıcının kendi playlist küratörlüğü için yeni YouTube set/mix videolarından talep sinyali taşıyan ve Spotify tarafında gözlemlenen rekabeti görece düşük olabilecek playlist fikirlerini önermeyi amaçlar. Kullanıcının odak alanı triphop, downtempo, techno, house, R&B, trap ve yakın türlerdir; önerilerin İngilizce ve global dinleyiciye uygun olması beklenir.

MVP bir playlist üretim veya yayınlama aracı değildir. Çıktı, insanın inceleyip seçebileceği aday fikir kartlarıdır. Haftada yaklaşık beş playlist seçilebilmesi operasyonel bir kapasite varsayımıdır; sistem her çalışmada beş aday üretmek zorunda değildir. Yeterli kanıt yoksa daha az aday, hatta hiç aday gösterilebilir.

Bu belge YouTube kaynak videoları ve Spotify’daki olası hedef playlist fikri bağlamını tarif eder; belirli API, entegrasyon biçimi, otomasyon seviyesi veya izin seti sabit bir platform kararı olarak kabul edilmez. Mevcut izinler ve erişim doğrulanmadan geniş otomasyon yapılmaz.

## 2. Kapsam dahilinde

MVP şu işleri yapar:

- Yeni veya yakın zamanda yayımlanmış YouTube set/mix videolarında talep sinyali arar.
- Set-led ve theme-led fırsatları ayırır. Set-led fırsat, belirli bir setin erken dönemde özel bir başlık fırsatı yaratabileceği hipotezidir. Theme-led fırsat, setten çıkarılan ve evergreen dinleme niyeti taşıdığı düşünülen temadır; bu yalnızca öğrenme hipotezidir.
- Ham kaynak verisini ve kaynağın tarihini görünür tutarak adayları karşılaştırılabilir biçimde özetler.
- Spotify’da arama hacmi veya playlist stream verisi bulunmadığını açıkça belirtir. “Sonuç yoksa rekabet yoktur” sonucunu üretmez. Rekabet değerlendirmesi yalnızca gözlemlenen exact/semantic rakipler ve bilinmeyenler üzerinden, insan incelemesine yardımcı bir sinyal olarak sunulur.
- Her aday için İngilizce önerilen playlist adı, gerekçe, talep kanıtı, rakip gözlemleri, bilinmeyenler ve güven düzeyi sunar.
- Kullanıcının mevcut 97 public playlist’iyle tekrar/cannibalization kontrolünü insan onayına bırakır.

## 3. Kapsam dışı

Aşağıdakiler MVP’ye dahil değildir:

- Spotify’da playlist oluşturma, güncelleme, parça ekleme/çıkarma veya yazma yetkisi.
- Tam parça eşleştirme, otomatik tracklist çıkarma ya da tracklist’in mevcut olduğunu doğrulamadan parça listesi önerme.
- Submission, editoryal başvuru veya başka platformlara içerik gönderimi.
- Ödemeler, abonelikler ve ticari işlem akışları.
- Geniş ölçekli scraping, sürekli ranking takibi veya scheduler üzerinden 7/24 çalışan ürünleşmiş operasyon.
- İzin durumu doğrulanmadan otomatik türetilmiş momentum skoru ya da birleşik YouTube+Spotify skoru.
- İnsan onayını otomatik başarı garantisi olarak yorumlamak.

## 4. Aday kartı çıktısı

Her öneri tekil bir aday kartı olarak üretilir ve en az şu alanları içerir:

- Önerilen İngilizce playlist adı.
- Fırsat tipi: `set-led` veya `theme-led`.
- Kaynak URL’si.
- Yayın tarihi ve ham views değeri; değer yoksa `unknown`.
- Gözlemin yapıldığı zaman.
- Hedef sorgular veya sorgu varyantları.
- Talep kanıtı: ham metrik, başlık/açıklama sinyali ve gözlenen değişim; türetilmiş skor yerine açıklama.
- Exact rakipler, semantic rakipler ve her biri için gözlem notu; bulunamadıysa bu durum ve aramanın sınırı yazılır.
- Bilinmeyenler ve doğrulanmamış varsayımlar.
- Tracklist’in varlığı yalnızca `var`, `yok`, `unknown` olarak belirtilir; parça eşleştirme yapılmaz.
- İngilizce adın gerekçesi, beklenen dinleme niyeti ve olası tekrar/cannibalization notu.
- İnsan kararı için `verdict`: `incele`, `beklet`, `reddet` veya `yetersiz kanıt`.
- `confidence`: `low`, `medium` veya `high`; güven düzeyi kaynak kalitesi ve kanıtın açıklanabilirliğini ifade eder, başarı olasılığı değildir.

4 Kasım 2026 tarihli ROOFTOP LOUNGE - Cool Music örneği, 15.809 saves ve 87 songs gösteren başarılı bir referans olarak kullanılabilir. Kullanıcının yıllar içinde büyüdüğü gözlemi bağlamdır; “coolmusic/lounge ilk 5” iddiası doğrulanmış veri olarak kullanılmaz.

Kaynaklar: [Başarılı playlist](https://open.spotify.com/playlist/76z1G3i9oZJr5eTT0rQFl5) ve [profil önizlemesi](https://open.spotify.com/user/97w1e30bt9avssp4gsls5i7lr). Profildeki 97 sayısı tarihli bir gözlemdir; bütün listelerin incelendiği veya güncel envanterin hazır olduğu anlamına gelmez. Mevcut listelerle kontrol, erişilebilir veya kullanıcı tarafından sağlanan envanterin kapsamıyla sınırlıdır.

## 5. Aday durum akışı

Adaylar şu durumlarda ilerler: `discovered` (kaynak bulundu), `evidence-collected` (ham veri ve gözlem zamanı kaydedildi), `normalized` (öneri adı ve fırsat tipi ayrıştırıldı), `human-review` (rakipler ve mevcut 97 playlist ile insan kontrolü bekliyor), `approved` (insan incelemesiyle altın madenine alındı), `rejected` (uygunsuz veya tekrar), `insufficient-evidence` (kanıt eşiği karşılanmadı) ve `stale` (kaynak veya gözlem güncelliğini kaybetti).

`approved` durumu yalnızca onaylanmış bir fikir anlamına gelir; talep, büyüme veya Spotify performansı garantisi değildir. İnsan kontrolü tamamlanmadan aday yayınlanmış fikir sayılmaz.

## 6. Politika, veri ve hata gereksinimleri

Ham veri ile türetilmiş yorum ayrılmalıdır. Her metrik için kaynak, gözlem zamanı, birim ve varsa erişim/eksiklik notu tutulur. Otomatik momentum veya birleşik skorlar, ilgili izinler açıkça doğrulanana kadar gösterilmez. Manuel ve kullanıcı tetiklemeli aramalar sınırlı tutulur; geniş scraping ve aralıksız izleme yapılmaz.

Kaynak silinmişse aday `stale` durumuna alınır ve güncel öneri olarak sunulmaz. Geçici erişim hatasında veya tarih/views alanı eksikse ilgili değer `unknown` yapılır, güven seviyesi azaltılır ve eksik kanıt açıklanır. Aynı video/tema tekrar karşılaşırsa yinelenen aday birleştirilir; önceki gözlemler yalnızca geçerli veri saklama süresi içinde tutulur. Kaynak bazlı silme/yenileme kuralları uygulanır; eski gözlem yeni zaman damgasıyla yenilenmiş gibi gösterilmez. API, tarayıcı veya kota hatasında sistem veri uydurmaz; hata durumunu, etkilenen adımı ve yeniden deneme gereksinimini bildirir. Sonuç sayısı sıfırsa bu “rekabet yok” değil, “bu aramada doğrulanabilir sonuç bulunamadı” şeklinde yazılır.

## 7. Kabul kriterleri

1. Sistem yalnızca kapsamda tanımlanan yeni YouTube set/mix kaynaklarından aday üretir; kaynak URL’si ve yayın tarihi her adayda bulunur veya `unknown` olarak işaretlenir.
2. Her aday kartında ham views, gözlem zamanı, hedef sorgular, talep kanıtı, exact/semantic rakipler, gözlemler, bilinmeyenler, tracklist durumu, İngilizce ad, gerekçe, verdict ve confidence alanlarının tamamı bulunur.
3. Her aday açıkça `set-led` veya `theme-led` olarak etiketlenir; theme-led yorumunun öğrenme hipotezi olduğu kullanıcıya gösterilir.
4. Spotify arama hacmi ya da playlist stream verisi yoksa sistem bu alanları üretmez ve yokluğu kartta açıkça belirtir.
5. Arama sonucu bulunmadığında sistem “rekabet yok” ifadesini kullanmaz; gözlemlenen sınırı ve bilinmeyeni yazar.
    - **Playlist arama prosedürü:** Her sorgu Spotify arama alanına girilir; sonuçlar yüklendikten sonra arayüzde `Playlists` sekmesine tıklanır ve yalnız bu sekmedeki kartlar değerlendirilir. Sadece tam metin aramasının `All` görünümü, web arama sonucu veya doğrudan filtreli URL bu adımın yerine geçmez. Exact aynı-set playlistleri, kullanıcı listeleri, Spotify'ın oluşturduğu Radio/Mix/This Is listeleri ve genel tür eşleşmeleri ayrı sınıflanır. Sorgu, sekme seçimi, tarih/erişim bağlamı ve görülen sonuçlar kaydedilir; yüklenmeyen sonuçlar `unknown` kalır.
6. Otomatik momentum ve birleşik YouTube+Spotify skorları, izin doğrulaması yokken çıktıda yer almaz.
7. Tracklist yalnızca var/yok/unknown olarak raporlanır; MVP otomatik parça eşleştirme veya playlist yazma işlemi yapmaz.
8. Mevcut 97 public playlist ile tekrar/cannibalization kararı otomatik verilmez; aday insan incelemesi durumuna alınır ve ilgili gözlem notu gösterilir.
9. Kanıtı yetersiz adaylar beş eşiğini doldurmak için eklenmez; sonuç kümesi sıfır ile beş veya daha fazla arasında olabilir ve neden açıklanır.
10. Kaynak veya veri erişim hatası oluştuğunda sistem uydurma değer döndürmez; ilgili alanı `unknown` yapar, hatayı görünür kılar ve adayı uygun güven/durumla işaretler.
11. İnsan tarafından `approved` yapılan adayın başarı garantisi olmadığı açıkça görünür; onay yalnızca sonraki manuel kürasyon için önceliklendirme anlamına gelir.
12. MVP hiçbir Spotify yazma yetkisi, ödeme, submission veya 7/24 scheduler davranışı gerektirmeden çalıştırılabilir.
