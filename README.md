# Playlister

Yeni YouTube set/mix videolarından, İngilizce kitleye yönelik talep işareti bulunan ve Spotify’da güçlü karşılığı görülmeyen playlist fikirleri bulmak için küratör keşif radarı.

## Mevcut durum

Planlama aşamasında. Henüz çalışan uygulama, periyodik tarama veya Spotify hesap entegrasyonu yok. Çalışma Manus’ın kendi bulut/sandbox ortamında yürütülür; kullanıcının masaüstü cihazı gerekmez.

[Proje planı v0.2](docs/PROJE_PLANI.md), kullanıcı tarafından netleştirilen kapsamı, mevcut playlist gözlemlerini, talep/rekabet değerlendirmesini ve geliştirme sırasını anlatır.

[MVP kapsamı ve kabul kriterleri](docs/MVP_KAPSAMI.md), ilk sürümün test edilebilir gereksinimlerini tanımlar.

## İlk sürüm

Başlangıç türleri triphop, downtempo, techno, house, R&B, trap ve yakın türler. Hedef İngilizce kitle; kullanıcı haftada yaklaşık 5 iyi aday seçebilir. Daha az kaliteli aday varsa sırf bu hedefi doldurmak için zayıf öneri verilmez.

Radar, kaynak video, tarihli ham gözlem, gerçekçi İngilizce sorgular, talep gerekçesi, kontrol edilen rakipler, önerilen playlist adı ve belirsizlikleri birlikte sunar. İlk aşamada tek birleşik büyüme skoru yerine insan incelemesi ve gerekçeli karar kullanılır.

Otomatik playlist oluşturma/güncelleme, tam parça eşleştirme, submission yönetimi ve ödemeler kapsam dışındadır. Kullanıcı müzik ve yayın kararını kendisi verir. Spotify arama sırası, takipçi, stream veya gelir garantisi verilmez.

## Güvenlik ve veri sınırları

API anahtarları ve tokenlar repoya konulmaz; Spotify yazma scope’ları istenmez. Desteklenen erişim, kaynak ayrımı, veri silme/yenileme ve gerekli politika uygunluğu geliştirme ön koşullarıdır. Sandbox’ta dosya bulunması 24/7 çalışan sistem kurulmuş olduğu anlamına gelmez.

## İlk gerçek aday pilotu — 4 Kasım 2026

[İlk pilot önerileri](reports/pilot-2026-11-04/PILOT_ONERILERI.md) dokuz farklı videonun araştırılmasından çıkan kısa listeyi sunar. TONI BA ilk inceleme tercihi, DJ Luane koşullu ikinci adaydır. Aynı sete bağlı Spotify playlisti bulunan Brandan Duke önerilerden çıkarılmıştır; beş aday hedefi zorla doldurulmamıştır.

[İlk tur verileri](data/pilot-2026-11-04/adaylar.json) tarihli araştırma kayıtlarıdır; [son kontrol ve nihai kararlar](data/pilot-2026-11-04/son_kontrol.json) bunların devamını gösterir. Çalışan uygulama veya periyodik tarama henüz kurulmadı.
