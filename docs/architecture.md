ZERO TRUST MİMARİSİ

1. Mimari Hakkında

Zero Trust, yani sıfır güven bir ağa bağlanan herkese doğrudan güvenilmemesi gerektiğini savunan, bağlandıktan sonra bile zaman zaman çok faktörlü kimlik doğrulaması yapan bir güvenlik yaklaşımıdır.

Bu projemde, üniversite ağı için örnek bir Zero Trust mimarisi hazırladım. Üniversitedeki öğrenci, akademisyen, idari personel ve misafir kullanıcıların hangi bilgilere yetkileri doğrultusunda erişebileceğini belirli kurallara göre kontrol ettim.


2. Mimari Bileşenleri

2.1. Kimlik Doğrulama

Sisteme girmek isteyen kişinin kayıtlı bir kullanıcı olup olmadığı kontrol edilir. Böylece bilinmeyen kullanıcıların erişimi engellenir.

2.2. Çok Faktörlü Kimlik Doğrulama (MFA)

MFA, kullanıcının kimliğini birden fazla yöntemle doğrulamasını sağlar.Bunu yaparken de kullanıcı deneyimini bozmadan çalışır. Örneğin şifreye ek olarak telefona gönderilen bir doğrulama kodu kullanılabilir. Benim projemde bu kontrol gerçek bir servisle değil, örnek kullanıcı bilgileriyle gösterilmiştir.

2.3. Cihaz Güvenilirliği Kontrolü

Kullanıcının sisteme hangi cihazdan bağlandığı da önemlidir. Bu bölümde cihazın güvenilir olup olmadığı kontrol edilir. Projede bu işlem örnek bir değer üzerinden yapılmaktadır.

2.4. Policy Engine (PE)

Kullanıcının kimliğini, rolünü ve güvenlik durumunu değerlendirerek erişim izni verilip verilmeyeceğine karar veren bölümdür.

2.5. Policy Administrator (PA)

Policy Engine tarafından verilen kararın uygulanması için gerekli işlemleri yönetir. Erişim oturumunun başlatılması veya sonlandırılmasında görev alır.

2.6. Policy Enforcement Point (PEP)

Verilen erişim kararını uygulayan bölümdür. Kullanıcının korunan kaynaklara ulaşmasına izin verir veya erişimi engeller.

3. Sistemin Çalışma Mantığı

Hazırladığım mimarinin çalışma sırası şu şekildedir:

Kullanıcı üniversite sistemine erişmek ister.

Öncelikle kullanıcının kayıtlı olup olmadığı kontrol edilir.

MFA doğrulama durumu incelenir.

Kullanıcının kullandığı cihazın güvenilir olup olmadığına bakılır.

Kullanıcının rolüne ve yapmak istediği işleme göre yetkisi kontrol edilir.

Erişim kararı uygulanır.

Kurallara uygun olmayan erişim istekleri reddedilir.

4. Üniversite İçin Korunan Kaynaklar

Projede üniversitede bulunabilecek şu bilgi sistemlerini örnek olarak ele aldım:

Öğrenci Bilgi Sistemi

Akademik Bilgi Sistemi

Personel Bilgi Sistemi

Ders ve sınav kayıtları

Üniversiteye ait yönetimsel bilgiler

5. Mimari Hedefi

Bu mimariyi hazırlarken amacım, üniversitedeki her kullanıcının yalnızca yetkili olduğu bilgilere ulaşmasını sağlamaktı. Böylece öğrencilerin, akademisyenlerin ve personelin bilgilerine yetkisiz kişilerin erişme riskini azaltmayı hedefledim.

6. Prototipin Sınırları

Bu proje, Zero Trust yaklaşımını daha iyi anlamak ve örneklemek için hazırlanmış bir prototiptir. Gerçek bir üniversite ağına bağlı değildir.

MFA ve cihaz güvenilirliği kontrolleri örnek verilerle yapılmaktadır. Gerçek bir sistemde bu kontrollerin çalışması için ilgili güvenlik servislerinin ve ağ altyapısının kurulması gerekir.

7. Zero Trust Mimari Diyagramı

## 7. Sıfır Güven Mimari Diyagramı

Aşağıdaki diyagramda üniversite ağı için hazırlanan örnek Sıfır Güven mimarisi gösterilmektedir. Kullanıcıların erişim istekleri kimlik doğrulama ve güvenlik kurallarına göre değerlendirilir.

```mermaid
graph TD
    U["Üniversite Kullanıcısı"] --> D["Kullanıcı ve Cihaz Bilgileri"]
    D --> A["Kimlik Doğrulama ve MFA"]
    A --> PE

    subgraph PDP["Policy Decision Point (PDP)"]
        PE["Policy Engine (PE)"]
        PA["Policy Administrator (PA)"]
        PE --> PA
    end

    PA --> PEP["Policy Enforcement Point (PEP)"]

    PEP -->|İzin| R["Korunan Üniversite Kaynakları"]
    PEP -->|Ret| X["Erişim Engellendi"]

    R --> S["Öğrenci Bilgi Sistemi"]
    R --> K["Akademik Sistem"]
    R --> P["Personel Bilgi Sistemi"]
```

Bu mimaride kullanıcı ve cihaz bilgileri kontrol edilir. Kimlik doğrulama ve MFA durumu değerlendirildikten sonra Policy Engine erişim kararını verir. Policy Administrator bu kararı uygulatmak üzere PEP'e iletir. PEP ise erişime izin verir veya erişimi engeller.



