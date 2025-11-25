import sqlite3

class Database:
    def __init__(self, db_name='blog.db'):
        """Veritabanı bağlantısını başlatır ve tabloları oluşturur"""
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.tablolari_olustur()
    
    def tablolari_olustur(self):
        """Blog sistemi için gerekli tabloları oluşturur"""
        # Kullanıcılar tablosu
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS kullanicilar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kullanici_adi TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                parola TEXT NOT NULL,
                ad_soyad TEXT,
                kayit_tarihi DATETIME NOT NULL,
                son_giris DATETIME
            )
        ''')
        
        # Kategoriler tablosu
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS kategoriler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad TEXT UNIQUE NOT NULL,
                aciklama TEXT
            )
        ''')
        
        # Yazılar tablosu
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS yazilar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                baslik TEXT NOT NULL,
                icerik TEXT NOT NULL,
                yazar_id INTEGER NOT NULL,
                kategori_id INTEGER,
                olusturma_tarihi DATETIME NOT NULL,
                guncelleme_tarihi DATETIME,
                goruntulenme INTEGER DEFAULT 0,
                durum TEXT DEFAULT 'taslak',
                FOREIGN KEY (yazar_id) REFERENCES kullanicilar (id),
                FOREIGN KEY (kategori_id) REFERENCES kategoriler (id)
            )
        ''')
        
        # Yorumlar tablosu
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS yorumlar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                yazi_id INTEGER NOT NULL,
                yazar_id INTEGER NOT NULL,
                icerik TEXT NOT NULL,
                olusturma_tarihi DATETIME NOT NULL,
                durum TEXT DEFAULT 'beklemede',
                FOREIGN KEY (yazi_id) REFERENCES yazilar (id),
                FOREIGN KEY (yazar_id) REFERENCES kullanicilar (id)
            )
        ''')
        
        # Etiketler tablosu
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS etiketler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ad TEXT UNIQUE NOT NULL
            )
        ''')
        
        # Yazı-Etiket ilişki tablosu
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS yazi_etiketler (
                yazi_id INTEGER,
                etiket_id INTEGER,
                PRIMARY KEY (yazi_id, etiket_id),
                FOREIGN KEY (yazi_id) REFERENCES yazilar (id),
                FOREIGN KEY (etiket_id) REFERENCES etiketler (id)
            )
        ''')
        
        self.conn.commit()
    
    def baglanti_kapat(self):
        """Veritabanı bağlantısını kapatır"""
        self.conn.close()
    
    def __enter__(self):
        """Context manager başlangıcı"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager bitişi"""
        self.baglanti_kapat() 