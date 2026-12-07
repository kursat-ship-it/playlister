# Organik büyüyebilecek playlist nasıl bulunur?

Son güncelleme: 10 Kasım 2026 · Kullanıcının 10 Kasım hedef tanımına göre yazıldı ([`DECISIONS.md`](DECISIONS.md)).

Bu dosya yöntemi anlatır; ölçüm sonucu değildir. Spotify arama hacmini, sıralama formülünü veya playlistin büyüyeceğini kimse dışarıdan ölçemez. Aşağıdaki Spotify davranışı notları küratörlerin genel gözlemidir, bu repoda ölçülmüş değildir.

## Fikir tek cümlede

Organik büyüyen playlist, **insanların Spotify arama kutusuna zaten yazdığı bir ifadeyi** başlığında taşıyan ve o aramada **üstteki playlistler zayıf, eski veya konu dışı** olan playlisttir. İkisi birlikte gerekir: aranmayan boş bir ifade de, aranıp güçlü rakiplerle dolu bir ifade de büyümez.

## Beş soru

Bir aday ancak beşine de “evet” denebiliyorsa açılmaya değer.

### 1. YouTube’da bu başlık gerçekten yükseliyor mu?

`pilot/rising.py` her uzun videoyu sınıflar:

| Etiket | Anlamı | Güven |
|---|---|---|
| `rising` | İki snapshot arasında ölçülen hız, öncesinin en az 1,2 katı | En güçlü; ikinci taramadan sonra oluşur |
| `breakout` | 30 günden genç, en az 5.000 izlenme, abone sayısının 2 katı izlenme veya günde 3.000+ | Tek snapshot ile tahmin |
| `early` | 14 günden genç, günde 300+, abone sayısının yarısını geçmiş | “Popüler olma şansı var”; en zayıf |
| `fading` | Ölçülen hız yarıdan fazla düşmüş | Eleme sinyali |

En değerli tek sayı **izlenme/abone oranıdır**. 500 aboneli kanalın videosu 200.000 izlenmişse, o izlenme kanalın hayranlarından değil arama ve öneriden geliyor demektir; yani talep konuya ait, kanala değil. Büyük kanalın çok izlenen videosu bu kanıtı vermez.

Tek tarama yalnızca `izlenme / yaş` tahmini verir ve yayın günü patlayıp duran videoyu şu an yükselen videodan ayıramaz. Birkaç gün arayla ikinci tarama şarttır.

### 2. Bu bir tema mı, yoksa tek bir kanal mı?

`pilot/opportunities.py` yükselen videoların başlıklarındaki ortak ifadeleri çıkarır ve yalnızca **en az iki farklı kanalın** paylaştığı ifadeyi tutar. Birkaç bağımsız kanalın aynı kelimelere yönelmesi en güçlü tema kanıtıdır. Tek kanalın kullandığı ifade elenmez: video abone sayısının en az 5 katı izlenmişse veya ifade autocomplete’te geçiyorsa **tek kanallı aday** olarak ayrı listelenir. Kanıtı daha incedir, kararı Spotify tarafı verir. 4 Kasım pilotunun hatası tam buydu: DJ ve set adları yalnızca o DJ’i tanıyanların arayacağı adlardı.

### 3. İnsanlar bu ifadeyi yazıyor mu?

Ücretsiz üç vekil sinyal var, hiçbiri Spotify hacmi değil:

- **YouTube ve Google autocomplete** (`suggest.py`): ifade tamamlama listesinde geçiyorsa birileri yazıyordur.
- **Spotify’ın kendi arama kutusu**: ifadenin ilk iki kelimesini yazıp önerilen tamamlamalara elle bak. Spotify’ın kendi verdiği tek talep ipucu budur ve en değerlisidir. Bunu repo otomatik yapmaz.
- **Yorumlardaki talep** (`comments.py`): “bu Spotify’da var mı?”, “playlist linki?” yorumları, talebin YouTube’dan Spotify’a taşınmak istediğinin doğrudan kanıtıdır.

### 4. Spotify’da o aramada üst sıralar zayıf mı?

Elle, `AGENTS.md` kuralındaki sırayla: arama kutusuna yaz, sonuçları bekle, **Playlists** sekmesine tıkla, ilk 10 kartı kaydet. `opportunities.py` her aday için doldurulacak `spotify_checklist.md` üretir. Bakılacaklar:

- İlk 10 kartın takipçi sayıları. Hepsi on binlerdeyse geç kalınmıştır. Birkaç yüz veya birkaç bin takipçili listeler üstteyse yer vardır.
- Başlık eşleşmesi. Üsttekiler ifadeyi birebir taşımıyor, yalnızca kelime benzerliğiyle çıkıyorsa birebir başlık avantaj sağlar.
- Güncellik. Aylardır güncellenmemiş listeler yerinden edilebilir.
- Spotify’ın kendi `Mix`, `Radio`, `This Is` kartları. Bunlar yerinden oynamaz; ilk sıraları onlar dolduruyorsa geriye kalan alan küçüktür.

Bu gözlem o sorgu, o oturum ve o ülke için geçerlidir. “Bu sorguda zayıf rakip gördüm” denebilir, “Spotify’da rekabet yok” denemez.

### 5. Bu müzik Spotify’da var mı?

4 Kasım verisinde en hızlı yükselen videoların çoğu yapay zekâ ile üretilmiş veya kanala özel müzik (`pilot/candidates_tracklists.md`). Bu parçalar Spotify’da yoktur. Bu kötü haber değil, fırsatın kendisidir: talep kanıtlanmış, Spotify’da karşılığı yok. Ama playlist o videonun kopyası olamaz; aynı havayı veren, gerçekten yayınlanmış parçalarla kurulmalıdır (`pilot/playlist_seeds.md` bunu yapıyor). Dinleyici başlığa güvenip gelir, ilk beş parça vaat edilen havayı vermezse çıkar ve takip etmez.

## Başlık kuralı

Kural (10 Kasım 2026 kararı): **tema videosunda ortak ifade, tanınmış DJ setinde birebir başlık.** Araç her yükselen videoyu bu ikisinden birine ayırır; tanınmamış kanalın setini bekletir (`docs/DECISIONS.md`).

Tema videoları için:

- Video başlığının **aranan kısmını** al: `Dark Jazz, Noir Jazz & Downtempo Trip-Hop // 4AM: Empty Highway, Low Fuel, No Destination` başlığında aranan kısım `dark jazz`, `noir jazz`, `trip hop`; `4AM: Empty Highway…` kısmını kimse aramaz.
- Aranan ifade başlığın **başında** olsun. Mood veya kullanım bağlamı arkadan gelsin: `Dark Jazz & Trip Hop — Late Night Drive`.
- Kanal, DJ, seri ve tarih adı yalnızca o ad kendi başına aranıyorsa (autocomplete’te çıkıyorsa) eklenir.

Tanınmış DJ setleri için başlık birebir alınır, çünkü o seti arayan kişi DJ ve seri adını yazar. Burada asıl risk rekabettir: aynı setin playlistini başkası çoktan açmış olabilir. Açmadan önce birebir başlığı ve DJ adını Spotify’da ara.

Her iki durumda:
- Açıklama alanına aynı ifadenin doğal varyantlarını yaz. Başlık her zaman daha ağır basar.

## Açtıktan sonra

- İlk hafta büyüme beklenmez. Haftada bir takipçi sayısını not et; dört ila altı hafta sonunda aramadan gelen takipçi yoksa başlığı değiştir veya listeyi bırak.
- Düzenli güncelle. Yeni parça eklemek hem dinleyiciyi hem sıralamayı canlı tutar.
- İlk 10 parça listenin vitrini; en güçlü ve vaade en uygun parçalar orada olsun.
- Aynı temaya iki liste açma; kendi listelerinle rekabet edersin. 97 listelik mevcut portföyle çakışma hâlâ kontrol edilmedi.

## Para kazanma tarafı

Bu repo submission veya ödeme akışı içermez; kullanıcı bunu kendisi yürütür. Bilinmesi gereken tek sınır: Spotify kullanım koşulları, bir parçayı listeye koymak karşılığında para almayı yasaklar ve bu tür listeler kaldırılabilir. Küratörlerin kullandığı izinli yol, **dinleme ve geri bildirim** için ödeme yapan platformlardır (SubmitHub, Groover, PlaylistPush gibi); bu platformlarda ücret değerlendirme içindir, yerleşim garanti edilmez ve hepsinin kendi asgari takipçi ve gerçek dinleyici şartı vardır. Güncel şartlar başvurmadan önce platformun kendi sayfasından doğrulanmalıdır.

Bu yüzden hedef takipçi sayısı değil, **gerçek dinlenen** takipçidir. Aramadan gelen takipçi tam olarak budur.
