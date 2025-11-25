# HKMO Temel SQL Eğitimi

22-23 Aralık 2021 tarihlerinde **HKMO (Harita ve Kadastro Mühendisleri Odası) Bursa Şubesi** Temel ÖZTÜRK Konferans Salonunda gerçekleştirilen SQL eğitiminde kullanılan dokümanlar ve materyaller.

## 📋 Eğitim Hakkında

**Tarih**: 22-23 Aralık 2021  
**Yer**: HKMO Bursa Şubesi - Temel ÖZTÜRK Konferans Salonu  
**Konu**: Temel SQL ve Coğrafi Veri İşlemleri  

## 📂 İçerik

### 📁 Shape Dosyaları
Coğrafi veri örnekleri ve CBS (Coğrafi Bilgi Sistemleri) uygulamaları için kullanılan shape dosyaları.

**Dizin**: [`shape/`](shape/)

### 📝 SQL Sorguları
Eğitimde kullanılan örnek SQL sorguları ve uygulamaları.

**Dizin**: [`sorgular/`](sorgular/)

## 🎓 Eğitim Materyalleri

### Sunum
- [SQL Yapısal Sorgulama Dili (PDF)](https://yunus.hacettepe.edu.tr/~selcen10/veri%20tabani/VTYS-SQL_YAPISAL_SORGULAMA_DiLi.pdf)

### Online Test Veritabanları
Pratik yapmak için kullanabileceğiniz online SQL editörleri:

- [Tutorial Republic - SQL Codelab](https://www.tutorialrepublic.com/codelab.php?topic=sql&file=select-all) - İnteraktif SQL örnekleri
- [SQLTest.net](https://sqltest.net/) - Online SQL test ortamı

### Ek Kaynaklar
- [W3Schools SQL Tutorial](https://www.w3schools.com/sql/default.asp) - Detaylı SQL referansı

## 🚀 Kullanım

### Tüm İçeriği İndirme
```bash
# Git ile klonlama
git clone https://github.com/barisariburnu/programlama-egitim-arsivi.git
cd programlama-egitim-arsivi/sql/hkmo-temel-sql-egitimi
```

### Shape Dosyalarını Yükleme
PostGIS kullanarak shape dosyalarını PostgreSQL'e yüklemek için:

```bash
# PostGIS eklentisini aktifleştir
CREATE EXTENSION postgis;

# Shape dosyasını PostgreSQL'e yükle
shp2pgsql -s 4326 shape/dosya_adi.shp tablo_adi | psql -d veritabani_adi
```

## 🎯 Öğrenme Hedefleri

1. SQL temellerini kavrama
2. Veritabanı sorgularını yazabilme
3. Coğrafi veri işlemleri yapabilme
4. PostGIS ile mekansal sorgular oluşturma
5. Gerçek dünya verileriyle çalışma

## 📚 Konu Başlıkları

- SQL Nedir?
- Veritabanı Kavramları
- SELECT Sorguları
- WHERE Koşulları
- JOIN İşlemleri
- Aggregate Fonksiyonlar
- GROUP BY ve HAVING
- Coğrafi Veri İşlemleri
- PostGIS Temelleri

## 💻 Gereksinimler

### Yazılımlar
- PostgreSQL (önerilen versiyon 12+)
- PostGIS eklentisi
- pgAdmin veya benzeri veritabanı yönetim aracı
- QGIS (shape dosyalarını görüntülemek için)

### Bilgi Düzeyi
- Temel bilgisayar kullanımı
- Temel programlama mantığı (opsiyonel)

## 🤝 Katkıda Bulunma

Bu eğitim materyallerini geliştirmek için:
- Yeni örnekler ekleyebilirsiniz
- Hataları düzeltebilirsiniz
- Ek kaynaklar önerebilirsiniz

Detaylar için ana [CONTRIBUTING.md](../../../CONTRIBUTING.md) dosyasına bakın.

## 📝 Lisans

Bu materyaller MIT Lisansı altında lisanslanmıştır. Detaylar için [LICENSE](../../../LICENSE) dosyasına bakın.

## 🙏 Teşekkürler

HKMO Bursa Şubesi'ne eğitim için sağladıkları imkanlar nedeniyle teşekkür ederiz.

---

⭐ Faydalı bulduysanız projeye yıldız vermeyi unutmayın!
