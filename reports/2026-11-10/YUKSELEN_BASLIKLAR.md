# Yükselen başlık ifadeleri — downtempo / trip hop

**Üretim tarihi:** 10 Kasım 2026 · **Veri:** 4 Kasım 2026 YouTube snapshot’ı (`pilot/data/2026-11-04/`)
**Durum:** Kontrol sırası. Hiçbiri doğrulanmış fırsat değil; Spotify kontrolü yapılmadı.

## Bu rapor ne, ne değil

Yeni `rising.py` ve `opportunities.py` adımları 4 Kasım’da toplanmış veriye uygulandı. **10 Kasım’da yeni gözlem yapılmadı**: bu çalışma ortamından YouTube, Google ve Spotify’a erişim kapalıydı. Bu yüzden:

- Bütün hızlar tek snapshot’tan `izlenme / yaş` **tahminidir**. Hiçbir videoda ölçülmüş hız yok, `rising` etiketi de yok. İkinci tarama yapılınca 4 Kasım ile aradaki gerçek fark hesaplanacak.
- YouTube izlenmesi ve autocomplete, Spotify arama hacmi değildir.
- Spotify rekabeti bilinmiyor (`query_coverage=unknown`).

Taranan 587 tür-içi uzun videodan 69’u etiket aldı: 59 `breakout`, 10 `early`.

## En az iki kanalın paylaştığı ifadeler

| İfade | Seviye | Kanal | Video | Toplam izlenme/gün (tahmin) | Medyan izlenme/abone | Autocomplete |
|---|---|---|---|---|---|---|
| `dark jazz` | bağlam | 7 | 20 | ~44.500 | 4,9× | YouTube + Google |
| `noir jazz` | bağlam | 6 | 17 | ~39.400 | 3,9× | YouTube + Google |
| `noir jazz downtempo trip hop` | tema + tür | 5 | 11 | ~31.600 | 3,1× | yok |
| `dark trip hop` | tema + tür | 5 | 7 | ~6.200 | 12,1× | YouTube + Google |
| `psychedelic trip hop` | tema + tür | 2 | 5 | ~20.800 | 11,2× | YouTube + Google |
| `organic downtempo` | tema + tür | 3 | 4 | ~4.800 | 3,7× | yok |
| `jazz trip hop` | tema + tür | 2 | 3 | ~1.400 | 59,7× | YouTube + Google |
| `tribal downtempo` | tema + tür | 2 | 2 | ~3.200 | 210,7× | yok |
| `trip hop music for driving alone` | tema + tür | 2 | 2 | ~1.100 | 43,0× | yok |
| `downtempo desert` | tema + tür | 2 | 2 | ~700 | 23,1× | yok |

Geniş baseline olarak çıkan `downtempo trip hop`, `downtempo music`, `trip hop downtempo` tabloya alınmadı; tek başlarına hedef değiller. Tam kayıt: [`opportunities.json`](../../pilot/data/2026-11-04/opportunities.json).

## Okuma

**En geniş küme: dark jazz + noir jazz + trip hop.** Yedi ayrı kanal aynı kelime üçlüsünü kullanıyor ve başlıkların bir kısmı gece ve sürüş bağlamı taşıyor. `dark jazz` ve `noir jazz` autocomplete’te geçiyor; `dark trip hop` ve `trip hop jazz` sorgularının en hızlı videolarında taranan yorumların yaklaşık %4,5–4,8’i Spotify veya tracklist soruyor (`pilot/data/2026-11-04/ranking.json`: 17/377 ve 16/336). Bu, kümenin tek kanala bağlı olmadığını ve dinleyicinin müziği başka platformda aradığını gösterir. Spotify’da karşılığının zayıf olduğunu göstermez.

**Dikkat:** bu kümenin videolarının çoğu yapay zekâ üretimi veya kanala özel müzik; parçalar Spotify’da yok ([`candidates_tracklists.md`](../../pilot/candidates_tracklists.md)). Playlist aynı havadaki gerçek parçalarla kurulmak zorunda.

**İkinci sıra: `psychedelic trip hop`.** Autocomplete’te var, hız yüksek, ama kanıt yalnızca iki kanal ve hızın büyük kısmı tek kanaldan (`Infinite Bars`) geliyor. Tema mı kanal mı olduğu ikinci taramada netleşir.

**Zayıf kanıt:** `tribal downtempo`, `downtempo desert`, `trip hop music for driving alone` ikişer videoya dayanıyor ve autocomplete’te yok. İzlenme/abone oranları yüksek olduğu için listede kalıyorlar; şimdilik `yetersiz kanıt`.

## Tek kanallı adaylar

Bu ifadeleri şimdilik tek kanal kullanıyor. Elenmediler; kanıtları daha ince olduğu için ayrı listeleniyorlar. Girme şartı: video abone sayısının en az 5 katı izlenmiş veya ifade autocomplete’te geçiyor.

| İfade | İzlenme/abone | İzlenme/gün (tahmin) | Autocomplete |
|---|---|---|---|
| `dub trip hop` | 75,8× | ~2.500 | var |
| `trip hop reggae` | 5,1× | ~800 | var |
| `trip hop underground` | 9,0× | ~600 | var |
| `deep dub reggae trip hop` | 10,8× | ~1.900 | yok |
| `mariachi trip hop latin psychedelia` | 18,9× | ~3.200 | yok |
| `anatolian downtempo in historical bathhouse` | 132,4× | ~2.000 | yok |
| `lounge downtempo` | 3,0× | ~1.500 | var |
| `trip hop grooves for sunset drift` | 13,6× | ~400 | yok |
| `dub reggae trip hop 420 vibes` | 17,8× | ~300 | yok |
| `psychedelic downtempo` | 0,5× | ~300 | var |

Dub ve reggae ağırlıklı trip hop dört satırda tekrar ediyor; ayrı kanallar olsaydı tema sayılırdı. `dub trip hop` hem autocomplete’te var hem oranı yüksek, bu gruptaki en güçlü aday. Uzun ifadeler (`anatolian downtempo in historical bathhouse` gibi) başlıktan olduğu gibi çıkıyor; aranacak kısım muhtemelen ilk iki kelime.

## Ad kuralına göre dağılım

10 Kasım kararına göre (tema videosunda ortak ifade, tanınmış DJ setinde birebir başlık) 69 videonun 40’ı `theme`, 28’i hiçbir ada temel olmuyor, 1’i bekletilen tanınmamış kanal seti. Bu snapshot’ta **birebir başlık adayı yok**: downtempo/trip hop sorgularında yükselen videolar DJ seti değil tema videosu. House ve techno profillerinde bu oranın değişmesi beklenir, ama henüz çalıştırılmadılar.

## Sıradaki adımlar

1. Kendi bilgisayarında `cd pilot && ./run_daily.sh` çalıştır. 4 Kasım’dan bu yana geçen süre, 1.007 video için gerçek hız ve ivmeyi verir.
2. Yeni üretilen `spotify_checklist.md` içindeki ilk üç aday için Spotify kontrolünü elle yap (arama → bekle → **Playlists**). 4 Kasım verisinden üretilen taslak: [`spotify_checklist.md`](../../pilot/data/2026-11-04/spotify_checklist.md).
3. Aynı ifadelerin ilk iki kelimesini Spotify arama kutusuna yazıp tamamlamaları not et.
4. Diğer türler için: `PROFILE=house ./run_daily.sh` (ayrıca `techno`, `rnb`, `trap`).

Yöntemin tamamı: [`docs/ORGANIK_BUYUME.md`](../../docs/ORGANIK_BUYUME.md).
