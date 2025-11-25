# Kontrol Yapıları ve Döngüler 🎮

## Karar Yapıları (if-elif-else) 🤔

Programlamada karar yapıları, programın farklı durumlar için farklı işlemler yapmasını sağlar.
Günlük hayatta sürekli karar veririz: "Yağmur yağıyorsa şemsiye al", "Acıktıysan yemek ye" gibi.
İşte programlamada da benzer şekilde koşullara göre kararlar veririz.

### 🚦 Trafik Lambası Analojisi
Trafik lambasını düşünün. Sürücüler ışığın rengine göre karar verir:
- Kırmızı ışık yandığında: Durursunuz (Kural: if ışık kırmızı ise DUR)
- Sarı ışık yandığında: Hazırlanırsınız (Kural: else if ışık sarı ise HAZIRLAN)
- Yeşil ışık yandığında: Geçersiniz (Kural: else GEÇ)

İşte programlamada if-elif-else yapısı da böyle çalışır!

```python
# Trafik lambası örneği
isik = "kırmızı"

# Işığın rengine göre ne yapacağımıza karar veriyoruz
if isik == "kırmızı":    # Eğer ışık kırmızı ise
    print("DUR!")        # Dur komutu verilir
elif isik == "sarı":     # Değilse, eğer ışık sarı ise
    print("HAZIRLAN!")   # Hazırlan komutu verilir
else:                    # Hiçbiri değilse (yani yeşil ise)
    print("GEÇ!")        # Geç komutu verilir

# Daha gerçekçi bir örnek
hiz = 60
isik = "sarı"
mesafe = 20

if isik == "kırmızı":
    print("DUR!")
elif isik == "sarı":
    if mesafe < 10 and hiz < 50:  # Yakınsak ve yavaşsak
        print("DİKKATLE GEÇ!")
    else:
        print("YAVAŞLA VE DUR!")
else:
    if hiz > 70:
        print("HIZ LİMİTİNİ AŞMAYIN!")
    else:
        print("GEÇEBİLİRSİNİZ")
```

### 🎯 Pratik: Not Hesaplama
Bir öğrencinin notuna göre harf notu verme örneği:

```python
# Not değerini alalım
not_degeri = 85

# Not aralıklarına göre harf notu belirleyelim
if not_degeri >= 90:    # 90 ve üzeri
    harf = "AA"
    durum = "Harika"
elif not_degeri >= 80:  # 80-89 arası
    harf = "BA"
    durum = "Çok iyi"
elif not_degeri >= 70:  # 70-79 arası
    harf = "BB"
    durum = "İyi"
elif not_degeri >= 60:  # 60-69 arası
    harf = "CC"
    durum = "Orta"
else:                   # 60'ın altı
    harf = "FF"
    durum = "Başarısız"

# Sonucu yazdıralım
print(f"Not: {not_degeri}")
print(f"Harf Notu: {harf}")
print(f"Durum: {durum}")

# Geçti/Kaldı durumu
if not_degeri >= 60:
    print("✅ Dersten geçtiniz!")
else:
    print("❌ Dersten kaldınız.")
```

## Döngüler (Loops) 🔄

Döngüler, aynı işlemi tekrar tekrar yapmamızı sağlayan yapılardır. 
Günlük hayattan örnekler:
- Spor yaparken 10 şınav çekme
- Her sabah aynı rutini tekrarlama
- Bir kitabın tüm sayfalarını okuma

### 🎠 Atlıkarınca Analojisi
Döngüleri bir atlıkarıncaya benzetebiliriz:
- For döngüsü: "5 tur at ve dur"
  - Önceden kaç kere döneceğini biliyoruz
  - Her turda ne yapacağımız belli
  
- While döngüsü: "Birileri binmek istediği sürece dön"
  - Ne kadar döneceğini baştan bilmiyoruz
  - Bir koşula bağlı olarak dönüyor

### 1. For Döngüsü
Belirli sayıda tekrar gereken durumlar için kullanılır:

```python
# 1'den 5'e kadar sayıları yazdırma
print("--- 1'den 5'e Kadar Sayılar ---")
for sayi in range(1, 6):  # 1'den 5'e kadar (5 dahil)
    print(f"Sayı: {sayi}")

# Bir listedeki meyveleri yazdırma
print("\n--- Meyve Listesi ---")
meyveler = ["elma", "armut", "muz", "kiraz"]
for meyve in meyveler:  # Listedeki her meyve için
    print(f"• {meyve}")

# Çarpım tablosu örneği
print("\n--- 5'in Çarpım Tablosu ---")
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")
```

### 2. While Döngüsü
Bir koşul sağlandığı sürece tekrar eden durumlar için kullanılır:

```python
# Geri sayım örneği
print("--- Geri Sayım ---")
sayac = 5
while sayac > 0:  # sayac 0'dan büyük olduğu sürece
    print(f"Kalan süre: {sayac} saniye")
    sayac -= 1    # sayac'ı 1 azalt
print("Süre doldu! 🔔")

# Şifre kontrolü örneği
print("\n--- Şifre Kontrolü ---")
dogru_sifre = "1234"
deneme_hakki = 3

while deneme_hakki > 0:
    sifre = input(f"Şifreyi giriniz (Kalan hak: {deneme_hakki}): ")
    
    if sifre == 'q':
        print("Programdan çıkılıyor...")
        break
    elif sifre == dogru_sifre:
        print("✅ Şifre doğru! Hoş geldiniz!")
        break
    else:
        deneme_hakki -= 1
        if deneme_hakki > 0:
            print(f"❌ Hatalı şifre. {deneme_hakki} hakkınız kaldı.")
        else:
            print("❌ Hesabınız kilitlendi!")
```

## Break ve Continue 🚦

### 🎮 Oyun Analojisi
Bu komutları bir video oyununa benzetebiliriz:
- Break: Oyunu tamamen bitirmek (Örnek: "Game Over" ekranı)
- Continue: Mevcut bölümü atlayıp bir sonrakine geçmek (Örnek: "Skip Level")

```python
# Break örneği: Sayı tahmin oyunu
print("--- Sayı Tahmin Oyunu ---")
from random import randint
gizli_sayi = randint(1, 100)
tahmin_hakki = 5

while tahmin_hakki > 0:
    print(f"\nKalan hak: {tahmin_hakki}")
    tahmin = int(input("1-100 arası bir sayı tahmin edin: "))
    
    if tahmin == gizli_sayi:
        print(f"🎉 Tebrikler! {6-tahmin_hakki}. denemede bildiniz!")
        break
    elif tahmin < gizli_sayi:
        print("⬆️ Daha büyük bir sayı deneyin")
    else:
        print("⬇️ Daha küçük bir sayı deneyin")
    
    tahmin_hakki -= 1
    if tahmin_hakki == 0:
        print(f"\n❌ Hakkınız bitti! Gizli sayı: {gizli_sayi}")

# Continue örneği: Çift sayıları atlama
print("\n--- Tek Sayılar ---")
for i in range(1, 6):
    if i % 2 == 0:  # Sayı çift ise
        continue    # Döngünün başına dön
    print(f"Sayı: {i}")
```

## 🎯 Ödevler

### Ödev 1: Çarpım Tablosu
1'den 10'a kadar olan sayıların çarpım tablosunu oluşturun:

```python
print("=== Çarpım Tablosu ===")
# Başlık satırı
print("   ", end="")
for i in range(1, 11):
    print(f"{i:3}", end="")
print("\n" + "-" * 43)

# Çarpım tablosu
for i in range(1, 11):
    print(f"{i:2} |", end="")
    for j in range(1, 11):
        print(f"{i*j:3}", end="")
    print()  # Alt satıra geç
```

### Ödev 2: ATM Simülasyonu
Basit bir ATM programı yazın:

```python
bakiye = 1000  # Başlangıç bakiyesi

while True:
    print("\n=== Mini ATM ===")
    print("1. Bakiye Sorgulama")
    print("2. Para Çekme")
    print("3. Para Yatırma")
    print("4. Çıkış")
    
    secim = input("\nYapmak istediğiniz işlemi seçin (1-4): ")
    
    if secim == "1":
        print(f"\nMevcut bakiyeniz: {bakiye} TL")
    
    elif secim == "2":
        miktar = float(input("Çekmek istediğiniz miktar: "))
        if miktar > bakiye:
            print("❌ Yetersiz bakiye!")
        else:
            bakiye -= miktar
            print(f"✅ {miktar} TL çekildi. Yeni bakiye: {bakiye} TL")
    
    elif secim == "3":
        miktar = float(input("Yatırmak istediğiniz miktar: "))
        bakiye += miktar
        print(f"✅ {miktar} TL yatırıldı. Yeni bakiye: {bakiye} TL")
    
    elif secim == "4":
        print("İyi günler! Yine bekleriz...")
        break
    
    else:
        print("❌ Geçersiz işlem!")
    
    devam = input("\nBaşka işlem yapmak ister misiniz? (e/h): ")
    if devam.lower() != 'e':
        print("İyi günler! Yine bekleriz...")
        break
```

### Ödev 3: Sayı Tahmin Oyunu
1. Bilgisayar 1-100 arası rastgele bir sayı tutsun
2. Kullanıcı bu sayıyı tahmin etmeye çalışsın
3. Her tahminde "Daha büyük" veya "Daha küçük" şeklinde ipucu verin
4. Kaç denemede bildiğini gösterin

```python
from random import randint

print("=== Sayı Tahmin Oyunu ===")
print("1-100 arasında bir sayı tuttum.")
print("Tahmin edebilir misin?\n")

gizli_sayi = randint(1, 100)
tahmin_sayisi = 0
en_iyi_skor = float('inf')

while True:
    tahmin = int(input("Tahmininiz: "))
    tahmin_sayisi += 1
    
    if tahmin == gizli_sayi:
        print(f"\n🎉 Tebrikler! {tahmin_sayisi} denemede bildiniz!")
        if tahmin_sayisi < en_iyi_skor:
            en_iyi_skor = tahmin_sayisi
            print("🏆 Yeni rekor!")
        break
    elif tahmin < gizli_sayi:
        print("⬆️ Daha büyük bir sayı deneyin")
    else:
        print("⬇️ Daha küçük bir sayı deneyin")
```

## 💡 İpuçları ve Püf Noktalar

1. **İç İçe Yapılar**
Karar yapıları ve döngüler iç içe kullanılabilir:

```python
# İç içe if-else örneği
print("=== Kullanıcı Girişi ===")
kullanici_adi = "admin"
sifre = "1234"
rol = "yonetici"

if kullanici_adi == "admin":
    if sifre == "1234":
        print("✅ Giriş başarılı!")
        if rol == "yonetici":
            print("🔑 Yönetici paneline yönlendiriliyorsunuz...")
        else:
            print("👤 Kullanıcı paneline yönlendiriliyorsunuz...")
    else:
        print("❌ Hatalı şifre!")
else:
    print("❌ Kullanıcı bulunamadı!")
```

2. **Döngü İpuçları**
Python'da döngüleri daha etkili kullanmanın yolları:

```python
# range() fonksiyonunun farklı kullanımları
print("--- Range Örnekleri ---")
print("0'dan 5'e kadar:", list(range(6)))          # [0,1,2,3,4,5]
print("2'den 8'e kadar:", list(range(2, 9)))       # [2,3,4,5,6,7,8]
print("0'dan 10'a 2'şer:", list(range(0, 11, 2)))  # [0,2,4,6,8,10]

# enumerate() ile index takibi
print("\n--- Meyve Listesi (Numaralı) ---")
meyveler = ["elma", "armut", "muz"]
for index, meyve in enumerate(meyveler, 1):
    print(f"{index}. {meyve}")
```

## 🤔 Sık Yapılan Hatalar

1. **Sonsuz Döngü**
Döngünün hiç bitmemesi durumu:

```python
# HATALI - Sonsuz döngü
# while True:
#     print("Bu mesaj sonsuza kadar yazılır!")

# DOĞRU - Çıkış koşulu ile
sayac = 0
while sayac < 5:
    print(f"Sayaç: {sayac}")
    sayac += 1  # Sayacı artırmayı unutmayın!
```

2. **İndentasyon (Girintileme) Hataları**
Python'da girintiler çok önemlidir:

```python
# HATALI
# if sayi > 0:
# print("Pozitif")  # IndentationError

# DOĞRU
sayi = 5
if sayi > 0:
    print("Pozitif")  # Doğru girintileme
    if sayi % 2 == 0:
        print("Ve çift sayı")  # İç içe girintileme
```

## 📝 Alıştırmalar

1. **Basit Hesap Makinesi**
Dört işlem yapabilen bir hesap makinesi:

```python
print("=== Hesap Makinesi ===")

while True:
    print("\n1. ➕ Toplama")
    print("2. ➖ Çıkarma")
    print("3. ✖️ Çarpma")
    print("4. ➗ Bölme")
    print("5. 🚪 Çıkış")
    
    secim = input("\nİşlem seçin (1-5): ")
    
    if secim == '5':
        print("Program sonlandırılıyor...")
        break
        
    try:
        sayi1 = float(input("1. sayıyı girin: "))
        sayi2 = float(input("2. sayıyı girin: "))
        
        if secim == '1':
            sonuc = sayi1 + sayi2
            islem = '+'
        elif secim == '2':
            sonuc = sayi1 - sayi2
            islem = '-'
        elif secim == '3':
            sonuc = sayi1 * sayi2
            islem = 'x'
        elif secim == '4':
            if sayi2 != 0:
                sonuc = sayi1 / sayi2
                islem = '÷'
            else:
                print("❌ Sıfıra bölme hatası!")
                continue
        
        print(f"\n{sayi1} {islem} {sayi2} = {sonuc}")
    
    except ValueError:
        print("❌ Lütfen geçerli bir sayı girin!")
```

2. **Sayı Asal mı?**
Girilen sayının asal olup olmadığını kontrol eden program:

```python
print("=== Asal Sayı Kontrolü ===")

sayi = int(input("Bir sayı girin: "))
asal_mi = True

# Özel durumlar
if sayi < 2:
    asal_mi = False
elif sayi == 2:
    asal_mi = True
else:
    # Sayının asal olup olmadığını kontrol et
    for i in range(2, int(sayi ** 0.5) + 1):
        if sayi % i == 0:
            asal_mi = False
            break

# Sonucu yazdır
if asal_mi:
    print(f"✨ {sayi} bir asal sayıdır!")
    if sayi > 2:
        print("💡 Çünkü sadece 1 ve kendisine bölünebilir.")
else:
    print(f"📢 {sayi} bir asal sayı değildir.")
    if sayi < 2:
        print("💡 Çünkü asal sayılar 2'den küçük olamaz.")
    else:
        # Bölenlerini bul ve göster
        print("💡 Bölenleri:", end=" ")
        for i in range(1, sayi + 1):
            if sayi % i == 0:
                print(i, end=" ")