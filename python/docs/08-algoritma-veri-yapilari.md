# Algoritma ve Veri Yapıları 🎯

## Algoritma Nedir? 🤔

Algoritma, bir problemi çözmek için adım adım yazılan talimatlar dizisidir. 
Günlük hayattan örnekler verelim:

1. **Kahve Yapmak:** Su kaynat → Kahve koy → Karıştır
2. **Yemek Pişirmek:** Malzemeleri hazırla → Pişir → Servis et
3. **Yol Tarifi:** Düz git → Sağa dön → İkinci sokağa gir

### 🍳 Yemek Tarifi Analojisi
Algoritmayı bir yemek tarifine benzetebiliriz:

**Tarif Özellikleri:**
- Adım adım talimatlar (sırayla yapılacak işlemler)
- Belirli bir sıra (önce hamur yoğrulur, sonra pişirilir)
- Net ve anlaşılır yönergeler (2 su bardağı un, 180 derece fırın)
- Sonunda ortaya bir ürün çıkar (lezzetli bir yemek)

## Temel Algoritma Kavramları 📚

### 1. Sıralama Algoritmaları
Sıralama, elemanları belirli bir düzene koymaktır. Örneğin:
- Kitapları alfabetik sıraya dizmek
- Öğrencileri boy sırasına sokmak
- Sayıları küçükten büyüğe dizmek

```python
# Kabarcık Sıralama (Bubble Sort)
# En basit sıralama algoritması, su kabarcıkları gibi büyük elemanlar üste çıkar
def kabarcik_siralama(liste):
    n = len(liste)  # Listenin uzunluğu
    
    for i in range(n):  # Her eleman için
        for j in range(0, n-i-1):  # Sıralanmamış kısım için
            # Eğer soldaki eleman sağdakinden büyükse
            if liste[j] > liste[j+1]:
                # Yer değiştir (swap)
                liste[j], liste[j+1] = liste[j+1], liste[j]
    return liste

# Kullanım örneği
sayilar = [64, 34, 25, 12, 22, 11, 90]
print(f"Sıralanmamış liste: {sayilar}")
print(f"Sıralanmış liste: {kabarcik_siralama(sayilar)}")
```

### 2. Arama Algoritmaları
Arama, bir eleman bulmak için kullanılır. Örneğin:
- Telefon rehberinde isim aramak
- Sözlükte kelime bulmak
- Kütüphanede kitap aramak

```python
# İkili Arama (Binary Search)
# Telefon rehberi gibi sıralı listelerde hızlı arama yapar
def ikili_arama(liste, aranan):
    sol = 0  # Sol sınır
    sag = len(liste) - 1  # Sağ sınır
    
    while sol <= sag:  # Arama aralığı var olduğu sürece
        orta = (sol + sag) // 2  # Ortadaki elemanı bul
        
        # Aranan sayı bulundu
        if liste[orta] == aranan:
            return f"{aranan} sayısı {orta}. indekste bulundu"
        # Aranan sayı ortadakinden büyükse sol tarafı ele
        elif liste[orta] < aranan:
            sol = orta + 1
        # Aranan sayı ortadakinden küçükse sağ tarafı ele
        else:
            sag = orta - 1
    
    return f"{aranan} sayısı listede bulunamadı"

# Kullanım örneği (liste sıralı olmalı!)
sayilar = [11, 12, 22, 25, 34, 64, 90]
print(ikili_arama(sayilar, 25))  # 25 sayısı 3. indekste bulundu
```

## Veri Yapıları 📊

Veri yapıları, verileri organize etme yöntemleridir. Günlük hayattan örnekler:
1. **Yığın:** Tabak yığını (en üstten alınır/eklenir)
2. **Kuyruk:** Market sırası (ilk giren ilk çıkar)
3. **Bağlı Liste:** Tren vagonları (her vagon bir sonrakine bağlı)

### 1. Yığın (Stack)
Yığın, LIFO (Last In First Out - Son Giren İlk Çıkar) prensibiyle çalışır.
Örnek: Tabak yığını - En üstteki tabağı alabilir veya üste yeni tabak koyabiliriz.

```python
class Yigin:
    def __init__(self):
        self.items = []  # Boş liste ile başla
    
    def bos_mu(self):
        return len(self.items) == 0  # Yığın boş mu kontrol et
    
    def ekle(self, item):
        self.items.append(item)  # Yeni eleman ekle (üste koy)
        return f"{item} yığına eklendi"
    
    def cikar(self):
        if not self.bos_mu():
            return self.items.pop()  # En üstteki elemanı çıkar
        return "Yığın boş!"
    
    def tepe(self):
        if not self.bos_mu():
            return self.items[-1]  # En üstteki elemanı göster
        return "Yığın boş!"

# Kullanım örneği
yigin = Yigin()
print(yigin.ekle(1))    # 1 yığına eklendi
print(yigin.ekle(2))    # 2 yığına eklendi
print(yigin.cikar())    # 2 (son eklenen çıkar)
print(yigin.tepe())     # 1 (şimdi en üstte 1 var)
```

### 2. Kuyruk (Queue)
Kuyruk, FIFO (First In First Out - İlk Giren İlk Çıkar) prensibiyle çalışır.
Örnek: Market sırası - İlk gelen kişi ilk çıkar, yeni gelenler sona eklenir.

```python
class Kuyruk:
    def __init__(self):
        self.items = []  # Boş liste ile başla
    
    def bos_mu(self):
        return len(self.items) == 0  # Kuyruk boş mu kontrol et
    
    def ekle(self, item):
        self.items.append(item)  # Yeni eleman ekle (sona koy)
        return f"{item} kuyruğa eklendi"
    
    def cikar(self):
        if not self.bos_mu():
            return self.items.pop(0)  # İlk elemanı çıkar
        return "Kuyruk boş!"
    
    def bas(self):
        if not self.bos_mu():
            return self.items[0]  # İlk elemanı göster
        return "Kuyruk boş!"

# Kullanım örneği
kuyruk = Kuyruk()
print(kuyruk.ekle("Ali"))     # Ali kuyruğa eklendi
print(kuyruk.ekle("Ayşe"))    # Ayşe kuyruğa eklendi
print(kuyruk.cikar())         # Ali (ilk giren çıkar)
print(kuyruk.bas())           # Ayşe (şimdi başta Ayşe var)
```

### 3. Bağlı Liste (Linked List)
Bağlı Liste, her elemanın bir sonrakine işaret ettiği yapıdır.
Örnek: Tren vagonları - Her vagon bir sonrakine bağlıdır.

```python
class Dugum:
    def __init__(self, veri):
        self.veri = veri          # Düğümün verisi
        self.sonraki = None       # Sonraki düğüme işaretçi

class BagliListe:
    def __init__(self):
        self.bas = None  # Liste başlangıçta boş
    
    def ekle(self, veri):
        yeni_dugum = Dugum(veri)  # Yeni düğüm oluştur
        
        # Liste boşsa, yeni düğüm baş olur
        if not self.bas:
            self.bas = yeni_dugum
            return
        
        # Liste doluysa, sona kadar git ve ekle
        current = self.bas
        while current.sonraki:
            current = current.sonraki
        current.sonraki = yeni_dugum
    
    def yazdir(self):
        current = self.bas
        while current:
            print(current.veri, end=" -> ")
            current = current.sonraki
        print("None")

# Kullanım örneği
liste = BagliListe()
liste.ekle(1)  # İlk vagon
liste.ekle(2)  # İkinci vagon
liste.ekle(3)  # Üçüncü vagon
liste.yazdir() # 1 -> 2 -> 3 -> None
```

## 🎯 Ödevler

### Ödev 1: Telefon Rehberi
Gerçek bir telefon rehberi uygulaması geliştirin:

**Özellikler:**
- Kişi ekleme: Ad, soyad ve telefon bilgilerini kaydet
- Kişi arama: Binary search ile hızlı arama yap
- Kişileri sıralama: Bubble sort ile alfabetik sırala
- Kişi silme: İstenmeyen kişileri rehberden çıkar

### Ödev 2: Hesap Makinesi
Stack kullanarak matematiksel ifadeleri çözen bir hesap makinesi yazın:

**Özellikler:**
- İnfix'ten postfix'e çevirme: (3+4)*5 → 3 4 + 5 *
- Postfix ifadeyi hesaplama: Sonucu bul
- Parantez kontrolü: Parantezlerin doğru kullanımını kontrol et

## 💡 İpuçları ve Püf Noktalar

### 1. Big O Notasyonu
Algoritmaların performansını ölçme yöntemi:

```python
# O(1) - Sabit Zaman
# Listenin boyutu ne olursa olsun, hep aynı sürede çalışır
def ilk_eleman(liste):
    return liste[0]

# O(n) - Doğrusal Zaman
# Liste büyüdükçe, çalışma süresi doğrusal olarak artar
def toplam(liste):
    return sum(liste)

# O(n²) - Karesel Zaman
# Liste büyüdükçe, çalışma süresi karesel olarak artar
def cift_dongu(liste):
    for i in liste:
        for j in liste:
            print(i, j)
```

### 2. Rekürsif vs İteratif
Aynı problemi çözmenin iki farklı yolu:

```python
# Rekürsif Faktöriyel (Kendi kendini çağıran)
def faktoriyel_rekursif(n):
    if n <= 1:  # Temel durum
        return 1
    return n * faktoriyel_rekursif(n-1)  # Kendini çağır

# İteratif Faktöriyel (Döngü kullanan)
def faktoriyel_iteratif(n):
    sonuc = 1
    for i in range(1, n+1):  # 1'den n'e kadar çarp
        sonuc *= i
    return sonuc
```

## 📝 Alıştırmalar

### 1. Palindrom Kontrolü (Stack kullanarak)
Bir metnin palindrom olup olmadığını kontrol eden program:

```python
def palindrom_mu(metin):
    yigin = []  # Boş yığın oluştur
    orta = len(metin) // 2  # Metnin ortasını bul
    
    # İlk yarıyı yığına ekle
    for i in range(orta):
        yigin.append(metin[i])
    
    # Tek sayılı uzunlukta ise ortadaki karakteri atla
    baslangic = orta + 1 if len(metin) % 2 == 1 else orta
    
    # İkinci yarı ile karşılaştır
    for i in range(baslangic, len(metin)):
        if metin[i] != yigin.pop():  # Karakterler eşleşmezse
            return False
    
    return True  # Tüm karakterler eşleşti

# Test örnekleri
print(palindrom_mu("kayak"))   # True (kayak tersten de kayak)
print(palindrom_mu("python"))  # False (python tersten nohtyp)
```

### 2. Parantez Kontrolü
Matematiksel ifadelerde parantezlerin doğru kullanılıp kullanılmadığını kontrol eden program:

```python
def parantez_kontrol(ifade):
    yigin = []  # Boş yığın oluştur
    parantezler = {')': '(', '}': '{', ']': '['}  # Eşleşen parantezler
    
    for karakter in ifade:
        # Açık parantez ise yığına ekle
        if karakter in '({[':
            yigin.append(karakter)
        # Kapalı parantez ise kontrol et
        elif karakter in ')}]':
            if not yigin:  # Yığın boşsa hata
                return False
            if yigin.pop() != parantezler[karakter]:  # Eşleşme yoksa hata
                return False
    
    return len(yigin) == 0  # Tüm parantezler eşleşti mi?

# Test örnekleri
print(parantez_kontrol("((()))"))  # True (dengeli parantezler)
print(parantez_kontrol("({[}))"))  # False (dengesiz parantezler)
``` 