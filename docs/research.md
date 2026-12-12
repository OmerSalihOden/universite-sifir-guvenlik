

## 1. Çalışmanın Amacı

Bu çalışmada üniversite ağlarında kullanılan bilgi sistemlerine erişimin
daha güvenli hâle getirilmesi için Zero Trust (Sıfır Güven) yaklaşımı
inceledim.

Üniversitelerde öğrenciler, akademisyenler, idari personel ve misafir
kullanıcılar farklı bilgilere erişmektedir. Her kullanıcının bütün
bilgilere ulaşabilmesi güvenlik açısından risklidir.

Bu nedenle kullanıcıların kimlikleri ve erişmek istedikleri kaynaklar
kontrol edilerek daha güvenli örnek bir erişim kontrol sistemi tasarladım.

## 2. Zero Trust Nedir?

Zero Trust, Türkçede Sıfır Güven olarak adlandırılan bir siber güvenlik
yaklaşımıdır. Bu yaklaşımda bir kullanıcıya veya cihaza yalnızca
üniversitenin ağına bağlı olduğu için güvenilmez.

NIST'in SP 800-207 belgesinde kullanıcı ve cihaz kimliklerinin
doğrulanması, erişim yetkisinin değerlendirilmesi ve kaynakların
korunması temel konular arasında ele alınmaktadır.

Yani kullanıcı daha önce sisteme giriş yapmış olsa bile erişmek
istediği kaynağa göre tekrar değerlendirilmelidir.

## 3. Üniversite Ağlarında Kullanımı

Üniversitelerde öğrenci bilgi sistemi, ders kayıtları, sınav notları ve
personel bilgileri gibi farklı kaynaklar bulunmaktadır.

Bu kaynaklara erişirken kullanıcıların yetkisi dikkate alınmalıdır.

Örneğin:
- Öğrenci kendi notlarını ve ders programını görüntüleyebilir.
- Akademisyen kendi sorumlu olduğu derslerle ilgili işlemleri yapabilir.
- İdari personel görev alanındaki idari kayıtlara erişebilir.
- Misafir kullanıcı yalnızca herkese açık bilgileri görüntüleyebilir.

Bu şekilde her kullanıcıya yalnızca ihtiyaç duyduğu erişim haklarının
verilmesi amaçlanır.

## 4. Projede Kullanılan Güvenlik Kontrolleri

Bu projede Zero Trust yaklaşımını göstermek için dört temel kontrol
üzerinde çalışılmıştır:

- Kullanıcı kontrolü: Sisteme kayıtlı olmayan kullanıcıların erişimi
  reddedilir.
- MFA kontrolü: Çok faktörlü doğrulamanın başarılı olup olmadığı
  örnek verilerle kontrol edilir.
- Cihaz kontrolü: Kullanılan cihazın güvenilir olup olmadığı
  simüle edilir.
- Yetki kontrolü: Kullanıcının rolüne göre yapmak istediği işleme
  izin verilip verilmeyeceği değerlendirilir.

Ayrıca öğrencilerin yalnızca kendi notlarına erişebilmesi için
kullanıcıya ait kayıt kontrolü eklenmiştir.

## 5. NIST Belgelerinden Yararlanılması

Çalışmamda NIST SP 800-207 belgesinden Zero Trust mimarisinin temel
yaklaşımını anlamak için yararlandım.

NIST SP 1800-35 belgesi ise Zero Trust mimarisinin uygulanmasına
yönelik örnek çalışmalar ve uygulama bilgileri içerdiği için
incelenmiştir.

Bu belgelerdeki yaklaşımları temel alarak üniversite ağına uygun
örnek bir erişim kontrol tasarımı hazırladım.

## 6. Çalışmanın Sınırlılıkları

Hazırladığım uygulama gerçek bir üniversite ağına bağlı değildir.
Python kullanılarak hazırlanmış eğitim amaçlı bir simülasyondur.

MFA ve cihaz güvenilirliği kontrolleri gerçek servisler üzerinden
değil, örnek kullanıcı değerleri üzerinden yapılmaktadır.

Gerçek bir sistemde kimlik doğrulama servisi, cihaz güvenlik
kontrolleri, veri tabanı ve ağ erişim bileşenlerinin de
kullanılması gerekir.

## 7. Kaynakça

1. Rose, S., Borchert, O., Mitchell, S. ve Connelly, S. (2020).
   Zero Trust Architecture. NIST Special Publication 800-207.
   https://doi.org/10.6028/NIST.SP.800-207

2. National Institute of Standards and Technology (2025).
   Implementing a Zero Trust Architecture: High-Level Document.
   NIST Special Publication 1800-35.
   https://doi.org/10.6028/NIST.SP.1800-35