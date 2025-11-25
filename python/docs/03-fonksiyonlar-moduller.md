# Fonksiyonlar ve Modüller 🏗️

## Fonksiyonlar Nedir? 🤔

Fonksiyonlar, programlamada tekrar tekrar kullanabileceğimiz kod bloklarıdır. Günlük hayattan bir örnek verelim:
Yemek tarifi düşünün - malzemeleri alırsınız (girdiler), tarifi uygularsınız (işlem) ve sonunda yemek hazır olur (çıktı).

### 🏭 Fabrika Analojisi
Fonksiyonları bir fabrikaya benzetebiliriz:
- Hammadde alır (parametreler) - Örneğin: un, şeker, yumurta
- İşler (işlemler yapar) - Örneğin: karıştırma, pişirme
- Ürün çıkarır (return değeri) - Örneğin: pasta

```python
# Basit bir pasta yapma fonksiyonu
def pasta_yap(un, seker, yumurta):  # Hammaddeler (parametreler)
    tarif = f"{un} gram un, {seker} gram şeker ve {yumurta} adet yumurta ile"
    sonuc = f"{tarif} pasta hazır!"  # İşlem
    return sonuc  # Ürün

# Pastayı yapalım
print(pasta_yap(500, 200, 3))  
# Çıktı: 500 gram un, 200 gram şeker ve 3 adet yumurta ile pasta hazır!
```

## Fonksiyon Türleri 🔄

### 1. Parametresiz Fonksiyonlar
Hiç parametre almayan, her zaman aynı işi yapan fonksiyonlar.
Örnek: Günlük rutininizde her sabah "Günaydın!" demek gibi.

```python
def gunaydin():
    print("Günaydın! Hoş geldiniz!")

# Çağırma
gunaydin()  # Çıktı: Günaydın! Hoş geldiniz!
```

### 2. Parametreli Fonksiyonlar
Dışarıdan değer alan, bu değerlere göre işlem yapan fonksiyonlar.
Örnek: Kafede sipariş almak gibi - isim ve içecek türü alıp ona göre hazırlama.

```python
def siparis_al(musteri_adi, icecek):
    print(f"Sayın {musteri_adi}, {icecek} siparişiniz hazırlanıyor...")
    print(f"🥤 {icecek} hazır!")

# Çağırma
siparis_al("Ahmet", "Türk Kahvesi")
# Çıktı: 
# Sayın Ahmet, Türk Kahvesi siparişiniz hazırlanıyor...
# 🥤 Türk Kahvesi hazır!
```

### 3. Return Değeri Olan Fonksiyonlar
Bir değer hesaplayıp geri döndüren fonksiyonlar.
Örnek: Markette alışveriş tutarı hesaplama gibi.

```python
def alisveris_hesapla(urunler, kdv_orani=0.18):
    toplam = sum(urunler)
    kdv_tutari = toplam * kdv_orani
    genel_toplam = toplam + kdv_tutari
    return genel_toplam

# Çağırma
urun_fiyatlari = [100, 50, 75]  # TL cinsinden ürün fiyatları
tutar = alisveris_hesapla(urun_fiyatlari)
print(f"Ödemeniz gereken tutar: {tutar} TL")
# Çıktı: Ödemeniz gereken tutar: 265.0 TL
```

### 4. Varsayılan Parametreli Fonksiyonlar
Parametre verilmezse varsayılan değerleri kullanan fonksiyonlar.
Örnek: Kahvecide sipariş - boyut belirtilmezse orta boy hazırlama gibi.

```python
def kahve_hazirla(boyut="orta", sut=True, seker=0):
    detaylar = []
    detaylar.append(f"{boyut} boy")
    if sut:
        detaylar.append("sütlü")
    else:
        detaylar.append("sütsüz")
    if seker > 0:
        detaylar.append(f"{seker} şekerli")
    else:
        detaylar.append("şekersiz")
    
    return f"☕ {', '.join(detaylar)} kahveniz hazır!"

# Farklı çağırma şekilleri
print(kahve_hazirla())  
# Çıktı: ☕ orta boy, sütlü, şekersiz kahveniz hazır!

print(kahve_hazirla("büyük", False, 2))  
# Çıktı: ☕ büyük boy, sütsüz, 2 şekerli kahveniz hazır!
```

## Lambda Fonksiyonlar 🚀

### 📦 Paket Servis Analojisi
Lambda fonksiyonları, hızlı paket servisi gibidir:
- Tek seferlik kullanım - Örneğin: eve hızlı pizza siparişi
- Hızlı teslimat - Kısa ve öz kod
- Basit işlemler - Karmaşık olmayan görevler

```python
# Örnek 1: Fiyat hesaplama
# Normal fonksiyon
def kdv_hesapla(fiyat):
    return fiyat * 1.18

# Lambda versiyonu
kdv_hesapla_lambda = lambda fiyat: fiyat * 1.18

# Kullanım
fiyat = 100
print(f"Normal fonksiyon ile: {kdv_hesapla(fiyat)} TL")
print(f"Lambda fonksiyon ile: {kdv_hesapla_lambda(fiyat)} TL")

# Örnek 2: İsim formatla
isim_formatla = lambda ad, soyad: f"{ad.title()} {soyad.upper()}"
print(isim_formatla("ahmet", "yılmaz"))  # Çıktı: Ahmet YILMAZ
```

## Modüller 📚

### 📚 Kütüphane Analojisi
Modülleri bir kütüphaneye benzetebiliriz:
- Her kitap bir modül - Örneğin: matematik kitabı = math modülü
- Her bölüm bir fonksiyon - Örneğin: geometri bölümü = geometrik fonksiyonlar
- İstediğimiz kitabı ödünç alabiliriz (import) - Örneğin: math modülünü kullanma

### 1. Hazır Modüller
Python'un bize sunduğu hazır araç kutuları gibidir.

```python
# Math modülü - Matematik işlemleri için
import math

# Pi sayısı ile daire alanı hesaplama
yaricap = 5
alan = math.pi * yaricap ** 2
print(f"Dairenin alanı: {alan:.2f} birim kare")

# Karekök hesaplama
sayi = 16
karekok = math.sqrt(sayi)
print(f"{sayi} sayısının karekökü: {karekok}")

# Random modülü - Rastgele işlemler için
import random

# Zar atma simulasyonu
def zar_at():
    return random.randint(1, 6)

print("🎲 Zar atılıyor...")
print(f"Gelen sayı: {zar_at()}")

# Listeden rastgele seçim
meyveler = ["elma", "armut", "muz", "kiraz", "karpuz"]
print(f"Bugünün şanslı meyvesi: {random.choice(meyveler)}")
```

### 2. Kendi Modülümüzü Oluşturma
Kendi araç kutumuzu oluşturabiliriz. Örneğin, matematik işlemleri için:

```python
# matematik_islemler.py
def topla(a, b):
    """İki sayıyı toplar"""
    return a + b

def cikar(a, b):
    """İlk sayıdan ikinci sayıyı çıkarır"""
    return a - b

def carp(a, b):
    """İki sayıyı çarpar"""
    return a * b

def bol(a, b):
    """İlk sayıyı ikinci sayıya böler"""
    if b != 0:
        return a / b
    return "Sıfıra bölme hatası!"

# main.py
import matematik_islemler as mat

# Modülü kullanma
print(mat.topla(5, 3))   # Çıktı: 8
print(mat.carp(4, 6))    # Çıktı: 24
```

## 🎯 Ödevler

### Ödev 1: Gelişmiş Hesap Makinesi Modülü
Aşağıdaki işlemleri yapan bir hesap makinesi modülü yazın:

```python
# hesap_makinesi.py
import math

def topla(*sayilar):
    """İstenen sayıda sayıyı toplar"""
    return sum(sayilar)

def cikar(a, b):
    """İlk sayıdan ikinci sayıyı çıkarır"""
    return a - b

def carp(*sayilar):
    """İstenen sayıda sayıyı çarpar"""
    sonuc = 1
    for sayi in sayilar:
        sonuc *= sayi
    return sonuc

def bol(a, b):
    """Bölme işlemi yapar ve hata kontrolü sağlar"""
    try:
        return a / b
    except ZeroDivisionError:
        return "Sıfıra bölme hatası!"

def us_al(taban, us):
    """Üs alma işlemi yapar"""
    return taban ** us

def karekok(sayi):
    """Karekök hesaplar"""
    if sayi < 0:
        return "Negatif sayıların karekökü alınamaz!"
    return math.sqrt(sayi)

# Test
if __name__ == "__main__":
    print(f"3 + 5 + 7 = {topla(3, 5, 7)}")
    print(f"10 - 4 = {cikar(10, 4)}")
    print(f"2 * 3 * 4 = {carp(2, 3, 4)}")
    print(f"20 / 5 = {bol(20, 5)}")
    print(f"2 üzeri 3 = {us_al(2, 3)}")
    print(f"16'nın karekökü = {karekok(16)}")
```

### Ödev 2: Geometrik Şekil Hesaplayıcı
Daire, üçgen ve dikdörtgen için alan ve çevre hesaplayan bir modül yazın:

```python
# geometri.py
import math

class Daire:
    def __init__(self, yaricap):
        self.yaricap = yaricap
    
    def alan(self):
        """Dairenin alanını hesaplar"""
        return math.pi * self.yaricap ** 2
    
    def cevre(self):
        """Dairenin çevresini hesaplar"""
        return 2 * math.pi * self.yaricap

class Dikdortgen:
    def __init__(self, uzun_kenar, kisa_kenar):
        self.uzun = uzun_kenar
        self.kisa = kisa_kenar
    
    def alan(self):
        """Dikdörtgenin alanını hesaplar"""
        return self.uzun * self.kisa
    
    def cevre(self):
        """Dikdörtgenin çevresini hesaplar"""
        return 2 * (self.uzun + self.kisa)

class Ucgen:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def alan(self):
        """Üçgenin alanını Heron formülü ile hesaplar"""
        s = (self.a + self.b + self.c) / 2  # yarı çevre
        alan = math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
        return alan
    
    def cevre(self):
        """Üçgenin çevresini hesaplar"""
        return self.a + self.b + self.c

# Test
if __name__ == "__main__":
    # Daire testi
    d = Daire(5)
    print(f"Daire (r=5):")
    print(f"Alan: {d.alan():.2f}")
    print(f"Çevre: {d.cevre():.2f}")
    
    # Dikdörtgen testi
    r = Dikdortgen(4, 6)
    print(f"\nDikdörtgen (4x6):")
    print(f"Alan: {r.alan()}")
    print(f"Çevre: {r.cevre()}")
    
    # Üçgen testi
    u = Ucgen(3, 4, 5)
    print(f"\nÜçgen (3,4,5):")
    print(f"Alan: {u.alan()}")
    print(f"Çevre: {u.cevre()}")
```

## 💡 İpuçları ve Püf Noktalar

### 1. Fonksiyon İsimlendirme
İyi bir fonksiyon ismi, ne yaptığını açıkça anlatmalıdır:

```python
# ❌ KÖTÜ İsimlendirme
def f(x):
    return x * 0.18

# ✅ İYİ İsimlendirme
def kdv_hesapla(fiyat):
    """Verilen fiyat üzerinden KDV tutarını hesaplar (%18)"""
    return fiyat * 0.18
```

### 2. Docstring (Dokümantasyon) Kullanımı
Fonksiyonunuzun nasıl kullanılacağını açıklayan belgeleme:

```python
def sicaklik_donustur(derece, birim="C"):
    """
    Sıcaklık değerini Celsius ve Fahrenheit arasında dönüştürür.
    
    Parametreler:
        derece (float): Dönüştürülecek sıcaklık değeri
        birim (str): Girdi birim ("C" veya "F")
    
    Dönüş Değeri:
        float: Dönüştürülmüş sıcaklık değeri
        
    Örnek:
        >>> sicaklik_donustur(32, "F")
        0.0  # 32°F = 0°C
        >>> sicaklik_donustur(100, "C")
        212.0  # 100°C = 212°F
    """
    if birim.upper() == "C":
        return (derece * 9/5) + 32  # Celsius'tan Fahrenheit'a
    elif birim.upper() == "F":
        return (derece - 32) * 5/9  # Fahrenheit'tan Celsius'a
    else:
        return "Geçersiz birim! Lütfen 'C' veya 'F' kullanın."

# Test
print(f"32°F = {sicaklik_donustur(32, 'F'):.1f}°C")
print(f"100°C = {sicaklik_donustur(100, 'C'):.1f}°F")
```

### 3. Scope (Kapsam) Kavramı
Değişkenlerin erişilebilirlik alanı:

```python
# Global değişken (evin bahçesi gibi - herkes erişebilir)
toplam_ziyaretci = 0

def ziyaretci_sayisi_artir():
    global toplam_ziyaretci  # Global değişkeni kullanacağımızı belirtiyoruz
    toplam_ziyaretci += 1
    print(f"Yeni ziyaretçi! Toplam: {toplam_ziyaretci}")

def gunluk_ziyaretci():
    ziyaretci = 0  # Yerel değişken (evin içi gibi - sadece bu fonksiyon kullanabilir)
    ziyaretci += 1
    print(f"Bugünkü ziyaretçi: {ziyaretci}")

# Test
ziyaretci_sayisi_artir()  # Çıktı: Yeni ziyaretçi! Toplam: 1
ziyaretci_sayisi_artir()  # Çıktı: Yeni ziyaretçi! Toplam: 2
gunluk_ziyaretci()        # Çıktı: Bugünkü ziyaretçi: 1
gunluk_ziyaretci()        # Çıktı: Bugünkü ziyaretçi: 1 (her çağrıda sıfırlanır)
```

## 📝 Alıştırmalar

### 1. Faktöriyel Hesaplama
Bir sayının faktöriyelini hesaplayan fonksiyon:

```python
def faktoriyel(n):
    """
    Verilen sayının faktöriyelini hesaplar.
    Örnek: 5! = 5 * 4 * 3 * 2 * 1 = 120
    """
    if n < 0:
        return "Negatif sayıların faktöriyeli hesaplanamaz!"
    if n == 0 or n == 1:
        return 1
    
    sonuc = 1
    for i in range(2, n + 1):
        sonuc *= i
        print(f"{i} ile çarpılıyor: {sonuc}")
    return sonuc

# Test
sayi = 5
print(f"\n{sayi}! = {faktoriyel(sayi)}")
```

### 2. Palindrom Kontrolü
Bir metnin palindrom olup olmadığını kontrol eden fonksiyon:

```python
def palindrom_mu(metin):
    """
    Verilen metnin palindrom olup olmadığını kontrol eder.
    Palindrom: Tersten okunuşu da aynı olan kelime/cümle
    Örnek: "ey edip adanada pide ye"
    """
    # Metni temizle (boşlukları kaldır, küçük harfe çevir)
    temiz_metin = "".join(metin.lower().split())
    
    # Metni tersten yazıp karşılaştır
    tersten = temiz_metin[::-1]
    
    # Sonucu detaylı açıklamayla döndür
    if temiz_metin == tersten:
        return f"✅ '{metin}' bir palindromdur!\nDüz: {temiz_metin}\nTers: {tersten}"
    else:
        return f"❌ '{metin}' bir palindrom değildir.\nDüz: {temiz_metin}\nTers: {tersten}"

# Test
ornekler = [
    "ey edip adanada pide ye",
    "kazak",
    "merhaba"
]

for ornek in ornekler:
    print(f"\nTest: {ornek}")
    print(palindrom_mu(ornek))
```

### 3. Sayı Tahmin Oyunu Modülü
Sayı tahmin oyununu modüler hale getiren bir örnek:

```python
# tahmin_oyunu.py
import random

class SayiTahminOyunu:
    def __init__(self, min_sayi=1, max_sayi=100, max_deneme=10):
        self.min_sayi = min_sayi
        self.max_sayi = max_sayi
        self.max_deneme = max_deneme
        self.gizli_sayi = None
        self.deneme_sayisi = 0
        self.oyun_bitti = False
    
    def yeni_oyun(self):
        """Yeni bir oyun başlatır"""
        self.gizli_sayi = random.randint(self.min_sayi, self.max_sayi)
        self.deneme_sayisi = 0
        self.oyun_bitti = False
        return f"🎮 {self.min_sayi} ile {self.max_sayi} arasında bir sayı tuttum!"
    
    def tahmin_et(self, tahmin):
        """Kullanıcının tahminini kontrol eder"""
        if self.oyun_bitti:
            return "❌ Oyun zaten bitti! Yeni oyun başlatmak için .yeni_oyun()"
        
        self.deneme_sayisi += 1
        
        if tahmin == self.gizli_sayi:
            self.oyun_bitti = True
            return f"🎉 Tebrikler! {self.deneme_sayisi}. denemede bildiniz!"
        
        if self.deneme_sayisi >= self.max_deneme:
            self.oyun_bitti = True
            return f"❌ Üzgünüm, deneme hakkınız bitti! Sayı: {self.gizli_sayi}"
        
        ipucu = "⬆️ Daha büyük" if tahmin < self.gizli_sayi else "⬇️ Daha küçük"
        return f"{ipucu} bir sayı deneyin! (Deneme: {self.deneme_sayisi}/{self.max_deneme})"

# Test
if __name__ == "__main__":
    oyun = SayiTahminOyunu(1, 50, 5)  # 1-50 arası, 5 deneme hakkı
    print(oyun.yeni_oyun())
    
    # Örnek oyun akışı
    print(oyun.tahmin_et(25))  # İlk tahmin
    print(oyun.tahmin_et(38))  # İkinci tahmin
    print(oyun.tahmin_et(42))  # Üçüncü tahmin
```

## 🤔 Sık Sorulan Sorular

1. **Fonksiyon ve Modül arasındaki fark nedir?**
   - Fonksiyon: Belirli bir görevi yerine getiren kod bloğu
   - Modül: Birbiriyle ilgili fonksiyonları bir arada tutan dosya

2. **Global ve yerel değişkenler ne zaman kullanılmalı?**
   - Global: Programın her yerinde kullanılacak sabitler için
   - Yerel: Sadece fonksiyon içinde geçici olarak ihtiyaç duyulan değişkenler için

3. **Lambda fonksiyonları ne zaman kullanmalıyım?**
   - Basit, tek satırlık işlemler için
   - Geçici olarak ihtiyaç duyulan fonksiyonlar için
   - Liste işlemlerinde (map, filter, vb.)

4. **Bir modülü nasıl test edebilirim?**
   ```python
   if __name__ == "__main__":
       # Test kodları buraya
   ```
   Bu yapı, modül doğrudan çalıştırıldığında test kodlarının çalışmasını sağlar.

## 📚 Faydalı Kaynaklar

1. Python Resmi Dokümantasyonu: [docs.python.org](https://docs.python.org)
2. Python Modül İndeksi: [pypi.org](https://pypi.org)
3. Online Python Editörü: [repl.it](https://repl.it)
4. Python Öğrenme Kaynakları: [python.org/about/gettingstarted](https://www.python.org/about/gettingstarted/)
