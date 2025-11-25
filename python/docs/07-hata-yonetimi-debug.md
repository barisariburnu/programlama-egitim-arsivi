# Hata Yönetimi ve Debug 🔍

## Hata (Exception) Nedir? 🤔

Programlamada hata (exception), programımızın normal çalışmasını engelleyen durumlardır. 
Günlük hayattan örnekler verelim:

1. **Matematik Hatası:** Sıfıra bölme denemesi
2. **Bellek Hatası:** Telefonun hafızasının dolması
3. **Erişim Hatası:** Kilitli bir kapıyı açmaya çalışmak

### 🚗 Araba Arızası Analojisi
Programlamada hataları araba arızalarına benzetebiliriz:

**Arıza Türleri:**
- Bazı arızalar önceden tahmin edilebilir (try-except ile yakalayabiliriz)
- Bazıları beklenmedik olabilir (çalışma zamanı hataları)
- Bazıları kullanıcı hatası olabilir (yanlış veri girişi)
- Her arızanın bir çözümü vardır (hata yönetimi)

**Örnek Senaryolar:**
1. Benzin bitmesi → Dosya bulunamadı hatası
2. Motor arızası → Sistem hatası
3. Yanlış vites → Tip hatası

## Temel Hata Türleri 📚

Python'da sık karşılaşılan hata türlerini günlük hayattan örneklerle açıklayalım:

```python
# 1. SyntaxError (Yazım Hatası)
# Türkçe dilbilgisi hatası gibidir
# print("Merhaba"  # Parantez kapatılmamış

# 2. TypeError (Tip Hatası)
# Elma ile armutları toplamaya çalışmak gibi
sayi = "5" + 5  # String ile integer toplanamaz

# 3. NameError (İsim Hatası)
# Olmayan birini çağırmak gibi
print(tanimlanmamis_degisken)  # Değişken tanımlanmamış

# 4. IndexError (İndeks Hatası)
# 3 katlı bir binada 5. kata çıkmaya çalışmak gibi
liste = [1, 2, 3]
print(liste[5])  # Liste dışı indeks

# 5. KeyError (Anahtar Hatası)
# Olmayan bir anahtarla kapı açmaya çalışmak gibi
sozluk = {"a": 1}
print(sozluk["b"])  # Olmayan anahtar

# 6. ZeroDivisionError (Sıfıra Bölme Hatası)
# Bir pastayı sıfır kişiye bölmeye çalışmak gibi
sonuc = 10 / 0  # Sıfıra bölünemez

# 7. FileNotFoundError (Dosya Bulunamadı Hatası)
# Olmayan bir adrese mektup göndermeye çalışmak gibi
dosya = open("olmayan_dosya.txt")  # Dosya yok
```

## Try-Except Kullanımı 🛡️

### 🏰 Kale Savunması Analojisi
Try-except bloklarını bir kalenin savunma sistemine benzetebiliriz:

**Kale Bölümleri:**
- Try: Kalenin içi (güvenli bölge, normal kod)
- Except: Savunma hatları (hata yakalama mekanizmaları)
- Else: Saldırı olmadığında yapılacaklar (hata olmadığında çalışır)
- Finally: Her durumda yapılacaklar (temizlik işlemleri)

Örnek bir dosya okuma işlemi:

```python
def dosya_oku(dosya_adi):
    try:
        # Güvenli bölge: Dosyayı açma ve okuma denemesi
        with open(dosya_adi, 'r', encoding='utf-8') as dosya:
            icerik = dosya.read()
            return icerik
    except FileNotFoundError:
        # 1. Savunma hattı: Dosya bulunamadığında
        return "Dosya bulunamadı!"
    except PermissionError:
        # 2. Savunma hattı: Erişim izni olmadığında
        return "Dosya erişim izni yok!"
    except Exception as e:
        # Son savunma hattı: Diğer tüm hatalar için
        return f"Beklenmeyen hata: {str(e)}"
    else:
        # Başarılı durumda çalışır
        print("Dosya başarıyla okundu!")
    finally:
        # Her durumda çalışır (temizlik işlemleri)
        print("İşlem tamamlandı.")
```

## Özel Hata Oluşturma (Custom Exceptions) 🎯

Bazen kendi hata türlerimizi oluşturmak isteriz. Bu, özel durumları 
daha iyi yönetmemizi sağlar. Örneğin, yaş kontrolü:

```python
class YasHatasi(Exception):
    """Yaş ile ilgili hataları yönetir"""
    pass

def yas_kontrol(yas):
    if yas < 0:
        raise YasHatasi("Yaş negatif olamaz!")
    elif yas > 150:
        raise YasHatasi("Geçersiz yaş değeri!")
    return "Yaş geçerli."

# Kullanım örneği
try:
    print(yas_kontrol(-5))  # Negatif yaş denemesi
except YasHatasi as e:
    print(f"Hata: {str(e)}")
```

## Debug Teknikleri 🔧

Hata ayıklama (debugging), programdaki sorunları bulma ve çözme sürecidir.
Bir dedektif gibi ipuçlarını takip ederiz.

### 1. Print ile Debug
En basit ama etkili yöntem. Değişkenlerin değerlerini kontrol etmek için kullanılır:

```python
def toplama(a, b):
    print(f"a değeri: {a}")  # İlk sayıyı kontrol et
    print(f"b değeri: {b}")  # İkinci sayıyı kontrol et
    sonuc = a + b
    print(f"Sonuç: {sonuc}")  # Sonucu kontrol et
    return sonuc
```

### 2. Logging Kullanımı
Print'ten daha profesyonel bir yöntem. Hata kayıtlarını dosyada saklar:

```python
import logging

# Log ayarlarını yapılandır
logging.basicConfig(
    level=logging.DEBUG,  # En detaylı log seviyesi
    format='%(asctime)s - %(levelname)s - %(message)s',  # Tarih, seviye ve mesaj
    filename='uygulama.log'  # Kayıt dosyası
)

def hesap_makinesi(a, b, islem):
    # İşlem başlangıcını kaydet
    logging.debug(f"Fonksiyon çağrıldı: {a}, {b}, {islem}")
    
    try:
        # İşlemi gerçekleştir
        if islem == '+':
            sonuc = a + b
        elif islem == '-':
            sonuc = a - b
        elif islem == '*':
            sonuc = a * b
        elif islem == '/':
            sonuc = a / b
        else:
            raise ValueError("Geçersiz işlem!")
        
        # Başarılı sonucu kaydet
        logging.info(f"İşlem başarılı: {a} {islem} {b} = {sonuc}")
        return sonuc
    
    except Exception as e:
        # Hatayı kaydet
        logging.error(f"Hata oluştu: {str(e)}")
        raise
```

### 3. Assert Kullanımı
Ön koşulları kontrol etmek için kullanılır. Koşul sağlanmazsa hata verir:

```python
def bolme(a, b):
    # Ön koşulları kontrol et
    assert b != 0, "Sıfıra bölme hatası!"
    assert isinstance(a, (int, float)), "a sayı olmalı!"
    assert isinstance(b, (int, float)), "b sayı olmalı!"
    
    return a / b

# Test örneği
try:
    print(bolme(10, 0))  # Sıfıra bölme denemesi
except AssertionError as e:
    print(f"Hata: {str(e)}")
```

## 🎯 Ödevler

### Ödev 1: Güvenli Hesap Makinesi
Tüm hata durumlarını düşünerek bir hesap makinesi yazın:

**Kontrol Edilecek Durumlar:**
- Sayı girişi doğru mu? (sadece sayı girilmeli)
- Sıfıra bölme var mı? (sıfıra bölünemez)
- Geçerli işlem mi? (sadece +,-,*,/ olmalı)

```python
def guvenli_hesap_makinesi():
    try:
        # Kullanıcıdan verileri al
        sayi1 = float(input("1. sayı: "))
        sayi2 = float(input("2. sayı: "))
        islem = input("İşlem (+,-,*,/): ")
        
        # İşlem kontrolü
        if islem not in ['+', '-', '*', '/']:
            raise ValueError("Geçersiz işlem!")
            
        # Sıfıra bölme kontrolü
        if islem == '/' and sayi2 == 0:
            raise ZeroDivisionError("Sıfıra bölme hatası!")
            
        # İşlemleri gerçekleştir...
        
    except ValueError as e:
        return f"Hata: {str(e)}"
    except ZeroDivisionError as e:
        return f"Hata: {str(e)}"
    except Exception as e:
        return f"Beklenmeyen hata: {str(e)}"
```

### Ödev 2: Dosya İşleme Sistemi
Dosya işlemlerindeki tüm hataları yöneten bir sistem yazın:

**Kontrol Edilecek Durumlar:**
- Dosya var mı?
- Yazma izni var mı?
- Dosya silinebilir mi?

## 💡 İpuçları ve Püf Noktalar

### 1. Hata Mesajları
Hataları anlaşılır şekilde raporlayın:

```python
try:
    # Hata oluşabilecek kod
    pass
except Exception as e:
    # Hata türünü ve mesajını göster
    print(f"Hata türü: {type(e).__name__}")  # Hatanın sınıfı
    print(f"Hata mesajı: {str(e)}")          # Hata açıklaması
```

### 2. Context Managers
Kaynakları güvenli şekilde yönetin:

```python
class DosyaYoneticisi:
    def __init__(self, dosya_adi, mod):
        self.dosya_adi = dosya_adi
        self.mod = mod
        
    def __enter__(self):
        # Dosyayı aç
        self.dosya = open(self.dosya_adi, self.mod)
        return self.dosya
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Dosyayı kapat
        self.dosya.close()
        # Hata varsa göster
        if exc_type is not None:
            print(f"Hata oluştu: {exc_val}")
        return True

# Güvenli kullanım örneği
with DosyaYoneticisi("test.txt", "w") as dosya:
    dosya.write("Test yazısı")
```

## 📝 Alıştırmalar

### 1. Şifre Kontrolü
Güvenli şifre oluşturma kurallarını kontrol eden bir sistem:

```python
class SifreHatasi(Exception):
    """Şifre kurallarına uyulmaması durumunda fırlatılır"""
    pass

def sifre_kontrol(sifre):
    try:
        # Uzunluk kontrolü
        if len(sifre) < 8:
            raise SifreHatasi("Şifre en az 8 karakter olmalı!")
        
        # Büyük harf kontrolü
        if not any(c.isupper() for c in sifre):
            raise SifreHatasi("Şifrede en az 1 büyük harf olmalı!")
        
        # Rakam kontrolü
        if not any(c.isdigit() for c in sifre):
            raise SifreHatasi("Şifrede en az 1 rakam olmalı!")
        
        return "Şifre geçerli."
    except SifreHatasi as e:
        return f"Hata: {str(e)}"
```

### 2. Email Doğrulama
Email adreslerinin geçerliliğini kontrol eden bir sistem:

```python
def email_kontrol(email):
    try:
        # @ işareti kontrolü
        if '@' not in email:
            raise ValueError("Geçersiz email - @ işareti yok!")
        
        # Domain kontrolü
        if '.' not in email:
            raise ValueError("Geçersiz email - domain hatalı!")
        
        return "Email geçerli."
    except ValueError as e:
        return f"Hata: {str(e)}"
```

## 🤔 Sık Sorulan Sorular

1. **S: Try-except ne zaman kullanılmalı?**
   C: Hata oluşma ihtimali olan durumlarda ve özellikle dış kaynaklarla çalışırken (dosya, ağ, veritabanı).

2. **S: Tüm hataları tek except ile yakalamak doğru mu?**
   C: Hayır, spesifik hataları ayrı ayrı yakalamak daha iyi bir pratiktir.

3. **S: Assert ne zaman kullanılmalı?**
   C: Genellikle geliştirme aşamasında ve test yazarken, ön koşulları kontrol etmek için.

## 📚 Debug İpuçları

1. **Adım Adım Debug**
```python
def karmasik_islem(x):
    print("Adım 1:", x)  # Debug
    a = x * 2
    print("Adım 2:", a)  # Debug
    b = a + 5
    print("Adım 3:", b)  # Debug
    return b
```

2. **Değişken Durumu İzleme**
```python
def liste_islemleri(liste):
    print(f"Başlangıç: {liste}")
    
    for i, deger in enumerate(liste):
        liste[i] = deger * 2
        print(f"Adım {i}: {liste}")  # Her değişikliği izle
    
    print(f"Sonuç: {liste}")
    return liste
```

3. **Hata Ayıklama Dekoratörü**
```python
def debug_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Fonksiyon: {func.__name__}")
        print(f"Argümanlar: {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"Sonuç: {result}")
        return result
    return wrapper

@debug_decorator
def toplama(a, b):
    return a + b
``` 