# Üniversite Ağı İçin Sıfır Güven (Zero Trust) Mimarisi

## 1. Proje Hakkında

Bu proje, üniversite ağlarında kullanıcıların ve cihazların erişimlerini kontrol etmek için Sıfır Güven (Zero Trust) yaklaşımını temel alan eğitim amaçlı bir Python simülasyonudur.

Sıfır Güven yaklaşımında hiçbir kullanıcıya veya cihaza doğrudan güvenilmez. Her erişim isteği belirlenen güvenlik kurallarına göre değerlendirilir.Kullanıcı sisteme giriş yaptıktan sonra bile kontrol mekanizması devam eder.

## 2. Projenin Amacı

Projenin amacı, üniversite bilgi sistemlerinde öğrenci, akademisyen, idari personel ve misafir kullanıcıların yalnızca yetkili oldukları kaynaklara erişmesini sağlamaktır.

Bu amaçla:
- Kullanıcının kimliği kontrol edilir.
- Çok faktörlü kimlik doğrulama (MFA) durumu incelenir.
- Cihazın güvenilir olup olmadığı kontrol edilir.
- Kullanıcının rolüne göre erişim izni verilir veya reddedilir.
- Öğrencilerin yalnızca kendi notlarını görüntülemesine izin verilir.

## 3. Kullanılan Teknolojiler

- Python
- unittest test modülü
- Visual Studio Code
- Git ve GitHub
- NIST Zero Trust belgeleri

## 4. Proje Dosya Yapısı

```text
universite-sifir-guvenlik/
│
├── docs/
│   ├── access-matrix.md
│   ├── architecture.md
│   ├── research.md
│   └── test-results.md
│
├── src/
│   └── access_control.py
│
├── tests/
│   └── test_access_control.py
│
├── .gitignore
└── README.md
```

## 5. Programın Çalıştırılması

Proje klasöründe terminal açılarak aşağıdaki komut çalıştırılabilir:

```bash
python src/access_control.py
```

Testleri çalıştırmak için:

```bash
python -m unittest discover -s tests -v
```

## 6. Test Sonuçları

Proje kapsamında 12 farklı test senaryosu uygulanmıştır.

Son test çalıştırmasında:
- Toplam test: 12
- Başarılı test: 12
- Başarısız test: 0

Test sonuçlarının ayrıntıları `docs/test-results.md` dosyasında bulunmaktadır.

## 7. Projenin Sınırlılıkları

Bu çalışma eğitim amaçlı bir simülasyondur ve gerçek bir üniversite ağına bağlı değildir. MFA ve cihaz güvenilirliği kontrolleri örnek veriler üzerinden yapılmaktadır. Gerçek bir sistemde merkezi kimlik doğrulama, gerçek MFA altyapısı ve gelişmiş cihaz güvenlik kontrolleri gereklidir.

## 8. Mimari Diyagram ve Kaynaklar

Zero Trust mimarisini gösteren diyagram `docs/architecture.md` dosyasında bulunmaktadır.

Projenin araştırma bölümü ve yararlanılan NIST kaynakları ise `docs/research.md` dosyasında açıklanmıştır.

## 9. Sonuç

Bu proje ile Sıfır Güven yaklaşımının üniversite ağlarında erişim kontrolü amacıyla nasıl kullanılabileceği Python üzerinden örneklendirilmiştir. Yapılan 12 testin başarılı olması, tanımlanan erişim kurallarının simülasyon içerisinde beklendiği gibi çalıştığını göstermektedir. Ancak bu sonuçlar gerçek bir üniversite ağında güvenliğin sağlandığını kanıtlamaz.