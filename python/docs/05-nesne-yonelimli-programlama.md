# Nesne Yönelimli Programlama (OOP) 🏗️

## Nesne Yönelimli Programlama Nedir? 🤔

Nesne Yönelimli Programlama (OOP), gerçek dünyadaki nesneleri ve olayları bilgisayar dünyasına aktarmamızı 
sağlayan bir programlama yaklaşımıdır. Günlük hayattan bir örnek verelim:

Bir araba düşünün:
- Arabanın özellikleri vardır (renk, model, hız)
- Arabayla yapılabilecek eylemler vardır (çalıştırma, hızlanma, durma)
- Araba bir fabrikada üretilir (sınıf-nesne ilişkisi)

İşte OOP de tam olarak böyle çalışır! Şimdi detaylara bakalım.

## Sınıf ve Nesne Kavramı 🎯

### 🏭 Fabrika ve Ürün Analojisi
Sınıfları (class) bir fabrikaya, nesneleri (object) ise o fabrikadan çıkan ürünlere benzetebiliriz:

**Fabrika (Sınıf):**
- Ürünün özelliklerini belirler (marka, model, renk)
- Ürünün nasıl çalışacağını tanımlar (açma, kapama, ses ayarı)
- Bir şablon görevi görür

**Ürün (Nesne):**
- Fabrikadan çıkan gerçek ürünlerdir
- Her ürün aynı özelliklere sahiptir ama değerleri farklı olabilir
- Her ürün aynı işlevlere sahiptir

Örnek olarak bir telefon fabrikası düşünelim:

```python
# Fabrika (Sınıf) tanımlama
class Telefon:
    def __init__(self, marka, model, fiyat):
        # Telefonun özellikleri (attributes)
        self.marka = marka    # Örn: Samsung, iPhone
        self.model = model    # Örn: Galaxy S21, 13 Pro
        self.fiyat = fiyat    # Örn: 10000, 15000
        self.acik_mi = False  # Başlangıçta telefon kapalı
    
    # Telefonun yapabileceği işlemler (methods)
    def ac(self):
        self.acik_mi = True
        return f"{self.marka} {self.model} açıldı"
    
    def kapat(self):
        self.acik_mi = False
        return f"{self.marka} {self.model} kapandı"

# Fabrikadan ürün (nesne) üretme
telefon1 = Telefon("Samsung", "Galaxy S21", 10000)  # 1. telefon
telefon2 = Telefon("iPhone", "13 Pro", 15000)       # 2. telefon

# Üretilen telefonları kullanma
print(telefon1.ac())    # Samsung Galaxy S21 açıldı
print(telefon2.kapat()) # iPhone 13 Pro kapandı
```

## Kalıtım (Inheritance) 👨‍👦

### 👨‍👧‍👦 Aile Ağacı Analojisi
Kalıtımı bir aile ağacına benzetebiliriz:

**Ebeveynler (Üst Sınıf):**
- Çocuklarına özelliklerini aktarır (göz rengi, saç rengi)
- Temel davranışları öğretir (konuşma, yürüme)

**Çocuklar (Alt Sınıf):**
- Ebeveynlerinin özelliklerini alır
- Kendi özelliklerini ekleyebilir
- Bazı davranışları kendine göre değiştirebilir

Hayvanlar üzerinden bir örnek yapalım:

```python
# Ebeveyn sınıf (tüm hayvanların ortak özellikleri)
class Hayvan:
    def __init__(self, isim, yas):
        self.isim = isim  # Her hayvanın bir ismi var
        self.yas = yas    # Her hayvanın bir yaşı var
    
    def ses_cikar(self):
        return "Bir ses çıkarıyor..."  # Genel ses çıkarma davranışı

# Çocuk sınıf (köpeklere özel özellikler)
class Kopek(Hayvan):  # Hayvan sınıfından kalıtım alır
    def __init__(self, isim, yas, tur):
        super().__init__(isim, yas)  # Ebeveyn özelliklerini al
        self.tur = tur  # Köpeklere özel yeni özellik
    
    def ses_cikar(self):  # Köpeklere özel ses
        return "Hav hav!"

# Çocuk sınıf (kedilere özel özellikler)
class Kedi(Hayvan):  # Hayvan sınıfından kalıtım alır
    def __init__(self, isim, yas, renk):
        super().__init__(isim, yas)
        self.renk = renk  # Kedilere özel yeni özellik
    
    def ses_cikar(self):  # Kedilere özel ses
        return "Miyav!"

# Hayvanları oluşturalım
kopek = Kopek("Karabaş", 3, "Golden")  # Köpek nesnesi
kedi = Kedi("Pamuk", 2, "Beyaz")       # Kedi nesnesi

# Hayvanların seslerini dinleyelim
print(kopek.ses_cikar())  # Hav hav!
print(kedi.ses_cikar())   # Miyav!
```

## Kapsülleme (Encapsulation) 🔒

### 🏦 Banka Kasası Analojisi
Kapsüllemeyi bir banka kasasına benzetebiliriz:

**Gizlilik Seviyeleri:**
- Private (Gizli): Sadece kasa görevlisi erişebilir
- Protected (Korumalı): Sadece yetkili personel erişebilir
- Public (Açık): Herkes erişebilir

Banka hesabı örneği üzerinden inceleyelim:

```python
class BankaHesabi:
    def __init__(self, hesap_no, bakiye):
        self.__hesap_no = hesap_no  # Private: Dışarıdan erişilemez
        self.__bakiye = bakiye      # Private: Dışarıdan erişilemez
    
    # Bakiyeyi güvenli şekilde okuma (Getter)
    @property
    def bakiye(self):
        return self.__bakiye
    
    # Bakiyeyi güvenli şekilde değiştirme (Setter)
    @bakiye.setter
    def bakiye(self, yeni_bakiye):
        if yeni_bakiye >= 0:  # Bakiye kontrolü
            self.__bakiye = yeni_bakiye
        else:
            raise ValueError("Bakiye negatif olamaz!")
    
    # Para yatırma işlemi
    def para_yatir(self, miktar):
        if miktar > 0:
            self.__bakiye += miktar
            return f"{miktar} TL yatırıldı. Yeni bakiye: {self.__bakiye} TL"
        return "Geçersiz miktar!"

# Hesap oluştur
hesap = BankaHesabi("123456", 1000)

# Güvenli işlemler
print(hesap.bakiye)      # 1000 (Getter ile okuma)
hesap.bakiye = 2000     # Setter ile değiştirme
# hesap.bakiye = -500   # Hata! Bakiye negatif olamaz

# Güvensiz işlem denemesi
# print(hesap.__bakiye)  # Hata! Private değişkene direkt erişilemez
```

## Çok Biçimlilik (Polymorphism) 🎭

### 🔌 Priz Analojisi
Çok biçimliliği bir prize benzetebiliriz:

**Priz (Ortak Arayüz):**
- Standart bir giriş noktası sağlar
- Farklı cihazlar aynı prizi kullanır
- Her cihaz kendi özelliğine göre çalışır

Örnek üzerinden inceleyelim:

```python
# Temel cihaz sınıfı (Priz standardı)
class Cihaz:
    def __init__(self, marka):
        self.marka = marka
    
    def calistir(self):  # Ortak metod
        pass

# TV için özel davranış
class Televizyon(Cihaz):
    def calistir(self):
        return f"{self.marka} TV açıldı ve görüntü geliyor"

# Bilgisayar için özel davranış
class Bilgisayar(Cihaz):
    def calistir(self):
        return f"{self.marka} PC başlatıldı ve Windows açılıyor"

# Prize takma işlemi (aynı metod, farklı davranışlar)
def prize_tak(cihaz):
    return cihaz.calistir()

# Farklı cihazlar oluştur
tv = Televizyon("Samsung")
pc = Bilgisayar("Lenovo")

# Aynı prizi kullan, farklı sonuçlar al
print(prize_tak(tv))  # Samsung TV açıldı ve görüntü geliyor
print(prize_tak(pc))  # Lenovo PC başlatıldı ve Windows açılıyor
```

## 🎯 Ödevler

### Ödev 1: Okul Yönetim Sistemi
Gerçek bir okul sistemini modelleyen bir program yazın:

**Gereksinimler:**
- Kişi (temel sınıf): Ad, soyad, TC no gibi ortak özellikler
- Öğrenci (Kişi'den türer): Öğrenci no, dersler gibi özel özellikler
- Öğretmen (Kişi'den türer): Branş, maaş gibi özel özellikler
- Ders: Kod, ad, kredisi gibi özellikler

```python
class Kisi:
    def __init__(self, ad, soyad, tc_no):
        self.ad = ad
        self.soyad = soyad
        self.__tc_no = tc_no  # TC no gizli tutulmalı
    
    def bilgi_goster(self):
        return f"{self.ad} {self.soyad}"

class Ogrenci(Kisi):
    def __init__(self, ad, soyad, tc_no, ogrenci_no):
        super().__init__(ad, soyad, tc_no)
        self.ogrenci_no = ogrenci_no
        self.dersler = []  # Aldığı derslerin listesi
    
    def ders_ekle(self, ders):
        self.dersler.append(ders)

# Diğer sınıfları siz tamamlayın...
```

### Ödev 2: Banka Sistemi
Modern bir banka sistemini modelleyen bir program yazın:

**Gereksinimler:**
- Hesap (temel sınıf): Temel hesap işlemleri
- VadesizHesap: Günlük para çekme/yatırma işlemleri
- VadeliHesap: Vadeli mevduat işlemleri
- Müşteri: Hesap yönetimi

```python
class Hesap:
    def __init__(self, hesap_no, bakiye=0):
        self.__hesap_no = hesap_no  # Hesap no gizli
        self.__bakiye = bakiye      # Bakiye gizli
    
    def para_yatir(self, miktar):
        if miktar > 0:
            self.__bakiye += miktar
            return True
        return False
    
    def para_cek(self, miktar):
        if 0 < miktar <= self.__bakiye:
            self.__bakiye -= miktar
            return True
        return False

# Diğer sınıfları siz tamamlayın...
```

## 💡 İpuçları ve Püf Noktalar

### 1. Sınıf Tasarımı İlkeleri

**İyi Tasarım Özellikleri:**
- Her sınıfın tek bir sorumluluğu olmalı
- Değişkenler ve metodlar anlamlı isimlendirilmeli
- Gizlilik prensipleri doğru uygulanmalı

```python
# İyi tasarım örneği
class IyiTasarim:
    def __init__(self):
        self.public_degisken = "Herkese açık"          # Public
        self._protected_degisken = "Dikkatli kullan"   # Protected
        self.__private_degisken = "Gizli"              # Private
    
    @property
    def gizli_bilgi(self):  # Güvenli erişim
        return self.__private_degisken
    
    @staticmethod
    def yardimci_metod():  # Yardımcı metod
        return "Yardımcı işlem"

# Kötü tasarım örneği
class KotuTasarim:
    def __init__(self):
        self.hersey_public = "Güvenlik yok!"  # Herşey açık!
        
    def cok_uzun_metod(self):  # Karmaşık ve uzun
        # Çok fazla iş yapan karmaşık metod
        pass
```

### 2. Kalıtım İpuçları

**Doğru Kullanım:**
- Ortak özellikleri üst sınıfa koyun
- Alt sınıflar sadece kendine özel özellikleri içermeli
- "is-a" ilişkisi varsa kalıtım kullanın

```python
# Doğru kullanım
class Sekil:
    def alan_hesapla(self):  # Ortak metod
        pass

class Dikdortgen(Sekil):     # Dikdörtgen bir şekildir
    def __init__(self, en, boy):
        self.en = en
        self.boy = boy
    
    def alan_hesapla(self):  # Özel hesaplama
        return self.en * self.boy
```

### 3. Kapsülleme İpuçları

**Güvenlik İlkeleri:**
- Hassas veriler private olmalı
- Veri erişimi kontrollü yapılmalı
- Değişiklikler doğrulanmalı

### 4. Çok Biçimlilik İpuçları

**Esnek Tasarım:**
- Ortak arayüzler tanımlayın
- Alt sınıflar kendi davranışlarını belirlesin
- Kodunuzu genişletilebilir yapın 