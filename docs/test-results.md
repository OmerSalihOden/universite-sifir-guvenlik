# Zero Trust Projesi - Test Sonuçları

## 1. Test Hakkında

Bu projede hazırladığım erişim kontrol sisteminin doğru çalışıp çalışmadığını görmek için bazı testler yaptım. Testleri Python'un `unittest` modülünü kullanarak gerçekleştirdim.

Amacım, farklı kullanıcıların kendilerine verilen izinlere göre sisteme erişip erişemediğini kontrol etmekti.

## 2. Yapılan Testler

| No | Test Senaryosu | Beklenen Sonuç | Test Sonucu |
|---|---|---|---|
| 1 | Akademisyenin not yönetimi | İzin | Başarılı |
| 2 | MFA başarısızlığı | Ret | Başarılı |
| 3 | Öğrencinin kendi notlarını görmesi | İzin | Başarılı |
| 4 | Öğrencinin idari kayıtlara erişmesi | Ret | Başarılı |
| 5 | Başka öğrencinin notlarına erişme | Ret | Başarılı |
| 6 | Kayıtsız kullanıcının erişimi | Ret | Başarılı |
| 7 | Güvenilmeyen cihazdan erişim | Ret | Başarılı |
| 8 | Öğrencinin ders programını görmesi | İzin | Başarılı |
| 9 | Akademisyenin sorumlu olduğu dersleri görmesi | İzin | Başarılı |
| 10 | İdari personelin kayıtlara erişmesi | İzin | Başarılı |
| 11 | Misafirin genel bilgileri görmesi | İzin | Başarılı |
| 12 | Misafirin idari kayıtlara erişmesi | Ret | Başarılı |

## 3. Test Sonuçlarının Özeti

Yaptığım testlerde şu sonuçları elde ettim:

- Toplam test sayısı: 12
- Başarılı test sayısı: 12
- Başarısız test sayısı: 0

Bütün testler beklenen şekilde sonuçlandı.

## 4. Sonuçların Değerlendirilmesi

Testleri incelediğimde öğrencilerin, akademisyenlerin, idari personelin ve misafirlerin farklı erişim izinlerine sahip olduğunu gördüm.

Ayrıca MFA kontrolü başarısız olduğunda veya güvenilir olmayan bir cihazdan erişim denendiğinde sistemin erişimi reddettiğini test ettim.

Sonuç olarak hazırladığım Python prototipi, belirlediğim erişim kurallarına uygun şekilde çalıştı.

## 5. Projeden Çıkardığım Sonuçlar

1. Her kullanıcıya görevine uygun izinler verilmesi, üniversitedeki öğrenci ve personel bilgilerinin korunmasına yardımcı olur.

2. Sadece kullanıcı rolünü kontrol etmek yeterli değildir. MFA ve cihaz güvenilirliği gibi kontroller de erişim kararında önemlidir.

## 6. Projenin Sınırlılıkları

Bu proje gerçek bir üniversite ağı üzerinde uygulanmamıştır. Python ile hazırlanmış eğitim amaçlı bir simülasyondur.

MFA ve cihaz güvenilirliği kontrolleri gerçek sistemler üzerinden yapılmamaktadır. Bu nedenle hazırladığım çalışma, gerçek bir ağın tamamen güvenli olduğunu göstermez. Gerçek kullanım için ek güvenlik sistemlerinin kurulması ve daha kapsamlı testler yapılması gerekir.


