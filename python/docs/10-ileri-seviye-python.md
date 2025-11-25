# İleri Seviye Python Konuları 🚀

## Dekoratörler (Decorators) 🎭

### Dekoratör Nedir? 🤔
Dekoratörler, bir fonksiyonu değiştirmeden ona yeni özellikler eklememizi sağlayan özel fonksiyonlardır. 
Günlük hayattan bir örnekle açıklayalım:

**Kafe Analojisi:**
- Normal kahve: Temel fonksiyon
- Süt ekleme: Bir dekoratör
- Şurup ekleme: Başka bir dekoratör
- Krema ekleme: Üçüncü bir dekoratör

```python
# Basit bir dekoratör örneği
def zaman_olc(fonksiyon):
    def wrapper(*args, **kwargs):
        import time
        baslangic = time.time()
        
        sonuc = fonksiyon(*args, **kwargs)  # Asıl fonksiyonu çalıştır
        
        bitis = time.time()
        print(f"{fonksiyon.__name__} fonksiyonu {bitis - baslangic:.4f} saniye sürdü")
        return sonuc
    return wrapper

# Dekoratörü kullanma
@zaman_olc
def buyuk_liste_olustur():
    return list(range(1000000))

# Test edelim
liste = buyuk_liste_olustur()  # Fonksiyonun çalışma süresini gösterir
```

## Generators (Üreteçler) 🌱

### Generator Nedir? 
Generatorlar, büyük veri setleriyle çalışırken belleği verimli kullanmamızı sağlayan özel fonksiyonlardır.

**Fabrika Bandı Analojisi:**
- Normal fonksiyon: Tüm ürünleri depoda bekletir
- Generator: Ürünleri talep edildikçe üretir

```python
# Normal fonksiyon vs Generator
def normal_kareler(n):
    return [i * i for i in range(n)]  # Tüm listeyi bellekte tutar

def generator_kareler(n):
    for i in range(n):
        yield i * i  # Her seferinde bir değer üretir

# Kullanım farkı
normal = normal_kareler(1000000)    # Hemen 1 milyon sayı oluşturur
generator = generator_kareler(1000000)  # Hiçbir sayı oluşturmaz

# Generator'dan değer alma
print(next(generator))  # 0 (ilk değer)
print(next(generator))  # 1 (ikinci değer)
```

## Context Managers (Bağlam Yöneticileri) 🔒

### Context Manager Nedir?
Kaynakların (dosya, veritabanı bağlantısı vb.) güvenli bir şekilde açılıp kapanmasını sağlar.

**Otel Odası Analojisi:**
- Giriş yaparken anahtar alırsınız (\_\_enter\_\_)
- Çıkış yaparken anahtarı teslim edersiniz (\_\_exit\_\_)

```python
# Kendi Context Manager'ımızı oluşturma
class DosyaYoneticisi:
    def __init__(self, dosya_adi, mod):
        self.dosya_adi = dosya_adi
        self.mod = mod
        self.dosya = None
    
    def __enter__(self):
        self.dosya = open(self.dosya_adi, self.mod)
        return self.dosya
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.dosya:
            self.dosya.close()

# Kullanımı
with DosyaYoneticisi("test.txt", "w") as dosya:
    dosya.write("Merhaba Dünya!")  # Dosya otomatik kapanır
```

## Lambda Fonksiyonları 🎯

### Lambda Nedir?
Tek satırlık, isimsiz fonksiyonlardır. Basit işlemler için kullanışlıdır.

```python
# Normal fonksiyon vs Lambda
def kare_al(x):
    return x * x

kare_lambda = lambda x: x * x

# Kullanım
print(kare_al(5))      # 25
print(kare_lambda(5))  # 25

# Lambda'nın yaygın kullanımı
sayilar = [1, 5, 2, 8, 3]
sirali = sorted(sayilar, key=lambda x: x)  # Küçükten büyüğe sırala
```

## Map, Filter ve Reduce 🔄

### Fonksiyonel Programlama Araçları
Bu fonksiyonlar, listeleri işlemek için güçlü araçlardır.

```python
from functools import reduce

# 1. Map: Her elemana fonksiyon uygular
sayilar = [1, 2, 3, 4, 5]
kareler = list(map(lambda x: x*x, sayilar))
print(kareler)  # [1, 4, 9, 16, 25]

# 2. Filter: Koşulu sağlayan elemanları filtreler
cift_sayilar = list(filter(lambda x: x % 2 == 0, sayilar))
print(cift_sayilar)  # [2, 4]

# 3. Reduce: Elemanları tek bir değere indirger
toplam = reduce(lambda x, y: x + y, sayilar)
print(toplam)  # 15 (1+2+3+4+5)
```

## Property Dekoratörü 🏠

### Property Nedir?
Sınıf değişkenlerine güvenli erişim sağlar.

```python
class Dikdortgen:
    def __init__(self, genislik, yukseklik):
        self._genislik = genislik
        self._yukseklik = yukseklik
    
    @property
    def genislik(self):
        return self._genislik
    
    @genislik.setter
    def genislik(self, deger):
        if deger > 0:
            self._genislik = deger
        else:
            raise ValueError("Genişlik pozitif olmalı!")
    
    @property
    def alan(self):
        return self._genislik * self._yukseklik

# Kullanımı
d = Dikdortgen(5, 3)
print(d.alan)       # 15
d.genislik = 10    # Setter çalışır
print(d.alan)      # 30
# d.genislik = -5  # ValueError: Genişlik pozitif olmalı!
```

## Çok İş Parçacıklı Programlama (Threading) 🔄

### Thread Nedir?
Aynı anda birden fazla işi yapabilmemizi sağlar.

**Restoran Analojisi:**
- Tek thread: Bir garson tüm masalara bakıyor
- Çok thread: Her masaya ayrı garson bakıyor

```python
import threading
import time

def uzun_islem(isim, sure):
    print(f"{isim} başladı...")
    time.sleep(sure)  # İşlem simülasyonu
    print(f"{isim} bitti!")

# Thread'leri oluştur
t1 = threading.Thread(target=uzun_islem, args=("İşlem 1", 2))
t2 = threading.Thread(target=uzun_islem, args=("İşlem 2", 3))

# Thread'leri başlat
t1.start()
t2.start()

# Thread'lerin bitmesini bekle
t1.join()
t2.join()
```

## Asenkron Programlama (async/await) ⚡

### Asenkron Nedir?
İşlemlerin eş zamanlı yürütülmesini sağlar, özellikle I/O işlemlerinde faydalıdır.

```python
import asyncio

async def bekle_ve_yaz(isim, saniye):
    print(f"{isim} başladı...")
    await asyncio.sleep(saniye)  # Asenkron bekleme
    print(f"{isim} bitti!")
    return f"{isim} tamamlandı!"

async def main():
    # Birden fazla görevi eş zamanlı çalıştır
    gorevler = [
        bekle_ve_yaz("Görev 1", 2),
        bekle_ve_yaz("Görev 2", 1),
        bekle_ve_yaz("Görev 3", 3)
    ]
    sonuclar = await asyncio.gather(*gorevler)
    print(sonuclar)

# Asenkron programı çalıştır
asyncio.run(main())
```

## 🎯 Ödevler

### Ödev 1: Performans Ölçüm Dekoratörü
Fonksiyonların çalışma süresini ve bellek kullanımını ölçen bir dekoratör yazın.

### Ödev 2: Dosya İzleme Generator'ı
Bir log dosyasını sürekli izleyen ve yeni eklenen satırları yield eden bir generator yazın.

## 💡 İpuçları ve Püf Noktalar

1. **Dekoratör Zincirleme**
```python
@dekorator1
@dekorator2
def fonksiyon():
    pass
```

2. **Generator Expression**
```python
# Liste yerine generator kullan
sayilar = (x * x for x in range(1000000))  # Bellek dostu
```

3. **Context Manager ile Kaynak Yönetimi**
```python
from contextlib import contextmanager

@contextmanager
def dosya_yonetici(dosya_adi, mod):
    dosya = open(dosya_adi, mod)
    try:
        yield dosya
    finally:
        dosya.close()
``` 