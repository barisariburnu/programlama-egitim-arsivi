# Python Veri Yapıları 📊

## Liste (List) 📝

### 🛒 Alışveriş Listesi Analojisi
Listeleri alışveriş listesine benzetebiliriz:
- Sıralı bir şekilde elemanları tutarız
- İstediğimiz zaman yeni ürün ekleyebiliriz
- İstediğimiz ürünü silebiliriz
- Listenin herhangi bir yerine ürün ekleyebiliriz

```python
# Liste oluşturma
alisveris = ["ekmek", "süt", "yumurta"]

# Eleman ekleme
alisveris.append("peynir")  # Sona ekler
alisveris.insert(0, "su")   # Başa ekler

# Eleman silme
alisveris.remove("süt")     # Değere göre siler
silinmis = alisveris.pop()  # Son elemanı siler ve döndürür

# Liste üzerinde döngü
for urun in alisveris:
    print(urun)
```

## Demet (Tuple) 🎯

### 📦 Kargo Paketi Analojisi
Demetleri kargo paketine benzetebiliriz:
- İçindekiler sabittir, değiştirilemez
- Sıralıdır
- Birden fazla eleman içerebilir

```python
# Demet oluşturma
koordinat = (40.7128, -74.0060)  # New York koordinatları
tarih = (2024, 1, 18)            # Yıl, ay, gün

# Elemanlara erişim
print(f"Enlem: {koordinat[0]}")
print(f"Boylam: {koordinat[1]}")

# Tuple unpacking
yil, ay, gun = tarih
print(f"{gun}/{ay}/{yil}")
```

## Sözlük (Dictionary) 📖

### 📚 Telefon Rehberi Analojisi
Sözlükleri telefon rehberine benzetebiliriz:
- Her kişinin (anahtar) bir numarası (değer) var
- Yeni kişi ekleyebiliriz
- Numara güncelleyebiliriz
- Kişi silebiliriz

```python
# Sözlük oluşturma
rehber = {
    "Ahmet": "555-1234",
    "Ayşe": "555-5678",
    "Mehmet": "555-9012"
}

# Eleman ekleme/güncelleme
rehber["Fatma"] = "555-3456"  # Yeni ekle
rehber["Ahmet"] = "555-7890"  # Güncelle

# Eleman silme
del rehber["Mehmet"]

# Sözlük üzerinde döngü
for isim, numara in rehber.items():
    print(f"{isim}: {numara}")
```

## Küme (Set) 🎪

### 🎭 Tiyatro Salonu Analojisi
Kümeleri tiyatro salonuna benzetebiliriz:
- Her koltuk benzersizdir
- Koltuğun sırası önemli değildir
- Aynı koltuk numarası iki kez olamaz

```python
# Küme oluşturma
sayilar = {1, 2, 3, 4, 5}
renkler = {"kırmızı", "mavi", "yeşil"}

# Eleman ekleme
renkler.add("sarı")

# Eleman silme
renkler.remove("mavi")

# Küme işlemleri
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

birlesim = A | B    # {1, 2, 3, 4, 5, 6}
kesisim = A & B    # {3, 4}
fark = A - B       # {1, 2}
```

## Veri Yapıları Karşılaştırması 🔄

### 1. Liste vs Demet
```python
# Liste (Değiştirilebilir)
liste = [1, 2, 3]
liste[0] = 10  # OK

# Demet (Değiştirilemez)
demet = (1, 2, 3)
# demet[0] = 10  # Hata!
```

### 2. Sözlük vs Liste
```python
# Liste ile öğrenci notları
notlar_liste = [85, 90, 75]  # İndeks ile erişim

# Sözlük ile öğrenci notları
notlar_sozluk = {
    "Ahmet": 85,
    "Ayşe": 90,
    "Mehmet": 75
}  # İsim ile erişim
```

## 🎯 Ödevler

### Ödev 1: Öğrenci Yönetim Sistemi
Aşağıdaki özellikleri içeren bir sistem yazın:
- Öğrenci ekleme
- Not girme
- Not ortalaması hesaplama
- Öğrenci silme

```python
ogrenciler = {
    "123": {
        "ad": "Ahmet",
        "notlar": [85, 90, 75]
    }
}

def not_ortalama(numara):
    if numara in ogrenciler:
        notlar = ogrenciler[numara]["notlar"]
        return sum(notlar) / len(notlar)
    return "Öğrenci bulunamadı!"
```

### Ödev 2: Alışveriş Sepeti
Aşağıdaki işlemleri yapan bir sistem yazın:
- Ürün ekleme
- Ürün silme
- Toplam fiyat hesaplama
- Sepeti görüntüleme

```python
sepet = []
urunler = {
    "ekmek": 5,
    "süt": 15,
    "yumurta": 30
}

def sepete_ekle(urun, adet):
    if urun in urunler:
        sepet.append({
            "urun": urun,
            "adet": adet,
            "fiyat": urunler[urun] * adet
        })
        return "Ürün sepete eklendi!"
    return "Ürün bulunamadı!"
```

## 💡 İpuçları ve Püf Noktalar

### 1. Liste İşlemleri
```python
# Liste birleştirme
liste1 = [1, 2, 3]
liste2 = [4, 5, 6]
birlesik = liste1 + liste2  # [1, 2, 3, 4, 5, 6]

# Liste çoğaltma
tekrar = [0] * 3  # [0, 0, 0]

# Liste sıralama
sayilar = [3, 1, 4, 1, 5, 9]
sayilar.sort()  # Küçükten büyüğe
sayilar.sort(reverse=True)  # Büyükten küçüğe
```

### 2. Sözlük İpuçları
```python
# Varsayılan değer ile erişim
rehber = {"Ahmet": "555-1234"}
numara = rehber.get("Ayşe", "Numara bulunamadı")

# Sözlük birleştirme
sozluk1 = {"a": 1, "b": 2}
sozluk2 = {"c": 3, "d": 4}
birlesik = {**sozluk1, **sozluk2}
```

### 3. Küme İşlemleri
```python
# Küme oluşturma yöntemleri
kume1 = set([1, 2, 3])  # Liste'den küme
kume2 = set("Python")   # String'den küme

# Küme işlemleri
A = {1, 2, 3}
B = {3, 4, 5}
print(A.union(B))        # Birleşim
print(A.intersection(B)) # Kesişim
print(A.difference(B))   # Fark
```

## 📝 Alıştırmalar

### 1. Kelime Sayacı
```python
def kelime_say(metin):
    kelimeler = {}
    for kelime in metin.lower().split():
        kelimeler[kelime] = kelimeler.get(kelime, 0) + 1
    return kelimeler

# Test
metin = "Python Python Java C# Python Java"
print(kelime_say(metin))
```

### 2. Benzersiz Sayılar
```python
def benzersiz_sayilar(sayilar):
    return list(set(sayilar))

# Test
liste = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
print(benzersiz_sayilar(liste))  # [1, 2, 3, 4]
```

### 3. Telefon Rehberi Uygulaması
```python
class TelefonRehberi:
    def __init__(self):
        self.rehber = {}
    
    def kisi_ekle(self, isim, numara):
        self.rehber[isim] = numara
        return f"{isim} rehbere eklendi."
    
    def kisi_sil(self, isim):
        if isim in self.rehber:
            del self.rehber[isim]
            return f"{isim} rehberden silindi."
        return "Kişi bulunamadı!"
    
    def numara_bul(self, isim):
        return self.rehber.get(isim, "Kişi bulunamadı!")
    
    def rehberi_goster(self):
        if not self.rehber:
            return "Rehber boş!"
        
        sonuc = "TELEFON REHBERİ\n" + "-" * 20 + "\n"
        for isim, numara in sorted(self.rehber.items()):
            sonuc += f"{isim}: {numara}\n"
        return sonuc

# Test
rehber = TelefonRehberi()
print(rehber.kisi_ekle("Ahmet", "555-1234"))
print(rehber.kisi_ekle("Ayşe", "555-5678"))
print(rehber.rehberi_goster())
print(rehber.numara_bul("Ahmet"))
print(rehber.kisi_sil("Ayşe"))
```

## 🤔 Sık Sorulan Sorular

1. **S: Liste mi, demet mi kullanmalıyım?**
   C: Veriler değişecekse liste, sabit kalacaksa demet kullanın.

2. **S: Sözlük anahtarları benzersiz olmak zorunda mı?**
   C: Evet, her anahtar benzersiz olmalıdır. Değerler tekrar edebilir.

3. **S: Kümelerde sıralama önemli mi?**
   C: Hayır, kümeler sırasız veri yapılarıdır.

## 📚 Faydalı Metodlar

### Liste Metodları
```python
liste = [1, 2, 3]
liste.append(4)      # Sona ekler
liste.insert(0, 0)   # İndekse ekler
liste.remove(2)      # Değeri siler
liste.pop()         # Son elemanı siler
liste.index(3)      # Değerin indeksini bulur
liste.count(1)      # Değerin sayısını bulur
liste.sort()        # Sıralar
liste.reverse()     # Ters çevirir
```

### Sözlük Metodları
```python
sozluk = {"a": 1, "b": 2}
sozluk.keys()       # Anahtarlar
sozluk.values()     # Değerler
sozluk.items()      # Anahtar-değer çiftleri
sozluk.get("c", 0)  # Güvenli erişim
sozluk.pop("a")     # Anahtarı siler
sozluk.clear()      # Tümünü siler
```

### Küme Metodları
```python
kume = {1, 2, 3}
kume.add(4)         # Eleman ekler
kume.remove(2)      # Eleman siler
kume.discard(5)     # Güvenli silme
kume.pop()         # Rastgele eleman siler
kume.clear()       # Tümünü siler
``` 