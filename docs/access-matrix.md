# ÜNİVERSİTE ZERO TRUST ERİŞİM YETKİ TABLOSU

## 1. Amaç

Bu tabloda üniversite bilgi sistemlerinde bulunan kullanıcı rollerinin
hangi işlemleri gerçekleştirebileceği gösterilmektedir.

Erişim hakları belirlenirken en az ayrıcalık ilkesi esas alınmıştır.
Buna göre her kullanıcı yalnızca görevine uygun işlemlere erişebilir.

## 2. Kullanıcı Rolleri ve Yetkileri

| Kullanıcı Rolü | Kendi Notlarını Görüntüleme | Ders Programını Görüntüleme | Sorumlu Olduğu Dersleri Görüntüleme | Not Yönetimi | İdari Kayıtları Görüntüleme | Genel Bilgileri Görüntüleme |
|---|---|---|---|---|---|---|
| Öğrenci | İzinli | İzinli | Yasak | Yasak | Yasak | Yasak |
| Akademisyen | Yasak | Yasak | İzinli | İzinli | Yasak | Yasak |
| İdari Personel | Yasak | Yasak | Yasak | Yasak | İzinli | Yasak |
| Misafir | Yasak | Yasak | Yasak | Yasak | Yasak | İzinli |

## 3. Python Uygulamasındaki İşlem Karşılıkları

| İşlem | Python işlem adı |
|---|---|
| Kendi notlarını görüntüleme | view_own_grades |
| Ders programını görüntüleme | view_course_schedule |
| Sorumlu olduğu dersleri görüntüleme | view_assigned_courses |
| Not yönetimi | manage_assigned_grades |
| İdari kayıtları görüntüleme | view_admin_records |
| Genel bilgileri görüntüleme | view_public_information |

## 4. Erişim Kontrol Kuralları

- Sistemde kayıtlı olmayan kullanıcıların erişimi reddedilir.
- MFA doğrulaması başarısız olan kullanıcıların erişimi engellenir.
- Güvenilir olmayan cihazlardan gelen erişim talepleri reddedilir.
- Kullanıcılar yalnızca kendi rollerine tanımlanan işlemleri yapabilir.
- Öğrenciler yalnızca kendi notlarını görüntüleyebilir.
- Yetkisiz erişim talepleri reddedilir.

## 5. Güvenlik Değerlendirmesi

Bu erişim tablosu, üniversite sistemlerinde kullanıcıların görevlerine
göre ayrılmasını ve gereksiz erişim yetkilerinin sınırlandırılmasını
amaçlamaktadır.

Bu yaklaşım, yetkisiz kişilerin öğrenci, akademisyen ve personel
bilgilerine ulaşma riskini azaltmaya yardımcı olur.

Not: Bu tablo Python prototipinde tanımlanan örnek yetkilere dayanır.
Gerçek bir üniversite sisteminde kullanıcıya, kaynağa ve oturum
koşullarına bağlı daha ayrıntılı kurallar gerekebilir.