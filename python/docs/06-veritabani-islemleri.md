# Veritabanı İşlemleri 🗄️

## Veritabanı Nedir? 🤔

Veritabanı, bilgilerimizi düzenli bir şekilde saklamamızı ve bu bilgilere hızlıca 
ulaşmamızı sağlayan bir sistemdir. Günlük hayattan örnekler verelim:

1. **Telefon Rehberi:** İsim ve telefon numaralarını saklar
2. **Okul Sistemi:** Öğrenci bilgileri ve notlarını saklar
3. **E-ticaret Sitesi:** Ürünler ve siparişleri saklar

### 📚 Kütüphane Analojisi
Veritabanını büyük bir kütüphaneye benzetebiliriz:

**Kütüphane Elemanları:**
- Her kitap bir kayıt (veri)
- Her raf bir tablo (verilerin gruplandığı yer)
- Kütüphane kartı sistemi bir veritabanı yönetim sistemi (verileri yöneten program)
- Kitap numarası bir primary key (her kitabı benzersiz yapan numara)

**Kütüphane İşlemleri:**
- Yeni kitap ekleme (INSERT)
- Kitap arama (SELECT)
- Kitap bilgilerini güncelleme (UPDATE)
- Kitap silme (DELETE)

## SQLite ile Veritabanı İşlemleri 🛠️

### 1. Veritabanı Oluşturma ve Bağlanma
SQLite, bilgisayarımızda çalışan küçük ve hızlı bir veritabanı sistemidir. 
Telefon rehberi gibi basit uygulamalar için idealdir.

```python
import sqlite3

# Veritabanına bağlanma (yoksa oluşturur)
conn = sqlite3.connect('kutuphane.db')
cursor = conn.cursor()

# Kitaplar tablosunu oluşturma
cursor.execute('''
CREATE TABLE IF NOT EXISTS kitaplar (
    id INTEGER PRIMARY KEY,      # Her kitap için benzersiz numara
    ad TEXT NOT NULL,           # Kitap adı (boş olamaz)
    yazar TEXT,                 # Yazar adı
    sayfa_sayisi INTEGER,       # Sayfa sayısı
    yayin_yili INTEGER          # Yayın yılı
)
''')

# Değişiklikleri kaydet
conn.commit()
```

### 2. Veri Ekleme (INSERT)
Yeni bir kitap eklemek, kütüphaneye yeni bir kitap koymak gibidir:

```python
def kitap_ekle(ad, yazar, sayfa_sayisi, yayin_yili):
    try:
        # Güvenli bir şekilde veri ekleme (SQL Injection'a karşı korumalı)
        cursor.execute('''
        INSERT INTO kitaplar (ad, yazar, sayfa_sayisi, yayin_yili)
        VALUES (?, ?, ?, ?)  # ? işaretleri değerlerin yerini tutar
        ''', (ad, yazar, sayfa_sayisi, yayin_yili))
        
        conn.commit()  # Değişiklikleri kaydet
        return "Kitap başarıyla eklendi!"
    except sqlite3.Error as e:
        return f"Hata oluştu: {str(e)}"

# Örnek kullanım
print(kitap_ekle("Python Programlama", "Ahmet Yılmaz", 300, 2024))
```

### 3. Veri Okuma (SELECT)
Kütüphanedeki kitapları aramak ve listelemek gibidir:

```python
def kitaplari_listele():
    try:
        # Tüm kitapları seç
        cursor.execute('SELECT * FROM kitaplar')
        kitaplar = cursor.fetchall()  # Tüm sonuçları al
        
        if not kitaplar:  # Hiç kitap yoksa
            return "Henüz kitap eklenmemiş!"
        
        # Sonuçları düzenli bir şekilde göster
        sonuc = "KÜTÜPHANE KATALOĞU\n" + "-" * 40 + "\n"
        for kitap in kitaplar:
            sonuc += f"ID: {kitap[0]}\n"          # Benzersiz numara
            sonuc += f"Ad: {kitap[1]}\n"          # Kitap adı
            sonuc += f"Yazar: {kitap[2]}\n"       # Yazar adı
            sonuc += f"Sayfa: {kitap[3]}\n"       # Sayfa sayısı
            sonuc += f"Yıl: {kitap[4]}\n"         # Yayın yılı
            sonuc += "-" * 40 + "\n"
        return sonuc
    except sqlite3.Error as e:
        return f"Hata oluştu: {str(e)}"

# Örnek kullanım
print(kitaplari_listele())
```

### 4. Veri Güncelleme (UPDATE)
Bir kitabın bilgilerini değiştirmek gibidir:

```python
def kitap_guncelle(id, yeni_sayfa_sayisi):
    try:
        # ID'si verilen kitabın sayfa sayısını güncelle
        cursor.execute('''
        UPDATE kitaplar 
        SET sayfa_sayisi = ?  # Yeni sayfa sayısı
        WHERE id = ?          # Hangi kitap?
        ''', (yeni_sayfa_sayisi, id))
        
        if cursor.rowcount > 0:  # Değişiklik yapıldı mı?
            conn.commit()
            return "Kitap güncellendi!"
        return "Kitap bulunamadı!"
    except sqlite3.Error as e:
        return f"Hata oluştu: {str(e)}"

# Örnek kullanım
print(kitap_guncelle(1, 350))  # ID'si 1 olan kitabın sayfa sayısını 350 yap
```

### 5. Veri Silme (DELETE)
Bir kitabı kütüphaneden çıkarmak gibidir:

```python
def kitap_sil(id):
    try:
        # ID'si verilen kitabı sil
        cursor.execute('DELETE FROM kitaplar WHERE id = ?', (id,))
        
        if cursor.rowcount > 0:  # Silme işlemi yapıldı mı?
            conn.commit()
            return "Kitap silindi!"
        return "Kitap bulunamadı!"
    except sqlite3.Error as e:
        return f"Hata oluştu: {str(e)}"

# Örnek kullanım
print(kitap_sil(1))  # ID'si 1 olan kitabı sil
```

## İlişkisel Veritabanı Kavramları 📊

### 1. Primary Key (Birincil Anahtar)
Her kaydı benzersiz yapan değerdir. Örneğin:
- Öğrenci numarası
- TC kimlik numarası
- ISBN numarası

```sql
CREATE TABLE ogrenciler (
    ogrenci_no INTEGER PRIMARY KEY,  # Her öğrencinin benzersiz numarası
    ad TEXT NOT NULL,                # Öğrenci adı (boş olamaz)
    soyad TEXT NOT NULL             # Öğrenci soyadı (boş olamaz)
);
```

### 2. Foreign Key (Yabancı Anahtar)
İki tablo arasında ilişki kurmak için kullanılır. Örneğin:
- Bir öğrencinin notları
- Bir kitabın yazarı
- Bir siparişin müşterisi

```sql
CREATE TABLE notlar (
    id INTEGER PRIMARY KEY,          # Not kaydının benzersiz numarası
    ogrenci_no INTEGER,             # Hangi öğrencinin notu?
    ders_kodu TEXT,                 # Hangi dersin notu?
    not_degeri INTEGER,             # Not değeri
    FOREIGN KEY (ogrenci_no) REFERENCES ogrenciler(ogrenci_no)  # İlişki
);
```

### 3. JOIN (Birleştirme) İşlemleri
Farklı tablolardaki ilişkili verileri bir araya getirmek için kullanılır.
Örneğin, bir öğrencinin tüm notlarını görmek istediğimizde:

```python
def ogrenci_notlarini_listele(ogrenci_no):
    try:
        # Öğrenci ve not bilgilerini birleştir
        cursor.execute('''
        SELECT o.ad, o.soyad, n.ders_kodu, n.not_degeri
        FROM ogrenciler o                    # Öğrenciler tablosu
        JOIN notlar n                        # Notlar tablosu
        ON o.ogrenci_no = n.ogrenci_no      # İlişki kuralı
        WHERE o.ogrenci_no = ?              # Hangi öğrenci?
        ''', (ogrenci_no,))
        
        sonuclar = cursor.fetchall()
        if not sonuclar:
            return "Öğrenci veya not bulunamadı!"
        
        # Sonuçları düzenli göster
        sonuc = f"ÖĞRENCİ NOTLARI\n" + "-" * 30 + "\n"
        for kayit in sonuclar:
            sonuc += f"Ad Soyad: {kayit[0]} {kayit[1]}\n"
            sonuc += f"Ders: {kayit[2]}\n"
            sonuc += f"Not: {kayit[3]}\n"
            sonuc += "-" * 30 + "\n"
        return sonuc
    except sqlite3.Error as e:
        return f"Hata oluştu: {str(e)}"
```

## 🎯 Ödevler

### Ödev 1: Kütüphane Yönetim Sistemi
Gerçek bir kütüphane sistemini modelleyen bir program yazın:

**Gereksinimler:**
- Kitap işlemleri: Ekleme, silme, güncelleme
- Üye işlemleri: Ekleme, silme, güncelleme
- Ödünç işlemleri: Kitap verme, alma
- Raporlama: Geciken kitapların takibi

```python
# Örnek tablo yapıları
'''
CREATE TABLE kitaplar (
    id INTEGER PRIMARY KEY,          # Benzersiz kitap numarası
    isbn TEXT UNIQUE,                # ISBN numarası (benzersiz)
    ad TEXT NOT NULL,               # Kitap adı (boş olamaz)
    yazar TEXT,                     # Yazar adı
    stok INTEGER DEFAULT 1          # Stok miktarı (varsayılan: 1)
);

CREATE TABLE uyeler (
    id INTEGER PRIMARY KEY,          # Benzersiz üye numarası
    tc_no TEXT UNIQUE,              # TC kimlik no (benzersiz)
    ad TEXT NOT NULL,               # Üye adı (boş olamaz)
    soyad TEXT NOT NULL,            # Üye soyadı (boş olamaz)
    telefon TEXT                    # İletişim bilgisi
);

CREATE TABLE odunc_kayitlari (
    id INTEGER PRIMARY KEY,          # Benzersiz işlem numarası
    kitap_id INTEGER,               # Hangi kitap?
    uye_id INTEGER,                 # Hangi üye?
    verilis_tarihi DATE,            # Ne zaman verildi?
    teslim_tarihi DATE,             # Ne zaman teslim edilecek?
    durum TEXT DEFAULT 'Verildi',   # Durumu (varsayılan: Verildi)
    FOREIGN KEY (kitap_id) REFERENCES kitaplar(id),    # Kitap ilişkisi
    FOREIGN KEY (uye_id) REFERENCES uyeler(id)         # Üye ilişkisi
);
'''
```

### Ödev 2: Okul Yönetim Sistemi
Gerçek bir okul sistemini modelleyen bir program yazın:

**Gereksinimler:**
- Öğrenci işlemleri: Kayıt, güncelleme
- Ders işlemleri: Ekleme, düzenleme
- Not işlemleri: Vize/final girişi
- Raporlama: Sınıf geçme durumu

```python
# Örnek tablo yapıları
'''
CREATE TABLE ogrenciler (
    ogrenci_no INTEGER PRIMARY KEY,  # Öğrenci numarası
    ad TEXT NOT NULL,               # Öğrenci adı
    soyad TEXT NOT NULL,            # Öğrenci soyadı
    sinif TEXT                      # Sınıf bilgisi
);

CREATE TABLE dersler (
    ders_kodu TEXT PRIMARY KEY,     # Ders kodu (örn: MAT101)
    ders_adi TEXT NOT NULL,         # Dersin adı
    kredi INTEGER                   # Dersin kredisi
);

CREATE TABLE notlar (
    id INTEGER PRIMARY KEY,          # Not kaydı numarası
    ogrenci_no INTEGER,             # Hangi öğrenci?
    ders_kodu TEXT,                 # Hangi ders?
    vize INTEGER,                   # Vize notu
    final INTEGER,                  # Final notu
    ortalama REAL GENERATED ALWAYS AS ((vize * 0.4) + (final * 0.6)) VIRTUAL,  # Otomatik hesaplama
    FOREIGN KEY (ogrenci_no) REFERENCES ogrenciler(ogrenci_no),  # Öğrenci ilişkisi
    FOREIGN KEY (ders_kodu) REFERENCES dersler(ders_kodu)        # Ders ilişkisi
);
'''
```

## 💡 İpuçları ve Püf Noktalar

### 1. Güvenli SQL Sorguları
SQL Injection saldırılarından korunmak için parametreli sorgular kullanın:

```python
# KÖTÜ (SQL Injection riski)
ad = input("Kitap adı: ")
cursor.execute(f"SELECT * FROM kitaplar WHERE ad = '{ad}'")  # Tehlikeli!

# İYİ (Güvenli)
ad = input("Kitap adı: ")
cursor.execute("SELECT * FROM kitaplar WHERE ad = ?", (ad,))  # Güvenli!
```

### 2. Veritabanı Bağlantısı
Bağlantıyı doğru şekilde kapatmayı unutmayın:

```python
# Doğru kullanım
try:
    conn = sqlite3.connect('veritabani.db')
    # İşlemler...
finally:
    conn.close()  # Her durumda bağlantıyı kapat

# Daha iyi kullanım (with bloğu)
with sqlite3.connect('veritabani.db') as conn:
    # İşlemler...
    # Blok bitince otomatik kapanır
```

### 3. Hata Yönetimi
Veritabanı işlemlerinde her zaman hata kontrolü yapın:

```python
def guvenli_islem():
    try:
        # Veritabanı işlemleri
        cursor.execute("SELECT * FROM tablo")
        return "İşlem başarılı"
    except sqlite3.Error as e:
        return f"Hata: {str(e)}"
    except Exception as e:
        return f"Beklenmeyen hata: {str(e)}"
``` 