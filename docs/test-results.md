
# ZERO TRUST PROJESİ - TEST SONUÇLARI

## 1. Test Hakkında

Bu çalışmada üniversite ağı için hazırlanan erişim kontrol
prototipinin doğru çalışıp çalışmadığını incelemek amacıyla
Python unittest modülü kullanılmıştır.

## 2. Test Senaryoları

| No | Test Senaryosu | Beklenen Sonuç | Gerçekleşen Sonuç |
|---|---|---|---|
| 1 | Akademisyenin not yönetimi | İzin | Başarılı |
| 2 | MFA başarısızlığı | Ret | Başarılı |
| 3 | Öğrencinin kendi notlarını görmesi | İzin | Başarılı |
| 4 | Öğrencinin idari kayıtlara erişmesi | Ret | Başarılı |
| 5 | Başka öğrencinin notlarına erişme | Ret | Başarılı |
| 6 | Kayıtsız kullanıcının erişimi | Ret | Başarılı |
| 7 | Güvenilmeyen cihazdan erişim | Ret | Başarılı |
| 8 | Öğrencinin ders programını görmesi | İzin | Başarılı |
| 9 | Akademisyenin derslerini görmesi | İzin | Başarılı |
| 10 | İdari personelin kayıtlara erişmesi | İzin | Başarılı |
| 11 | Misafirin genel bilgileri görmesi | İzin | Başarılı |
| 12 | Misafirin idari kayıtlara erişmesi | Ret | Başarılı |

## 3. Test Sonuçları

Python üzerinde toplam 12 otomatik test çalıştırılmıştır.

- Toplam test: 12
- Başarılı test: 12
- Başarısız test: 0

## 4. Değerlendirme

Testlerde öğrenci, akademisyen, idari personel ve misafir
rollerinin erişim hakları kontrol edilmiştir.

Yetkisiz kullanıcıların, MFA doğrulaması başarısız olanların
ve güvenilir olmayan cihazların erişim talepleri reddedilmiştir.

Test sonuçları, hazırlanan prototipin tanımlanan erişim
kurallarına uygun çalıştığını göstermektedir.

## 5. Çıkarımlar

1. Kullanıcıların görevlerine göre farklı yetkilere sahip olması,
   üniversite sistemlerindeki bilgilerin korunmasına yardımcı olur.

2. Kullanıcının rolü uygun olsa bile MFA ve cihaz güvenilirliği
   kontrolleri başarısız olduğunda erişimin reddedilmesi gerekir.

## 6. Sınırlılıklar

Bu testler gerçek bir üniversite ağı üzerinde değil,
Python ile hazırlanan eğitim amaçlı simülasyonda yapılmıştır.

MFA ve cihaz güvenilirliği gerçek servisler üzerinden
doğrulanmamaktadır. Bu nedenle sonuçlar gerçek bir ağın
güvenli olduğunu kanıtlamaz.


