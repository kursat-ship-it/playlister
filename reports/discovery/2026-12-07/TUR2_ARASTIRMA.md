# Keşif turu 2 — 2026-12-07 (öğleden önce, güncel `main` rutini)

Rutin: `discovery/weekly.py` (RSS 76 kanal → outliers → chain → clusters → suggest) + `discovery/spotify_search.js` (URL yöntemi, oturumsuz, en-US). Genre-keyword havuzu ve sahne kelimeleri kullanılmadı. Kullanıcının mevcut listeleriyle karşılaştırma yapılmadı.

## Ne oldu

- **RSS:** 76 kanal, son 30 günde 904 video. En hareketli temalar bu sabah zaten açılmış olanlar (oldies another room 1.59M, gentleman blues 716k, philosophical deep house 439k, mafia techno 425k).
- **Outliers:** 737 aday, 15 tohum. Tohumların 11'i bu sabah açılan/kapanan temalardan geldi → rutin aynı temaları yeniden buluyordu (aşağıda düzeltme).
- **Chain:** 15 tohumdan 2'si okundu, sonra HTTP 429. Okunan 2 sayfadan yeni kalıplar çıktı: *ENIGMA Inspired / Gregorian Chant & Mystical New Age*, *Vocal House for Night Drives*, *Italian Deep House*.
- **Yedek yol (Composio YouTube Data API, son 30 gün, viewCount):** 12 kalıp arandı; 31 yeni kanal `watchlist.json`'a eklendi.

## YouTube kanıtı (son 30 gün, uzun video, izlenme 2026-12-07)

| Kalıp | Kanal | Öne çıkan videolar |
|---|---|---|
| Enigma Inspired / Gregorian chant mystical new age | 14+ (The Simu, SLEEP CODE, Enigma Solmira, Sacred Sleep Worship, ENIGMORYX, Cantus Lapidis…) | 168.9k (11 gün), 60.4k, 52.5k, 48.6k |
| Good Coffee, Records & Time Well Spent (R&B/soul/neo-soul) | 1 kaynak + 6 kopya kanal (3 gün içinde) + Sunlit Stereo, OWL BOX | 119.4k (16 gün), 29.4k |
| Amy Winehouse Inspired Soulful Classic Blues | 14 | 40.2k, 27.7k, 18.6k, 14.5k, 13.9k |
| Vocal House for Night Drives | 14 (Essenza kaynak) | 240.3k (15 gün), 60.3k |
| Dark sci-fi / dystopian ambient for focus | 8 | 127.9k, 122.1k, 34.3k |
| Italian Deep House / Dolce Vita | 4 (Dolce Vita Deep çok yükleme) | 46.8k, 20.3k |

Autocomplete (YouTube): `enigma inspired` 10 öneri, `coffee r&b` 16, `amy winehouse inspired` 11 (`…classic blues` dahil), `dolce vita deep house spotify` öneride çıkıyor. Google "spotify <kalıp>" öneri vermedi (bu kalıplar için Spotify arama hacmi kanıtı yok).

## Spotify rekabeti (Playlists sekmesi, oturumsuz, en-US, ilk 8 kart, ilk 4'ünde save)

| Sorgu | En güçlü görünür kartlar | Karar |
|---|---|---|
| enigma inspired | Enigma Inspired 2026 Mystery Chill (25), Mina kopya (6); "Best of Enigma" 170k sanatçı derlemesi, tema değil | **Aç** |
| enigma style / mystical new age | SoundsOfEnigma 887; Spotify Mystical New Age Mix | Aç (destek) |
| amy winehouse inspired | Radio Pop Playlist 627, Nightest kopyaları 37/27 | **Aç** |
| coffee r&b / neo soul coffee / coffee and records | RnB Coffee shop 11.9k, Soul Coffee 2.4k, records & coffee 1.6k, Neo-Soul Cafe 1.6k | **Deneme olarak aç** (orta rekabet; başlık YouTube kalıbını taşıyor) |
| vocal house night drive / night drive deep house | NIGHT DRIVE 314k, 6.9k | Kapalı |
| dark sci-fi ambient / sci-fi ambient focus | Sci-Fi Focus 9.1k, Spotify Sci-Fi Scapes 283k, tam eşleşme 575 | Beklet |
| italian deep house / dolce vita deep house | 11.1k; dolce vita kopyaları (Suzanne, Gio, Bluebanda) 84–139 | Beklet (kopya hesap bölgesi) |

"Düşük görünür rekabet" yalnız bu sorgular ve bu oturum için gözlemdir; arama hacmi iddiası değildir.

## Açılan listeler (@kok0u, public)

1. **Enigma Inspired | Gregorian Chant & Mystical New Age**: https://open.spotify.com/playlist/4W9AVRFLz0hinN7sxMPYjE (26 parça)
2. **Amy Winehouse Inspired | Soulful Classic Blues & Vintage Soul**: https://open.spotify.com/playlist/2WgJezNf4mGReBRq6jh4sq (26 parça)
3. **Good Coffee & Records | R&B, Soul & Neo-Soul**: https://open.spotify.com/playlist/09H7z8ZyBgBK0LhCEMa5c3 (25 parça)

Parça sayıları embed sayfasından doğrulandı. Kapak yüklenmedi (API 410); kapakları elle yükle.

Parça kaynakları: "rakip listelerde tekrar" = temanın en çok save'li 5 rakip listesinin ≥2'sinde var (embed tracklist); "rakip listede" = birinde var; "kendi bilgim" = rakiplerde yok, tür etiketi MusicBrainz'den kontrol edildi (Last.fm sayfası bulut IP'sine boş dönüyor). YouTube tracklist'i kullanılamadı: kaynak videolar AI üretim kanallarından, açıklamalarda gerçek parça listesi yok.

## Parça listeleri

### Enigma Inspired | Gregorian Chant & Mystical New Age
Açıklama (SEO, <300): Enigma inspired mystical music: Gregorian chant, ERA, Enya and new age chill for sleep, meditation and late-night focus. Sadeness, Return to Innocence, Ameno and more sacred, atmospheric sounds. Updated regularly.
Kapak promptu: Candlelit gothic cathedral nave at night, a single hooded monk silhouette facing a huge glowing rose window, thin blue incense smoke, deep indigo and gold palette, cinematic, mystical, minimal, square 1:1, no text.

Enigma - The Eyes Of Truth (rakip listede)
Enya - Only Time (rakip listede)
Enigma - Why!... (rakip listede)
Lesiem - Humilitas (rakip listede; MusicBrainz: gregorian fusion, new age)
ERA - Enae Volare Mezzo (rakip listelerde tekrar)
Sacred Spirit - Yeha Noha (rakip listede)
Enigma - Mea Culpa (rakip listelerde tekrar)
Gregorian - Moment of Peace (rakip listede)
ERA - Don't Go Away (rakip listelerde tekrar)
Enigma - Beyond The Invisible (rakip listede)
ERA - The Mass (rakip listelerde tekrar)
Enigma - Gravity Of Love (rakip listelerde tekrar)
Gregorian - Join Me (rakip listelerde tekrar)
Enigma - Sadeness (rakip listelerde tekrar)
Karl Jenkins - Adiemus (rakip listede; MusicBrainz: new age)
ERA - Misere Mani (rakip listede)
Enigma - T.N.T. For The Brain (kendi bilgim)
ERA - Ameno (rakip listelerde tekrar)
Deep Forest - Sweet Lullaby (rakip listede)
Hans Zimmer, Lisa Gerrard - Now We Are Free (rakip listelerde tekrar)
ERA - Hymne (rakip listelerde tekrar)
Enigma - Return To Innocence (rakip listelerde tekrar)
ERA - Divano (rakip listede)
Enigma - The Child In Us (rakip listelerde tekrar)
Gregorian - The Sound of Silence (rakip listelerde tekrar)
Enya - Boadicea (kendi bilgim)

### Amy Winehouse Inspired | Soulful Classic Blues & Vintage Soul
Açıklama (SEO, <300): Amy Winehouse inspired soulful blues and vintage soul: heartbreak songs, late-night blues and timeless female vocals. Etta James, Nina Simone, Duffy, Sharon Jones and more. Classic blues playlist, updated regularly.
Kapak promptu: 1960s smoky jazz club at 2 AM, a woman with a beehive hairdo and winged eyeliner singing into a vintage ribbon microphone, red velvet curtain, warm tungsten spotlight, film grain, deep red and black palette, square 1:1, no text.

Etta James - I'd Rather Go Blind (rakip listelerde tekrar)
Billie Holiday - Blue Moon (rakip listelerde tekrar)
Amy Winehouse - Love Is A Losing Game (kendi bilgim)
Beth Hart - Am I the One (emin değilim: MusicBrainz blues rock, soul; dinle)
Amy Winehouse - Tears Dry On Their Own (kendi bilgim)
Aretha Franklin - I Never Loved a Man (The Way I Love You) (kendi bilgim)
Erma Franklin - Piece of My Heart (kendi bilgim)
Al Green - How Can You Mend a Broken Heart (rakip listelerde tekrar)
Dusty Springfield - Son Of A Preacher Man (rakip listede)
Etta James - Something's Got A Hold On Me (rakip listelerde tekrar)
Amy Winehouse - Wake Up Alone (kendi bilgim)
Nina Simone - I Put A Spell On You (kendi bilgim)
Sharon Jones & The Dap-Kings - 100 Days, 100 Nights (kendi bilgim)
Dinah Washington - This Bitter Earth (kendi bilgim)
Adele - Make You Feel My Love (emin değilim: pop ballad, dinle)
Nina Simone - Feeling Good (rakip listelerde tekrar)
Duffy - Warwick Avenue (kendi bilgim; MusicBrainz soul, blues)
Joss Stone - Super Duper Love (kendi bilgim)
Ray Charles - Come Rain or Come Shine (rakip listelerde tekrar)
Etta James - Trust In Me (rakip listelerde tekrar)
Otis Redding - These Arms of Mine (rakip listelerde tekrar)
Lady Wray - Piece Of Me (emin değilim: MusicBrainz soul, r&b; modern retro soul)
Duffy - Mercy (kendi bilgim)
Irma Thomas - It's Raining (kendi bilgim)
Donny Hathaway - A Song for You (rakip listelerde tekrar)
Amy Winehouse - Back To Black (kendi bilgim)

### Good Coffee & Records | R&B, Soul & Neo-Soul
Açıklama (SEO, <300): Good coffee, records and time well spent. Laid-back R&B, soul and neo-soul for slow mornings, coffee shop vibes and Sunday chill. Cleo Sol, Erykah Badu, D'Angelo, H.E.R., Daniel Caesar and more. Updated regularly.
Kapak promptu: Sunlit corner of a record shop café in the morning, a turntable spinning a vinyl next to a steaming ceramic coffee cup, stacks of soul records, warm amber light and soft shadows, cozy film photo look, square 1:1, no text.

H.E.R. - Every Kind Of Way (rakip listelerde tekrar)
Lianne La Havas - Bittersweet (kendi bilgim)
D'Angelo - Really Love (kendi bilgim)
Pip Millett - Love The Things You Do (rakip listelerde tekrar)
Cleo Sol - When I'm in Your Arms (rakip listelerde tekrar)
Maxwell - Ascension (Don't Ever Wonder) (kendi bilgim)
Solange - Cranes in the Sky (rakip listelerde tekrar)
Erykah Badu - On & On (rakip listelerde tekrar)
Sonder - Too Fast (rakip listelerde tekrar)
Anita Baker - Sweet Love (rakip listelerde tekrar)
Mahalia - Sober (kendi bilgim)
Ms. Lauryn Hill - Ex-Factor (kendi bilgim)
Frank Ocean - Pink + White (rakip listelerde tekrar)
Jill Scott - A Long Walk (rakip listelerde tekrar)
Jordan Rakei - Mantra (emin değilim: daha caz/elektronik)
Sabrina Claudio - Frozen (rakip listelerde tekrar)
Tom Misch - It Runs Through Me (feat. De La Soul) (emin değilim: MusicBrainz neo soul, nu jazz; hip-hop dizesi var)
Musiq Soulchild - Just Friends (Sunny) (rakip listelerde tekrar)
India.Arie - Video (rakip listelerde tekrar)
Dwele - Find A Way (rakip listelerde tekrar)
Snoh Aalegra - I Want You Around (rakip listelerde tekrar)
Goapele - Closer (rakip listelerde tekrar)
Bill Withers - Lovely Day (kendi bilgim)
Daniel Caesar - Get You (feat. Kali Uchis) (rakip listelerde tekrar)
Raveena - Honey (rakip listelerde tekrar)

## Rutinde yapılan düzeltme

- `watchlist.json`'a `theme_status` eklendi (açılan 9 tema + kapalı 4 tema). `outliers` bu temaların kanallarını tohum yapmıyor; `--include-done` ile eski davranış.
- `chain` 429 alınca `fallback_queries.json` yazıyor (Composio YouTube aramasına hazır argümanlar).
- `segments()` "#2" gibi bölüm numaralarını artık temizliyor (önce `#` siliniyordu, sayı kalıyordu).
- 31 yeni kanal izleme listesine eklendi (enigma-mystical, coffee-soul, amy-winehouse-blues, dark-scifi-ambient, italian-deep-house).
