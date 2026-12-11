# ZERO TRUST MİMARİSİ

## 1. Mimari Hakkında

Zero Trust (Sıfır Güven), ağ içerisinde bulunan hiçbir kullanıcıya veya cihaza yalnızca konumundan dolayı güvenilmemesi gerektiğini savunan bir siber güvenlik yaklaşımıdır.

Bu projede üniversite ağları için örnek bir Zero Trust mimarisi tasarlanmıştır. Sistemde öğrenci, akademisyen, idari personel ve misafir kullanıcıların erişimleri belirli güvenlik kurallarına göre değerlendirilmektedir.

## 2. Mimari Bileşenleri

### 2.1. Kimlik Doğrulama

Sisteme erişmek isteyen kullanıcının kimliği kontrol edilir. Kullanıcının sistemde kayıtlı olması gerekir.

### 2.2. Çok Faktörlü Kimlik Doğrulama (MFA)

Kullanıcının kimliğini birden fazla doğrulama yöntemiyle kontrol etme yaklaşımıdır. Bu projede MFA durumu örnek kullanıcı verileri üzerinden simüle edilmektedir.

### 2.3. Cihaz Güvenilirliği Kontrolü

Sisteme bağlanan cihazın güvenilir olup olmadığı değerlendirilir. Prototipte bu kontrol örnek bir güvenilirlik değeri üzerinden yapılmaktadır.

### 2.4. Policy Engine (PE)

Kullanıcının kimliği, rolü ve güvenlik koşullarına göre erişim izni verilip verilmeyeceğini değerlendiren karar bileşenidir.

### 2.5. Policy Administrator (PA)

Policy Engine tarafından verilen kararın uygulanmasını sağlayan bileşendir. Erişim oturumunun başlatılması veya sonlandırılması sürecini yönetir.

### 2.6. Policy Enforcement Point (PEP)

Erişim kararını uygulayan ve korunan kaynaklara erişimi kontrol eden bileşendir.

## 3. Sistemin Çalışma Mantığı

1. Kullanıcı sisteme erişim talebi gönderir.
2. Kullanıcının kimliği kontrol edilir.
3. MFA doğrulama durumu değerlendirilir.
4. Cihazın güvenilirlik durumu kontrol edilir.
5. Kullanıcının rolüne ve erişmek istediği kaynağa göre izin değerlendirmesi yapılır.
6. Erişim kararı uygulanır.
7. Yetkisiz erişim talepleri reddedilir.

## 4. Üniversite İçin Korunan Kaynaklar

- Öğrenci Bilgi Sistemi
- Akademik Bilgi Sistemi
- Personel Bilgi Sistemi
- Ders ve sınav kayıtları
- Üniversiteye ait yönetimsel veriler

## 5. Mimari Hedefi

Bu mimarinin temel hedefi, üniversite bilgi sistemlerinde yetkisiz erişim riskini azaltmak, kullanıcıların yalnızca yetkili oldukları kaynaklara erişmesini sağlamak ve erişim kararlarını güvenlik koşullarına göre değerlendirmektir.

## 6. Prototipin Sınırları

Bu proje, Zero Trust yaklaşımının temel prensiplerini göstermek amacıyla geliştirilmiş eğitim amaçlı bir prototiptir. Gerçek bir ağ altyapısına bağlanmamaktadır. MFA, cihaz güvenilirliği ve erişim kararları örnek veriler üzerinden simüle edilmektedir.


## 7. Zero Trust Mimari Diyagramı

```mermaid
flowchart TD
    A["Üniversite Kullanıcısı"] --> B["Kimlik Doğrulama"]
    B --> C["MFA Kontrolü"]
    C --> D["Cihaz Güvenilirliği Kontrolü"]
    D --> E["PE - Policy Engine"]
    E --> F["PA - Policy Administrator"]
    F --> G["PEP - Policy Enforcement Point"]
    G -->|İzin| H["Korunan Üniversite Kaynakları"]
    G -->|Ret| I["Erişim Engellendi"]

    H --> J["Öğrenci Bilgi Sistemi"]
    H --> K["Akademik Sistem"]
    H --> L["Personel Bilgi Sistemi"]
```

Bu diyagram, projemizdeki örnek erişim kontrol sürecini göstermektedir. Gerçek Zero Trust mimarisinde PDP, Policy Engine (PE) ve Policy Administrator (PA) bileşenlerinden oluşur; PEP ise erişim kararını uygular.
