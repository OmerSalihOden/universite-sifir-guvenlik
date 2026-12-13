# Sıfır Güven (Zero Trust) Yaklaşımı Araştırması

## 1. Çalışmanın Amacı

Bu projeye başlarken farklı yetkiye sahip kişiler tarafından ortak kullanılan üniversite bilgi sisteminin halihazırda ne tür bir güvenlik sistemine sahip olduğunu ve nasıl daha geliştirilebileceğini düşünerek araştırmaya başladım. Üniversitede öğrenciler, akademisyenler, idari personel ve misafirler farklı sistemi kullanıyor ancak herkesin her bilgiye ulaşabilmesi güvenlik açısından sorun oluşturabilir.

Ben de bu soruna çözüm olarak Zero Trust (Sıfır Güven) mimarisini ele aldım. Amacım kullanıcıların yetkisinin ne olduğunu ve sadece gerekli bilgilere erişmesini sağlayan sistemi oluşturmaktı.

## 2. Zero Trust Nedir?

Zero Trust, Türkçede sıfır güven anlamına gelir. Bu yaklaşımın ana fikri, sisteme bağlanan herkese doğrudan güvenip kapıları açmamasıdır. Yani bir kullanıcının üniversite ağına bağlı olması onun bütün bilgilere erişebileceği anlamına gelmemektedir.

NIST'in SP 800-207 belgesinde de kullanıcıların ve cihazların doğrulanması, erişim izinlerinin kontrol edilmesi ve kaynakların korunması gibi konular anlatılmaktadır.

Kısacası kullanıcı sisteme giriş yaptıktan sonra bile güvenlik doğrulaması bitmemeli, hangi bilgiye ulaşmak istediğine göre kontrol edilmelidir.

## 3. Üniversite Ağlarında Kullanımı

Üniversitelerde öğrenci notları, ders programları, sınav bilgileri ve personel kayıtları gibi birçok farklı bilgi bulunur. Bu bilgilere herkesin ulaşması doğru değildir.

Örneğin:

Öğrenci kendi notlarını ve ders programını görebilmelidir.

Akademisyen sorumlu olduğu dersleri görüntüleyebilmeli ve not işlemlerini yapabilmelidir.

İdari personel kendi görev alanındaki kayıtlara ulaşabilmelidir.

Misafir kullanıcılar ise sadece herkese açık bilgileri görebilmelidir.

Projede bu rolleri ayrı ayrı ele aldım. Böylece herkesin sadece kendi göreviyle ilgili işlemleri yapmasını amaçladım.

## 4. Projede Kullandığım Güvenlik Kontrolleri

Projede Sıfır Güven yaklaşımını örneklemek için dört temel kontrol kullandım:

Kullanıcı kontrolü: Sistemde kayıtlı olmayan kişilerin erişmesine izin verilmez.

MFA kontrolü: Kullanıcının çok faktörlü doğrulama durumuna bakılır. Bu kontrol projede örnek verilerle gösterilmiştir.

Cihaz kontrolü: Sisteme bağlanan cihazın güvenilir olup olmadığı kontrol edilir. Bu da örnek veriler üzerinden simüle edilmiştir.

Yetki kontrolü: Kullanıcının rolüne göre yapmak istediği işleme izin verilip verilmeyeceğine karar verilir.

Bunlara ek olarak öğrencilerin sadece kendi notlarını görebilmesi için kayıt sahibi kontrolü de ekledim.

## 5. NIST Belgelerinden Yararlanılması

Projeyi hazırlarken NIST'in Sıfır Güven ile ilgili belgelerinden yararlandım.

NIST SP 800-207 belgesini, Sıfır Güven mimarisinin temel mantığını anlamak için inceledim. NIST SP 1800-35 belgesinden ise bu mimarinin uygulamada nasıl ele alınabileceği konusunda yararlandım.

Bu kaynaklarda anlatılan yaklaşımları üniversite ağına uyarlayarak kendi örnek erişim kontrol tasarımımı oluşturdum.

## 6. Çalışmanın Sınırlılıkları

Hazırladığım proje gerçek bir üniversite ağına bağlı değildir. Python ile geliştirdiğim eğitim amaçlı bir simülasyondur.

MFA ve cihaz güvenilirliği kontrolleri gerçek sistemler üzerinden yapılmamaktadır. Bunlar program içerisinde örnek kullanıcı bilgileriyle gösterilmektedir.

Gerçek bir üniversitede kullanılabilmesi için merkezi kimlik doğrulama sistemi, gerçek MFA hizmeti, cihaz güvenliği kontrolleri ve ağ altyapısıyla bağlantı kurulması gerekir.

## 7. Kaynakça

Rose, S., Borchert, O., Mitchell, S. ve Connelly, S. (2020). Zero Trust Architecture. NIST Special Publication 800-207.
https://doi.org/10.6028/NIST.SP.800-207

National Institute of Standards and Technology (2025). Implementing a Zero Trust Architecture: High-Level Document. NIST Special Publication 1800-35.
https://doi.org/10.6028/NIST.SP.1800-35

