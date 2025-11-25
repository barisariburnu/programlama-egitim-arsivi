# 🗄️ SQL Eğitim Materyalleri

Bu bölüm, SQL (Structured Query Language) öğrenmek isteyenler için hazırlanmış eğitim materyallerini içerir.

## 📚 İçerik

### HKMO Temel SQL Eğitimi

22-23 Aralık 2021 tarihlerinde HKMO (Harita ve Kadastro Mühendisleri Odası) Bursa Şubesi Temel ÖZTÜRK Konferans Salonunda gerçekleştirilen SQL eğitimi materyalleri.

**Dizin:** [`hkmo-temel-sql-egitimi/`](hkmo-temel-sql-egitimi/)

#### 📂 İçerikler
- **Shape Dosyaları**: Coğrafi veri örnekleri
- **SQL Sorguları**: Pratik SQL sorgu örnekleri
- **Sunum Materyalleri**: Eğitim sunumları

#### 📖 Konu Başlıkları
- SQL temelleri
- SELECT sorguları
- WHERE koşulları
- JOIN işlemleri
- Aggregate fonksiyonlar
- GROUP BY ve HAVING
- Coğrafi veri sorguları (PostGIS)

## 🎯 Kimler İçin?

- SQL öğrenmeye yeni başlayanlar
- Veritabanı yönetimi öğrenmek isteyenler
- Coğrafi bilgi sistemleri (CBS) ile ilgilenenler
- Harita mühendisliği öğrencileri

## 🚀 Nasıl Kullanılır?

### 1. Online SQL Editörleri

Practice için online SQL editörlerini kullanabilirsiniz:

- **[SQL Test](https://sqltest.net/)** - Hazır veritabanı ile pratik
- **[Tutorial Republic SQL Codelab](https://www.tutorialrepublic.com/codelab.php?topic=sql&file=select-all)** - İnteraktif örnekler

### 2. Yerel Veritabanı

PostgreSQL veya MySQL kurarak kendi bilgisayarınızda çalışabilirsiniz:

#### PostgreSQL Kurulumu (Windows)
```bash
# PostgreSQL'i indirin: https://www.postgresql.org/download/

# pgAdmin ile bağlanın
# Veritabanı oluşturun
# SQL sorgularını çalıştırın
```

#### Docker ile PostgreSQL
```bash
# PostgreSQL container başlat
docker run --name postgres-egitim -e POSTGRES_PASSWORD=mysecretpassword -d postgres

# Container'a bağlan
docker exec -it postgres-egitim psql -U postgres
```

### 3. Shape Dosyalarını Yükleme

PostGIS ile coğrafi verileri kullanmak için:

```bash
# PostGIS eklentisini aktif edin
CREATE EXTENSION postgis;

# Shape dosyasını yükleyin (shp2pgsql aracı ile)
shp2pgsql -s 4326 dosya.shp tablo_adi | psql -d veritabani_adi
```

## 📖 Öğrenme Yolu

### Başlangıç Seviyesi
1. SQL nedir, neden kullanılır?
2. Temel SELECT sorguları
3. WHERE ile filtreleme
4. ORDER BY ile sıralama

### Orta Seviye
1. JOIN işlemleri (INNER, LEFT, RIGHT, FULL)
2. Aggregate fonksiyonlar (COUNT, SUM, AVG, MAX, MIN)
3. GROUP BY ve HAVING
4. Subquery'ler

### İleri Seviye
1. Window functions
2. Common Table Expressions (CTE)
3. Stored procedures
4. Triggers
5. Performance optimization

## 📚 Ek Kaynaklar

### Türkçe Kaynaklar
- [W3Schools SQL Tutorial (Türkçe)](https://www.w3schools.com/sql/default.asp)
- [SQL Dersleri](https://www.sqldersleri.com/)

### Sunum ve Dökümanlar
- [SQL Yapısal Sorgulama Dili (PDF)](https://yunus.hacettepe.edu.tr/~selcen10/veri%20tabani/VTYS-SQL_YAPISAL_SORGULAMA_DiLi.pdf)

### Online Pratik
- [SQL Zoo](https://sqlzoo.net/)
- [HackerRank SQL](https://www.hackerrank.com/domains/sql)
- [LeetCode SQL](https://leetcode.com/problemset/database/)

### Veritabanı Sistemleri
- [PostgreSQL Resmi Dokümantasyon](https://www.postgresql.org/docs/)
- [MySQL Resmi Dokümantasyon](https://dev.mysql.com/doc/)
- [SQLite Dokümantasyon](https://www.sqlite.org/docs.html)

## 🛠️ Araçlar

### Veritabanı Yönetim Araçları
- **pgAdmin** - PostgreSQL için
- **MySQL Workbench** - MySQL için
- **DBeaver** - Tüm veritabanları için (ücretsiz, açık kaynak)
- **HeidiSQL** - Windows için hafif SQL editörü

### Komut Satırı Araçları
- **psql** - PostgreSQL command line
- **mysql** - MySQL command line
- **sqlite3** - SQLite command line

## 💡 Pratik Önerileri

### Günlük Pratik
1. Basit sorgularla başlayın
2. Her gün yeni bir SQL kavramı öğrenin
3. Online platformlarda sorular çözün
4. Kendi veritabanınızı oluşturun

### Proje Fikirleri
1. Kişisel blog veritabanı
2. E-ticaret sistemi veritabanı
3. Öğrenci yönetim sistemi
4. Envanter takip sistemi

## 🤝 Katkıda Bulunma

SQL eğitim materyallerine katkıda bulunmak için:

1. Yeni SQL örnekleri ekleyin
2. Farklı veritabanı sistemleri için notlar ekleyin
3. Pratik sorular ve çözümleri paylaşın
4. Hataları düzeltin ve iyileştirmeler önerin

Detaylı bilgi için ana [CONTRIBUTING.md](../CONTRIBUTING.md) dosyasına bakın.

## 📝 Notlar

- SQL standart bir dildir ancak veritabanı sistemlerine göre küçük farklılıklar gösterebilir
- PostgreSQL, MySQL, SQLite, Oracle, MS SQL Server gibi farklı sistemler mevcuttur
- Coğrafi veri işlemleri için PostGIS (PostgreSQL) önerilir

## 📞 İletişim ve Destek

- **Sorular**: GitHub Issues bölümünden soru sorabilirsiniz
- **Tartışmalar**: GitHub Discussions kullanabilirsiniz
- **Hatalar**: Issue açarak bildirebilirsiniz

## 📝 Lisans

Bu materyaller MIT Lisansı altında lisanslanmıştır. Detaylar için [LICENSE](../LICENSE) dosyasına bakın.

---

⭐ İyi öğrenmeler! SQL dünyasına hoş geldiniz!
