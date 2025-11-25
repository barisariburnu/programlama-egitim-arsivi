# 🐍 Python Eğitim Materyalleri

Bu bölüm, Python programlama dilini öğrenmek isteyenler için hazırlanmış kapsamlı eğitim materyallerini içerir.

## 📚 Dokümantasyon

Python'u temel seviyeden ileri seviyeye öğrenmek için hazırlanmış dokümantasyon:

### Temel Seviye
1. [Programlamaya Giriş](docs/01-programlamaya-giris.md) - Python'a ilk adımlar
2. [Kontrol Yapıları](docs/02-kontrol-yapilari.md) - if, for, while yapıları
3. [Fonksiyonlar ve Modüller](docs/03-fonksiyonlar-moduller.md) - Fonksiyon yazma ve modül kullanımı
4. [Veri Yapıları](docs/04-veri-yapilari.md) - Liste, tuple, dictionary, set

### Orta Seviye
5. [Nesne Yönelimli Programlama](docs/05-nesne-yonelimli-programlama.md) - Class, nesne, inheritance
6. [Veritabanı İşlemleri](docs/06-veritabani-islemleri.md) - SQLite kullanımı
7. [Hata Yönetimi ve Debug](docs/07-hata-yonetimi-debug.md) - Exception handling, debugging
8. [Algoritma ve Veri Yapıları](docs/08-algoritma-veri-yapilari.md) - Temel algoritmalar

### İleri Seviye
9. [Düzenli İfadeler (Regex)](docs/09-duzenli-ifadeler.md) - Metin işleme ve pattern matching
10. [Dosya İşlemleri](docs/10-dosya-islemleri.md) - Dosya okuma/yazma işlemleri
11. [İleri Seviye Python](docs/10-ileri-seviye-python.md) - Decorators, generators, context managers
12. [Django Temelleri](docs/11-django-temelleri.md) - Web framework'e giriş
13. [Context Manager](docs/12-context-manager.md) - With statement ve context manager'lar

## 💡 Örnekler

Tek dosyalık, kolay anlaşılır Python örnekleri:

- **[Kütüphane Yönetim Sistemi](ornekler/kutuphane_sistemi.py)**
  - Liste ve dictionary kullanımı
  - Class yapısı
  - CRUD işlemleri
  - Kullanıcı etkileşimi

## 🚀 Projeler

Gerçek dünya senaryolarına dayanan, çok dosyalı uygulamalı projeler:

### [Mini Blog Sistemi](projeler/mini-blog/)

Tam özellikli bir blog sistemi örneği.

**Özellikler:**
- 👤 Kullanıcı kayıt ve giriş sistemi
- 📝 Yazı oluşturma, düzenleme, silme (CRUD)
- 📁 Kategori yönetimi
- 🏷️ Etiket sistemi
- 💬 Yorum sistemi
- 📊 Görüntülenme takibi

**Kullanılan Teknolojiler:**
- SQLite veritabanı
- OOP (Nesne Yönelimli Programlama)
- Context Manager
- CRUD işlemleri

**Kurulum:**
```bash
cd projeler/mini-blog
pip install -r requirements.txt
python main.py
```

## 🎯 Öğrenme Yolu

### 1. Başlangıç (Tavsiye edilen sıra)
1. Dokümantasyonu sırasıyla okuyun
2. Her bölümdeki kod örneklerini çalıştırın
3. Kendiniz benzer kodlar yazmaya çalışın

### 2. Pratik Yapma
1. Örnek projeleri inceleyin
2. Kodları satır satır okuyup anlayın
3. Değişiklikler yaparak deneyler yapın

### 3. Uygulama Geliştirme
1. Mini projeleri baştan sona çalışın
2. Kendi fikirlerinizi ekleyin
3. Yeni özellikler geliştirin

## 📖 Kullanım Önerileri

### Yeni Başlayanlar İçin
- Her gün düzenli olarak çalışın (1-2 saat)
- Kod yazarken deneme yanılma yapmaktan çekinmeyin
- Hataları okuyup anlamaya çalışın
- Öğrendiklerinizi not alın

### İleri Seviye İçin
- Projeleri genişletin
- Yeni özellikler ekleyin
- Farklı kütüphaneler deneyin
- Açık kaynak projelere katkıda bulunun

## 🛠️ Gereksinimler

### Temel Gereksinimler
- Python 3.8 veya üzeri
- Bir kod editörü (VS Code, PyCharm, Sublime Text vb.)
- Temel terminal/komut satırı bilgisi

### İsteğe Bağlı
- Git (versiyon kontrolü için)
- Virtual environment (projeler için)

## 💻 Python Kurulumu

### Windows
```bash
# Python'u indirin: https://www.python.org/downloads/
# Kurulumda "Add Python to PATH" seçeneğini işaretleyin

# Kurulumu kontrol edin
python --version
```

### Linux/Mac
```bash
# Çoğu sistemde Python yüklü gelir
python3 --version

# Yoksa paket yöneticisiyle kurun
sudo apt-get install python3  # Ubuntu/Debian
brew install python3          # macOS
```

## 🔧 Geliştirme Ortamı

### Virtual Environment Oluşturma
```bash
# Virtual environment oluştur
python -m venv venv

# Aktif et (Windows)
venv\Scripts\activate

# Aktif et (Linux/Mac)
source venv/bin/activate

# Paketleri yükle
pip install -r requirements.txt
```

## 📚 Ek Kaynaklar

### Resmi Dokümantasyon
- [Python Resmi Dokümantasyonu](https://docs.python.org/3/)
- [PEP 8 - Python Stil Rehberi](https://peps.python.org/pep-0008/)

### Türkçe Kaynaklar
- [Python.tc](https://python.tc/)
- [İstihza Python](https://python-istihza.yazbel.com/)

### Pratik Yapma
- [HackerRank](https://www.hackerrank.com/domains/python)
- [LeetCode](https://leetcode.com/)
- [Codewars](https://www.codewars.com/)

## 🤝 Katkıda Bulunma

Bu Python eğitim materyallerine katkıda bulunmak için:

1. Yeni Python konuları ekleyin
2. Mevcut dokümantasyonu iyileştirin
3. Yeni örnek projeler ekleyin
4. Hataları bildirin ve düzeltin

Detaylı bilgi için ana [CONTRIBUTING.md](../../CONTRIBUTING.md) dosyasına bakın.

## 📝 Lisans

Bu materyaller MIT Lisansı altında lisanslanmıştır. Detaylar için [LICENSE](../../LICENSE) dosyasına bakın.

---

⭐ İyi öğrenmeler! Sorularınız için issue açmaktan çekinmeyin.
