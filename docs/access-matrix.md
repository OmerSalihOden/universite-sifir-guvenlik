# Üniversite Zero Trust Erişim Yetki Tablosu

## 1. Bu Tablonun Amacı

Bu tabloda üniversitedeki farklı kullanıcıların hangi işlemleri yapabileceği gösterilmektedir. Örneğin bir öğrenci kendi notlarını görebilirken başka bir öğrencinin notlarını göremez.

Burada en az ayrıcalık ilkesi kullanılmıştır. Yani herkes sadece kendi görevi için gerekli olan bilgilere erişebilir.

## 2. Kullanıcı Rolleri ve Yetkileri

| Kullanıcı Rolü | Kendi Notları | Ders Programı | Sorumlu Olduğu Dersler | Not Yönetimi | İdari Kayıtlar | Genel Bilgiler |
|---|---|---|---|---|---|---|
| Öğrenci | İzinli | İzinli | Yasak | Yasak | Yasak | Yasak |
| Akademisyen | Yasak | Yasak | İzinli | İzinli | Yasak | Yasak |
| İdari Personel | Yasak | Yasak | Yasak | Yasak | İzinli | Yasak |
| Misafir | Yasak | Yasak | Yasak | Yasak | Yasak | İzinli |

## 3. Python Kodundaki İşlem İsimleri

Python uygulamasında yukarıdaki işlemler belirli isimlerle tanımlanmıştır:

| İşlem | Python'daki İsmi |
|---|---|
| Kendi notlarını görüntüleme | `view_own_grades` |
| Ders programını görüntüleme | `view_course_schedule` |
| Sorumlu olduğu dersleri görüntüleme | `view_assigned_courses` |
| Not yönetimi | `manage_assigned_grades` |
| İdari kayıtları görüntüleme | `view_admin_records` |
| Genel bilgileri görüntüleme | `view_public_information` |

## 4. Erişim Kuralları

Sistemde bazı güvenlik kuralları bulunmaktadır:

- Sistemde kayıtlı olmayan kullanıcıların erişimine izin verilmez.
- MFA doğrulaması başarısız olursa kullanıcı sisteme erişemez.
- Güvenilir olmayan cihazlardan gelen erişim istekleri reddedilir.
- Her kullanıcı sadece kendi rolüne uygun işlemleri yapabilir.
- Öğrenciler sadece kendi notlarını görüntüleyebilir.
- Kullanıcının yetkisi olmayan bir işlem yapmasına izin verilmez.

## 5. Genel Değerlendirme

Bu tabloyu hazırlarken üniversitedeki öğrenci, akademisyen, idari personel ve misafir rollerini dikkate aldım. Her role farklı erişim izinleri verdim.

Böylece kullanıcıların ihtiyaç duymadıkları bilgilere ulaşmaları engellenmeye çalışılmıştır. Bu da üniversite sistemlerinde güvenliği artırmaya ve kişisel bilgileri korumaya yardımcı olabilir.

**Not:** Bu tablo Python ile hazırlanan örnek uygulamadaki yetkilere göre oluşturulmuştur. Gerçek bir üniversite sisteminde daha ayrıntılı güvenlik kontrollerine ihtiyaç vardır.