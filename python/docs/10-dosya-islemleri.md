# Dosya İşlemleri 📁

## Dosya Nedir? 🤔

Bilgisayarımızda verilerimizi saklamak için kullandığımız yapılara "dosya" diyoruz. 
Dosyaları günlük hayatımızdaki not defterlerine benzetebiliriz. Nasıl not defterimize yazılar yazıp 
sonra tekrar okuyabiliyorsak, bilgisayarda da dosyalara bilgi kaydedip sonra bu bilgileri okuyabiliriz.

### 📝 Kırtasiye Dükkânı Analojisi
Dosya işlemlerini anlamak için bir kırtasiye dükkânını düşünelim:
- Dosyalar, kırtasiyedeki defterler gibidir
- Her defterin bir adı vardır (dosya adı)
- Deftere yazı yazabilir (write), okuyabilir (read) veya ekleyebiliriz (append)
- Defteri kapatıp açabiliriz (close/open)

Örneğin, bir alışveriş listesi tuttuğunuzu düşünün:
1. Yeni bir defter alırsınız (dosya oluşturma)
2. İçine alışveriş listesini yazarsınız (dosyaya yazma)
3. Daha sonra listeye bakarsınız (dosyayı okuma)
4. Listeye yeni ürünler eklersiniz (dosyaya ekleme)

## Temel Dosya İşlemleri 📚

### 1. Dosya Açma Modları
Dosyaları farklı amaçlarla açabiliriz. Bu amaçları şöyle açıklayabiliriz:

**Okuma Modu ('r'):**
- Var olan bir defteri sadece okumak için açmak gibidir
- Dosya yoksa hata verir
- Dosyada değişiklik yapılamaz

**Yazma Modu ('w'):**
- Yeni bir defter almak gibidir
- Eğer dosya varsa içeriği tamamen silinir
- Dosya yoksa yeni dosya oluşturulur

**Ekleme Modu ('a'):**
- Var olan bir defterin sonuna ekleme yapmak gibidir
- Dosya yoksa yeni dosya oluşturulur
- Mevcut içerik korunur, sonuna ekleme yapılır

```python
# 'r' - Okuma modu (Read)
# Var olan bir defteri okumak için açmak gibi
dosya = open('notlar.txt', 'r', encoding='utf-8')

# 'w' - Yazma modu (Write)
# Yeni bir defter alıp yazmaya başlamak gibi (varsa içeriği siler!)
dosya = open('notlar.txt', 'w', encoding='utf-8')

# 'a' - Ekleme modu (Append)
# Var olan defterin sonuna ekleme yapmak gibi
dosya = open('notlar.txt', 'a', encoding='utf-8')

# 'r+' - Okuma ve yazma modu
# Defteri hem okumak hem de üzerine yazı yazmak için açmak gibi
dosya = open('notlar.txt', 'r+', encoding='utf-8')
```

### 2. Dosya Okuma İşlemleri
Dosya okuma işlemi, bir kitabı okumaya benzer. Nasıl bir kitabı baştan sona okuyabilir 
veya sadece belirli sayfaları okuyabilirsiniz, dosyaları da farklı şekillerde okuyabilirsiniz:

1. **Tüm içeriği bir kerede okuma:** Kitabı baştan sona kadar okumak gibi
2. **Satır satır okuma:** Kitabı sayfa sayfa okumak gibi
3. **Belirli bir kısmı okuma:** Kitabın sadece bir bölümünü okumak gibi

```python
def dosya_oku():
    try:
        with open('notlar.txt', 'r', encoding='utf-8') as dosya:
            # Tüm içeriği tek seferde okuma
            icerik = dosya.read()
            print("Tüm içerik:", icerik)
            
            # Dosya başına dön (imleci başa al)
            dosya.seek(0)
            
            # Satır satır okuma
            satirlar = dosya.readlines()
            print("\nSatırlar:")
            for satir in satirlar:
                print(satir.strip())  # strip() ile satır sonu karakterlerini temizle
                
    except FileNotFoundError:
        print("Dosya bulunamadı!")
    except Exception as e:
        print(f"Bir hata oluştu: {str(e)}")

# Test
dosya_oku()
```

### 3. Dosya Yazma İşlemleri
Dosyaya yazma işlemi, bir deftere not almaya benzer. Nasıl deftere yazı yazarken 
kalem kullanıyorsak, Python'da da write() fonksiyonunu kullanırız.

Önemli Noktalar:
- Yazma modunda ('w') açılan dosyanın içeriği silinir
- Her yazma işleminden sonra otomatik olarak imleç sona gider
- Satır sonu için '\n' karakteri kullanılır

```python
def dosya_yaz():
    try:
        # 'w' modu ile açınca içerik silinir ve yeniden yazılır
        with open('notlar.txt', 'w', encoding='utf-8') as dosya:
            # Her write() çağrısı yeni bir satır yazar
            dosya.write("İlk satır\n")
            dosya.write("İkinci satır\n")
            
            # Liste olarak yazmak için writelines() kullanılır
            satirlar = ["Üçüncü satır\n", "Dördüncü satır\n"]
            dosya.writelines(satirlar)
            
    except Exception as e:
        print(f"Bir hata oluştu: {str(e)}")

# Test
dosya_yaz()
```

### 4. Dosyaya Ekleme İşlemleri
Ekleme işlemi, var olan bir defterin sonuna not eklemek gibidir. 
Önceki yazılanlar silinmez, yeni içerik sona eklenir.

Önemli Noktalar:
- Ekleme modunda ('a') dosyanın mevcut içeriği korunur
- Her ekleme işlemi dosyanın sonuna yapılır
- Dosya yoksa yeni dosya oluşturulur

```python
def dosyaya_ekle():
    try:
        # 'a' modu ile açınca içerik korunur ve sona ekleme yapılır
        with open('notlar.txt', 'a', encoding='utf-8') as dosya:
            dosya.write("\nYeni satır eklendi")
            
    except Exception as e:
        print(f"Bir hata oluştu: {str(e)}")

# Test
dosyaya_ekle()
```

## Pratik Örnekler 💡

### 1. Telefon Rehberi Uygulaması
Bu uygulama, telefonunuzdaki rehber uygulaması gibi çalışır:
- Kişi ekleyebilirsiniz (dosyaya yazma)
- Rehberi görüntüleyebilirsiniz (dosyadan okuma)
- Bilgileri kalıcı olarak saklayabilirsiniz (dosyada depolama)

```python
def rehber_uygulamasi():
    while True:
        print("\n=== Telefon Rehberi ===")
        print("1. Kişi Ekle")
        print("2. Rehberi Görüntüle")
        print("3. Çıkış")
        
        secim = input("Seçiminiz (1-3): ")
        
        if secim == "1":
            # Kullanıcıdan bilgileri al
            ad = input("Ad: ")
            telefon = input("Telefon: ")
            
            try:
                # Bilgileri dosyaya ekle
                with open('rehber.txt', 'a', encoding='utf-8') as dosya:
                    dosya.write(f"{ad},{telefon}\n")
                print("Kişi eklendi!")
            except Exception as e:
                print(f"Hata oluştu: {str(e)}")
                
        elif secim == "2":
            try:
                # Rehberi oku ve göster
                with open('rehber.txt', 'r', encoding='utf-8') as dosya:
                    print("\n=== Rehber ===")
                    for satir in dosya:
                        ad, telefon = satir.strip().split(',')
                        print(f"Ad: {ad}, Telefon: {telefon}")
            except FileNotFoundError:
                print("Rehber dosyası bulunamadı!")
            except Exception as e:
                print(f"Hata oluştu: {str(e)}")
                
        elif secim == "3":
            print("Program sonlandırılıyor...")
            break
        
        else:
            print("Geçersiz seçim!")

# Test
rehber_uygulamasi()
```

### 2. Günlük Tutma Uygulaması
Bu uygulama, klasik bir günlük defteri gibi çalışır:
- Her kayıt tarih ve saat bilgisi içerir
- Yazılanlar kalıcı olarak saklanır
- Eski kayıtlar silinmez, yeni kayıtlar sona eklenir

```python
from datetime import datetime

def gunluk_uygulamasi():
    while True:
        print("\n=== Günlük Uygulaması ===")
        print("1. Yeni Kayıt Ekle")
        print("2. Günlüğü Oku")
        print("3. Çıkış")
        
        secim = input("Seçiminiz (1-3): ")
        
        if secim == "1":
            # Şu anki tarih ve saati al
            tarih = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            icerik = input("Günlük kaydınızı yazın:\n")
            
            try:
                # Yeni kaydı günlüğe ekle
                with open('gunluk.txt', 'a', encoding='utf-8') as dosya:
                    dosya.write(f"\n=== {tarih} ===\n")
                    dosya.write(f"{icerik}\n")
                print("Kayıt eklendi!")
            except Exception as e:
                print(f"Hata oluştu: {str(e)}")
                
        elif secim == "2":
            try:
                # Tüm günlük kayıtlarını oku
                with open('gunluk.txt', 'r', encoding='utf-8') as dosya:
                    print("\n=== Günlük Kayıtları ===")
                    print(dosya.read())
            except FileNotFoundError:
                print("Günlük dosyası bulunamadı!")
            except Exception as e:
                print(f"Hata oluştu: {str(e)}")
                
        elif secim == "3":
            print("Program sonlandırılıyor...")
            break
        
        else:
            print("Geçersiz seçim!")

# Test
gunluk_uygulamasi()
```

## 🎯 Ödevler

### Ödev 1: Not Defteri Uygulaması
Günlük hayatta kullandığımız not defteri gibi çalışan bir uygulama yazın:
- Not ekleme: Yeni notlar ekleyebilmeliyiz
- Notları listeleme: Tüm notları görüntüleyebilmeliyiz
- Not silme: İstenmeyen notları silebilmeliyiz
- Not düzenleme: Var olan notları değiştirebilmeliyiz

### Ödev 2: Dosya Organizatörü
Dağınık bir masayı düzenlemeye benzer şekilde, dosyaları türlerine göre klasörlere ayıran bir program yazın:
- .txt dosyaları "Metinler" klasörüne
- .jpg, .png dosyaları "Resimler" klasörüne
- .mp3, .wav dosyaları "Müzikler" klasörüne

## 💡 İpuçları ve Püf Noktalar

### 1. with Kullanımı
with bloğu, kapıyı otomatik kapatan bir sistem gibidir. 
Nasıl bir odadan çıkarken kapıyı kapatmayı unutabilirsiniz, 
dosya işlemlerinde de close() yapmayı unutabilirsiniz. 
with bloğu bunu otomatik yapar.

```python
# with kullanımı dosyayı otomatik kapatır
with open('dosya.txt', 'r') as dosya:
    icerik = dosya.read()

# with olmadan dosyayı manuel kapatmak gerekir
dosya = open('dosya.txt', 'r')
icerik = dosya.read()
dosya.close()  # Unutulabilir!
```

### 2. Hata Yönetimi
Dosya işlemlerinde birçok şey yanlış gidebilir:
- Dosya bulunamayabilir
- Erişim izni olmayabilir
- Disk dolu olabilir
Bu yüzden her zaman try-except kullanmalıyız.

```python
def guvenli_dosya_islemleri():
    try:
        with open('dosya.txt', 'r') as dosya:
            return dosya.read()
    except FileNotFoundError:
        print("Dosya bulunamadı!")
    except PermissionError:
        print("Dosya erişim izni yok!")
    except Exception as e:
        print(f"Beklenmeyen hata: {str(e)}")
    finally:
        print("İşlem tamamlandı.")
```

## 🤔 Sık Sorulan Sorular

1. **S: Dosya işlemlerinde encoding neden önemli?**
   C: Encoding, karakterlerin bilgisayarda nasıl saklanacağını belirler. 
   Özellikle Türkçe karakterler için UTF-8 encoding kullanmalıyız. 
   Aksi halde 'ş', 'ç', 'ğ' gibi karakterler bozuk görünebilir.

2. **S: Büyük dosyaları nasıl okumalıyım?**
   C: Büyük dosyaları tek seferde okumak belleği doldurabilir. 
   Bu yüzden satır satır okuma yapmalıyız. Bu tıpkı büyük bir kitabı 
   sayfa sayfa okumaya benzer.

3. **S: Dosya var mı yok mu nasıl kontrol ederim?**
   C: os.path.exists() fonksiyonu ile kontrol edebilirsiniz. 
   Bu, bir kitabı aramadan önce kütüphanede olup olmadığını 
   kontrol etmeye benzer.

## 📚 Örnek Uygulamalar

### 1. CSV Dosya İşlemleri
CSV dosyaları, Excel benzeri tablo verilerini saklamak için kullanılır. 
Örneğin öğrenci notlarını CSV dosyasında saklayabiliriz:

```python
import csv

def csv_islemleri():
    # CSV dosyasına yazma
    with open('ogrenciler.csv', 'w', newline='', encoding='utf-8') as dosya:
        yazici = csv.writer(dosya)
        yazici.writerow(['Ad', 'Soyad', 'Not'])  # Başlık satırı
        yazici.writerow(['Ali', 'Yılmaz', 85])   # Veri satırları
        yazici.writerow(['Ayşe', 'Demir', 90])
    
    # CSV dosyasını okuma
    with open('ogrenciler.csv', 'r', encoding='utf-8') as dosya:
        okuyucu = csv.reader(dosya)
        for satir in okuyucu:
            print(satir)

# Test
csv_islemleri()
```

### 2. Dosya Kopyalama
Bazen bir dosyanın yedeğini almak isteriz. Bu işlem, bir kitabın fotokopisini 
çekmeye benzer:

```python
def dosya_kopyala(kaynak, hedef):
    try:
        # Kaynak dosyayı ikili (binary) modda oku
        with open(kaynak, 'rb') as k_dosya:
            # Hedef dosyaya ikili modda yaz
            with open(hedef, 'wb') as h_dosya:
                h_dosya.write(k_dosya.read())
        print("Dosya kopyalandı!")
    except Exception as e:
        print(f"Hata: {str(e)}")

# Test
dosya_kopyala('ornek.txt', 'yedek.txt')
``` 