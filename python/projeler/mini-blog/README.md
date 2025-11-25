# 📝 Mini Blog Sistemi

Python ve SQLite kullanarak geliştirilmiş, tam özellikli bir blog yönetim sistemi.

## 🎯 Proje Hakkında

Bu proje, Python öğrenenlerin gerçek bir uygulama üzerinde pratik yapabilmeleri için hazırlanmış örnek bir blog sistemidir. Nesne Yönelimli Programlama (OOP), veritabanı işlemleri, CRUD operasyonları gibi temel programlama kavramlarını içerir.

## ✨ Özellikler

### 👤 Kullanıcı Yönetimi
- Kullanıcı kaydı (email, kullanıcı adı, şifre)
- Kullanıcı girişi
- Kullanıcı profilleri

### 📝 Yazı Yönetimi
- Yeni yazı oluşturma
- Yazı düzenleme
- Yazı silme
- Yazı listeleme
- Yazı kategorilendirme
- Yazılara etiket ekleme
- Görüntülenme sayısı takibi

### 📁 Kategori Sistemi
- Kategori oluşturma
- Kategorilere göre yazı filtreleme
- Kategori listeleme

### 🏷️ Etiket Sistemi
- Yazılara çoklu etiket ekleme
- Etiketlere göre filtreleme

### 💬 Yorum Sistemi
- Yazılara yorum yapma
- Yorum listeleme

## 🛠️ Kullanılan Teknolojiler

- **Python 3.8+**: Ana programlama dili
- **SQLite**: Veritabanı sistemi
- **OOP**: Nesne yönelimli tasarım
- **Context Manager**: Kaynak yönetimi (`with` statement)

## 📁 Dosya Yapısı

```
mini-blog/
├── README.md              # Bu dosya
├── requirements.txt       # Python bağımlılıkları
├── main.py               # Ana program ve menü sistemi
├── database.py           # Veritabanı bağlantı ve tablo oluşturma
├── models.py             # Veri modelleri (Kullanıcı, Yazı, Yorum, Kategori)
└── blog.db               # SQLite veritabanı (çalıştırınca otomatik oluşur)
```

## 🚀 Kurulum ve Çalıştırma

### 1. Gereksinimler

- Python 3.8 veya üzeri
- pip (Python paket yöneticisi)

### 2. Kurulum

```bash
# Projeyi klonlayın
git clone https://github.com/barisariburnu/programlama-egitim-arsivi.git
cd programlama-egitim-arsivi/python/projeler/mini-blog

# Bağımlılıkları yükleyin
pip install -r requirements.txt
```

### 3. Çalıştırma

```bash
# Programı başlatın
python main.py
```

## 📖 Kullanım Kılavuzu

### İlk Başlangıç

1. Programı çalıştırın
2. Ana menüden "5. Örnek Verileri Yükle" seçeneğini seçin
3. "1. Giriş Yap" ile örnek kullanıcı ile giriş yapın:
   - Kullanıcı adı: `admin`
   - Şifre: `1234`

### Yeni Kullanıcı Kaydı

```
Ana Menü > 2. Kayıt Ol
- Kullanıcı adınızı girin
- E-posta adresinizi girin
- Şifrenizi girin
- Ad soyadınızı girin
```

### Yazı Oluşturma

```
Giriş Yap > 1. Yeni Yazı Ekle
- Başlık girin
- İçerik girin
- Kategori seçin
- Etiketleri virgülle ayırarak girin
```

## 🗄️ Veritabanı Şeması

### Tablolar

- **kullanicilar**: Kullanıcı bilgileri
- **yazilar**: Blog yazıları
- **kategoriler**: Kategori bilgileri
- **yorumlar**: Yazılara yapılan yorumlar
- **etiketler**: Etiket bilgileri
- **yazi_etiketler**: Yazı-etiket ilişkisi

## 📚 Öğrenilen Kavramlar

### Python Kavramları
- Class ve Object kullanımı
- Inheritance (Kalıtım)
- Context Manager (`__enter__`, `__exit__`)
- Exception Handling
- Datetime işlemleri

### Veritabanı Kavramları
- SQLite veritabanı oluşturma
- Tablo tasarımı
- CRUD işlemleri (Create, Read, Update, Delete)
- Foreign Key ilişkileri
- JOIN sorguları
- Parametreli sorgular (SQL injection koruması)

## 🔧 Özelleştirme

### Veritabanı Dosyası Konumunu Değiştirme

`database.py` dosyasında:

```python
# Varsayılan
db = Database()  # blog.db oluşturur

# Özel konum
db = Database('path/to/custom.db')
```

## 🐛 Bilinen Sorunlar ve Sınırlamalar

⚠️ **DİKKAT**: Bu proje eğitim amaçlıdır. Üretim ortamında kullanmayın!

- Şifreler plain text olarak saklanıyor (bcrypt kullanılmalı)
- Session yönetimi yok
- CSRF koruması yok
- Input validation eksik

## 🎓 Öğrenme Yolu

### Başlangıç Seviyesi
1. `database.py` dosyasını inceleyin - Veritabanı nasıl oluşturuluyor?
2. `models.py` dosyasını inceleyin - Class'lar nasıl çalışıyor?
3. `main.py` dosyasını inceleyin - Menü sistemi nasıl yapılmış?

### Orta Seviye
1. Yeni bir özellik ekleyin (örn: beğeni sistemi)
2. Kodları refactor edin
3. Hata yönetimini geliştirin

### İleri Seviye
1. Web arayüzü ekleyin (Flask/Django)
2. REST API yapın
3. PostgreSQL'e geçin

## 🤝 Katkıda Bulunma

Bu projeye katkıda bulunmak için ana [CONTRIBUTING.md](../../../../CONTRIBUTING.md) dosyasına bakın.

## 📝 Lisans

MIT Lisansı - Detaylar için [LICENSE](../../../../LICENSE) dosyasına bakın.

---

⭐ Faydalı bulduysanız projeye yıldız vermeyi unutmayın!

**Happy Coding!** 🎉