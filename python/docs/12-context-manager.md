# Context Manager (Bağlam Yöneticisi) 🎯

Context manager'ı bir alışveriş merkezinin otomatik kapısına benzetebiliriz:

1. **Giriş (Enter)**: Kapı otomatik açılır
2. **İşlem (With bloğu)**: Alışverişinizi yaparsınız
3. **Çıkış (Exit)**: Kapı otomatik kapanır

## 1. Basit Örnek: Dosya İşlemleri 📁

```python
# Context Manager OLMADAN dosya işlemi:
dosya = open("notlar.txt", "w")
try:
    dosya.write("Python öğreniyorum")
finally:
    dosya.close()  # Dosyayı kapatmayı unutmamak gerekir!

# Context Manager İLE dosya işlemi:
with open("notlar.txt", "w") as dosya:
    dosya.write("Python öğreniyorum")
# Bloktan çıkınca dosya otomatik kapanır!
```

## 2. Gerçek Hayat Analojisi: Kütüphane 📚

```python
class Kutuphane:
    def __enter__(self):
        print("🚪 Kütüphane kapısı açıldı")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("🚪 Kütüphane kapısı kapandı")
    
    def kitap_oku(self):
        print("📖 Kitap okunuyor...")

# Kullanımı
with Kutuphane() as kutuphane:
    kutuphane.kitap_oku()

# Çıktı:
# 🚪 Kütüphane kapısı açıldı
# 📖 Kitap okunuyor...
# 🚪 Kütüphane kapısı kapandı
```

## 3. Veritabanı Bağlantı Örneği 🗃️

```python
class VeriTabaniBaglantisi:
    def __init__(self):
        self.bagli = False
    
    def __enter__(self):
        print("🔌 Veritabanına bağlanılıyor...")
        self.bagli = True
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.bagli:
            print("🔌 Veritabanı bağlantısı kapatılıyor...")
            self.bagli = False
    
    def veri_al(self):
        if self.bagli:
            print("📊 Veriler alınıyor...")
        else:
            print("❌ Bağlantı yok!")

# Kullanımı
with VeriTabaniBaglantisi() as db:
    db.veri_al()

# Çıktı:
# 🔌 Veritabanına bağlanılıyor...
# 📊 Veriler alınıyor...
# 🔌 Veritabanı bağlantısı kapatılıyor...
```

## 4. Pratik Örnek: Zaman Ölçümü ⏱️

```python
from time import time

class ZamanOlcer:
    def __enter__(self):
        self.baslangic = time()
        return self
    
    def __exit__(self, *args):
        self.bitis = time()
        self.gecen_sure = self.bitis - self.baslangic
        print(f"⏱️ İşlem {self.gecen_sure:.2f} saniye sürdü")

# Kullanımı
with ZamanOlcer():
    # Uzun süren bir işlem
    for i in range(1_000_000):
        _ = i ** 2
```

## 5. Günlük Hayattan Örnek: Oda Işığı 💡

```python
class OdaIsigi:
    def __init__(self, oda_adi):
        self.oda_adi = oda_adi
    
    def __enter__(self):
        print(f"💡 {self.oda_adi} ışığı açıldı")
        return self
    
    def __exit__(self, *args):
        print(f"💡 {self.oda_adi} ışığı kapandı")
    
    def calis(self):
        print("📚 Çalışma yapılıyor...")

# Kullanımı
with OdaIsigi("Çalışma odası") as oda:
    oda.calis()

# Çıktı:
# 💡 Çalışma odası ışığı açıldı
# 📚 Çalışma yapılıyor...
# 💡 Çalışma odası ışığı kapandı
```

## Context Manager'ın Avantajları 🎯

1. **Otomatik Kaynak Yönetimi**:
   - Kaynakları manuel kapatmayı unutma riski yok
   - Hata durumunda bile kaynaklar düzgün kapatılır

2. **Temiz Kod**:
   - Daha az try/finally bloğu
   - Daha okunabilir kod
   - Daha az hata yapma riski

3. **Güvenli Kullanım**:
   - Kaynaklar her zaman düzgün şekilde kapatılır
   - Bellek sızıntıları önlenir
   - Sistem kaynakları korunur

## Ne Zaman Kullanmalı? 🤔

Context manager'ı şu durumlarda kullanmak idealdir:

1. **Dosya İşlemleri**:
   - Dosya okuma/yazma
   - Log dosyaları
   - Geçici dosyalar

2. **Veritabanı İşlemleri**:
   - Bağlantı açma/kapama
   - Transaction yönetimi
   - Cursor işlemleri

3. **Network İşlemleri**:
   - Socket bağlantıları
   - HTTP istekleri
   - FTP işlemleri

4. **Sistem Kaynakları**:
   - Thread kilitleri
   - Bellek yönetimi
   - Cihaz bağlantıları

Context manager'lar, kodunuzu daha güvenli ve yönetilebilir hale getirir. Özellikle kaynak yönetimi gerektiren durumlarda kullanılması önemlidir.
