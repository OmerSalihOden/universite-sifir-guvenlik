
# ZERO TRUST PROJESİ - TEST SONUÇLARI

## 1. Test Hakkında

Geliştirilen erişim kontrol uygulamasının doğru çalışıp çalışmadığını
kontrol etmek amacıyla Python unittest modülünü kullandım.

Yaptığım testlerde öğrenci, akademisyen, idari personel ve misafir
kullanıcıların erişim işlemleri incelendi.

## 2. Test Sonuçları

| No | Test Senaryosu | Beklenen Sonuç | Gerçekleşen Sonuç |
|---|---|---|---|
| 1 | Akademisyenin not yönetimi | İzin | İzin |
| 2 | MFA başarısızlığı | Ret | Ret |
| 3 | Öğrencinin kendi notlarını görmesi | İzin | İzin |
| 4 | Öğrencinin idari kayıtlara erişmesi | Ret | Ret |
| 5 | Başka öğrencinin notlarına erişme | Ret | Ret |
| 6 | Kayıtlı olmayan kullanıcı | Ret | Ret |
| 7 | Güvenilmeyen cihaz | Ret | Ret |
| 8 | Öğrencinin ders programını görmesi | İzin | İzin |
| 9 | Akademisyenin derslerini görmesi | İzin | İzin |
| 10 | Personelin idari kayıtlara erişmesi | İzin | İzin |
| 11 | Misafirin genel bilgileri görmesi | İzin | İzin |
| 12 | Misafirin idari kayıtlara erişmesi | Ret | Ret |

## 3. Genel Sonuç

- Toplam test sayısı: 12
- Başarılı test sayısı: 12
- Başarısız test sayısı: 0

Testler yerel bilgisayarda çalıştırılmış ve bütün senaryolar
başarıyla tamamlanmıştır.

## 4. Değerlendirme

Test sonuçlarına göre uygulama, kullanıcı rollerine göre
tanımlanan erişim kurallarını doğru şekilde uygulamıştır.

Öğrencinin başka bir öğrencinin notlarına erişmesi ve misafirin
idari kayıtlara ulaşması engellenmiştir.

MFA doğrulaması başarısız olduğunda ve cihaz güvenilir
olmadığında da erişim reddedilmiştir.

## 5. Çalışmadan Çıkarılan Sonuçlar

1. Kullanıcıların yetkilerine göre farklı erişim haklarına sahip
   olması, üniversite bilgilerinin korunması açısından önemlidir.

2. Kullanıcının rolü uygun olsa bile MFA ve cihaz güvenilirliği
   kontrollerinin yapılması ek güvenlik sağlar.

## 6. Sınırlılıklar

Bu çalışma eğitim amaçlı bir Python simülasyonudur.
Gerçek bir üniversite ağına bağlanmamaktadır.

MFA ve cihaz güvenilirliği örnek verilerle temsil edilmiştir.
Gerçek bir sistemde kimlik doğrulama servisleri, cihaz
güvenlik kontrolleri ve merkezi erişim yönetimi gerekir.
