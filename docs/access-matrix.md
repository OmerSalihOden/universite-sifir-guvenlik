# ERİŞİM YETKİ TABLOSU

## 1. Amaç

Bu tabloda üniversite sisteminde bulunan kullanıcı rollerinin erişebileceği işlemler gösterilmektedir. Erişim yetkileri kullanıcıların görevlerine göre sınırlandırılmıştır.

## 2. Kullanıcı Rolleri ve Yetkileri

| Kullanıcı Rolü | Kendi Notlarını Görüntüleme | Ders Programını Görüntüleme | Derslerini Görüntüleme | Not Yönetimi | İdari Kayıtları Görüntüleme | Genel Bilgileri Görüntüleme |
|---|---|---|---|---|---|---|
| Öğrenci | İzinli | İzinli | Yasak | Yasak | Yasak | Yasak |
| Akademisyen | Yasak | Yasak | İzinli | İzinli | Yasak | Yasak |
| İdari Personel | Yasak | Yasak | Yasak | Yasak | İzinli | Yasak |
| Misafir | Yasak | Yasak | Yasak | Yasak | Yasak | İzinli |

## 3. Erişim Kontrol Kuralları

- Her kullanıcı yalnızca kendi rolüne tanımlanan işlemleri gerçekleştirebilir.
- Sistemde kayıtlı olmayan kullanıcıların erişim talepleri reddedilir.
- MFA doğrulaması başarısız olan kullanıcıların erişimi engellenir.
- Güvenilir olmayan cihazlardan gelen erişim talepleri reddedilir.
- Yetkisiz işlem taleplerine izin verilmez.

## 4. Güvenlik Yaklaşımı

Bu tablo, en az ayrıcalık (Least Privilege) prensibine göre hazırlanmıştır. Kullanıcılara yalnızca görevlerini gerçekleştirmek için ihtiyaç duydukları yetkilerin verilmesi hedeflenmektedir.

## 5. Değerlendirme

Erişim yetki tablosu, üniversite bilgi sistemlerinde kullanıcı rollerinin birbirinden ayrılmasını ve yetkisiz erişim riskinin azaltılmasını amaçlamaktadır.

**Not:** Bu tablo prototipte tanımlanan örnek roller ve işlemler esas alınarak hazırlanmıştır. Gerçek sistemlerde kaynak bazlı ve kullanıcıya özel yetkilendirme ayrıca uygulanmalıdır.