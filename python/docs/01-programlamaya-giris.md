# Programlamaya Giriş 🚀

## Programlama Nedir? 🤔

Programlama, bilgisayara ne yapması gerektiğini söyleme sanatıdır. Tıpkı bir yemek tarifi gibi, 
bilgisayara adım adım talimatlar veririz. Bu talimatlar sayesinde bilgisayar bizim istediğimiz 
işlemleri yapar.

### 🏠 Ev Temizliği Analojisi
Programlamayı daha iyi anlamak için günlük hayattan bir örnek verelim. 
Bir robota ev temizliği yaptırmak istediğinizi düşünün. Ona şu adımları söylersiniz:

1. Yerleri süpür
   - Önce büyük parçaları topla
   - Sonra elektrik süpürgesi ile temizle
2. Tozları al
   - Yüksek yüzeylerden başla
   - Aşağıya doğru in
3. Yerleri paspasla
   - Önce paspası ıslatıp sık
   - Temiz yerden kirli yere doğru ilerle

İşte programlama da böyledir! Bilgisayara adım adım, detaylı ve net talimatlar veririz.
Bilgisayar bu talimatları aynen uygular.

## Temel Kavramlar 📚

### 1. Değişkenler (Variables)
Değişkenleri günlük hayattan bir örnekle açıklayalım. Değişkenler, posta kutuları gibidir:
- Her kutunun bir adresi (ismi) vardır: Örneğin "Ahmet'in kutusu"
- İçine bir şey koyabilirsiniz (değer): Mektup, paket vb.
- İçindekini istediğiniz zaman değiştirebilirsiniz: Eski mektubu alıp yenisini koyabilirsiniz

```python
# Posta kutularımızı oluşturalım
isim = "Ahmet"        # Metin kutusu: İçinde "Ahmet" yazan bir not var
yas = 25              # Sayı kutusu: İçinde 25 sayısı var
ogrenci_mi = True     # Evet/Hayır kutusu: İçinde "Evet" bilgisi var

# Kutuların içeriğini değiştirebiliriz
isim = "Mehmet"       # Artık kutuda "Mehmet" yazıyor
yas = 26             # Yaş 26 olarak güncellendi
```

### 2. Veri Tipleri (Data Types)
Günlük hayatta farklı eşyaları nasıl farklı kutularda saklıyorsak, 
programlamada da farklı türdeki verileri farklı "kutularda" saklarız:

- 📝 Metin (String): 
  - Tırnak içinde yazılır: "Merhaba", "Python"
  - İsimler, adresler, mesajlar için kullanılır
  
- 🔢 Tam Sayı (Integer): 
  - Nokta içermeyen sayılar: 1, 42, -7
  - Yaş, adet, sıra numarası için kullanılır
  
- 🎯 Ondalıklı Sayı (Float): 
  - Nokta içeren sayılar: 3.14, 2.5
  - Boy, kilo, sıcaklık için kullanılır
  
- ✅ Mantıksal (Boolean): 
  - Sadece iki değer alır: True (Doğru), False (Yanlış)
  - Evet/Hayır soruları için kullanılır

```python
# Her veri tipine uygun örnekler
kitap_adi = "Python'a Giriş"    # Metin: Kitap adı
sayfa_sayisi = 300              # Tam sayı: Toplam sayfa
kitap_puani = 4.5               # Ondalıklı: Değerlendirme puanı
stokta_mi = True                # Mantıksal: Stok durumu

# Değerleri kullanma
print(f"'{kitap_adi}' kitabı {sayfa_sayisi} sayfadır.")
print(f"Kitabın puanı: {kitap_puani}/5.0")
print(f"Stokta mı?: {'Evet' if stokta_mi else 'Hayır'}")
```

### 3. Operatörler (Operators)
Operatörleri günlük hayattaki matematik işlemlerine benzetebiliriz:

- ➕ Toplama (+): 
  - İki sayıyı toplar: 5 + 3 = 8
  - Metinleri birleştirir: "Merhaba" + " Dünya" = "Merhaba Dünya"

- ➖ Çıkarma (-):
  - Bir sayıdan diğerini çıkarır: 10 - 4 = 6

- ✖️ Çarpma (*):
  - İki sayıyı çarpar: 4 * 3 = 12
  - Metni tekrarlar: "Ha" * 3 = "HaHaHa"

- ➗ Bölme (/):
  - Bir sayıyı diğerine böler: 15 / 3 = 5.0

```python
# Günlük hayattan hesaplama örnekleri
elma = 5              # Elimizde 5 elma var
armut = 3            # 3 armut aldık
toplam_meyve = elma + armut    # Toplam meyve sayısı: 8

# Alışveriş hesabı
elma_fiyati = 2.5     # Her elma 2.5 TL
toplam_fiyat = elma * elma_fiyati  # 5 elma: 12.5 TL

# Metin işlemleri
mesaj = "Ha" * 3     # "HaHaHa" - Gülme efekti
```

## İlk Programımız: Merhaba Dünya! 👋

Programlamaya başlarken yazılan ilk program genellikle "Merhaba Dünya!" programıdır.
Bu, programlamanın "Bismillah"ı gibidir:

```python
# Ekrana "Merhaba Dünya!" yazdıran basit bir program
print("Merhaba Dünya!")

# Biraz daha geliştirelim
isim = input("Adınız nedir? ")
print(f"Merhaba {isim}! Python dünyasına hoş geldiniz!")
```

## Pratik Alıştırma: Kişisel Bilgi Kartı 📇

Bu alıştırmada, farklı veri tiplerini kullanarak bir kişinin bilgilerini saklayıp 
görüntüleyeceğiz:

```python
# Kişisel bilgileri değişkenlerde saklayalım
ad = "Ayşe"           # Metin (String)
soyad = "Yılmaz"      # Metin (String)
yas = 20              # Tam sayı (Integer)
boy = 1.65            # Ondalıklı sayı (Float)
ogrenci_mi = True     # Mantıksal (Boolean)

# Bilgileri düzenli bir şekilde ekrana yazdıralım
print("╔═══════════════════════╗")
print("║   Kişisel Bilgi Kartı ║")
print("╠═══════════════════════╣")
print(f"║ Ad: {ad:<15} ║")
print(f"║ Soyad: {soyad:<12} ║")
print(f"║ Yaş: {yas:<14} ║")
print(f"║ Boy: {boy:<14} ║")
print(f"║ Öğrenci: {'Evet' if ogrenci_mi else 'Hayır':<11} ║")
print("╚═══════════════════════╝")
```

## 🎯 Ödev 1: Hesap Makinesi
Günlük hayatta kullandığımız hesap makinesi gibi çalışan bir program yazalım:

1. Kullanıcıdan iki sayı alın
2. Dört işlemi (toplama, çıkarma, çarpma, bölme) yapın
3. Sonuçları düzenli bir şekilde gösterin

### 💡 İpucu:
```python
# Kullanıcıdan sayıları alalım
print("=== Basit Hesap Makinesi ===")
sayi1 = float(input("1. sayıyı girin: "))  # float kullanıyoruz çünkü ondalıklı sayı girebilir
sayi2 = float(input("2. sayıyı girin: "))

# İşlemleri yapalım
toplam = sayi1 + sayi2
fark = sayi1 - sayi2
carpim = sayi1 * sayi2
bolum = sayi1 / sayi2 if sayi2 != 0 else "Tanımsız"  # 0'a bölme kontrolü

# Sonuçları gösterelim
print("\n=== Sonuçlar ===")
print(f"{sayi1} + {sayi2} = {toplam}")
print(f"{sayi1} - {sayi2} = {fark}")
print(f"{sayi1} × {sayi2} = {carpim}")
print(f"{sayi1} ÷ {sayi2} = {bolum}")
```

## 🎯 Ödev 2: Sıcaklık Dönüştürücü
Günlük hayatta karşılaştığımız sıcaklık birimlerini dönüştüren bir program yazalım:

```python
# Celsius'tan Fahrenheit'a dönüşüm
print("=== Sıcaklık Dönüştürücü ===")
celsius = float(input("Celsius sıcaklığı girin: "))

# Dönüşüm formülü: °F = °C × 9/5 + 32
fahrenheit = (celsius * 9/5) + 32

# Sonucu gösterelim
print(f"\n{celsius}°C = {fahrenheit}°F")

# Bazı referans noktaları
print("\nBilgi:")
print("Su kaynama: 100°C = 212°F")
print("Vücut sıcaklığı: 36.5°C = 97.7°F")
print("Su donma: 0°C = 32°F")
```

## 🤔 Sık Sorulan Sorular

1. **S: Programlama öğrenmek için matematik şart mı?**
   C: Temel matematik bilgisi yeterlidir. Önemli olan mantıksal düşünme yeteneğidir.
   Örneğin:
   - Toplama, çıkarma, çarpma, bölme
   - Basit yüzde hesapları
   - Temel mantık (VE, VEYA, DEĞİL)

2. **S: Hangi programlama dili ile başlamalıyım?**
   C: Python, öğrenmesi kolay ve yaygın kullanılan bir dildir. Başlangıç için idealdir çünkü:
   - Okunması kolay, İngilizce cümlelere benzer yazım
   - Geniş kütüphane desteği
   - Büyük ve yardımsever topluluk
   - Birçok alanda kullanılabilir (web, veri bilimi, yapay zeka)

3. **S: Ne kadar sürede öğrenebilirim?**
   C: Düzenli çalışmayla 2-3 ay içinde temel seviyeye ulaşabilirsiniz.
   Önerilen çalışma planı:
   - Her gün en az 1 saat pratik
   - Haftada 2-3 küçük proje
   - Düzenli tekrar ve not tutma

## 📝 Notlar ve Tavsiyeler

1. **Programlama Öğrenme Süreci**
   - Programlama öğrenmek bir maraton, sprint değildir
   - Her gün az da olsa pratik yapmak, bir günde çok çalışmaktan daha iyidir
   - Başkalarının kodlarını okumak da öğrenmeye yardımcı olur

2. **Hata Yapmaktan Korkmayın**
   - Her hata bir öğrenme fırsatıdır
   - Hata mesajları size neyin yanlış olduğunu söyler
   - Deneme-yanılma programlamanın doğal bir parçasıdır

3. **Pratik Önerileri**
   - Küçük projelerle başlayın
   - Her öğrendiğiniz konuyu not alın
   - Öğrendiklerinizi başkalarına anlatmaya çalışın
   - Online kaynakları ve toplulukları takip edin 