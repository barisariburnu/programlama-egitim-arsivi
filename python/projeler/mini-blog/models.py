from datetime import datetime
import hashlib
import sqlite3
from database import Database

class Kullanici:
    def __init__(self, db):
        self.db = db
    
    def kayit(self, kullanici_adi, email, parola, ad_soyad=None):
        """Yeni kullanıcı kaydı oluşturur"""
        try:
            # Parolayı hashle
            parola_hash = hashlib.sha256(parola.encode()).hexdigest()
            
            self.db.cursor.execute('''
                INSERT INTO kullanicilar (kullanici_adi, email, parola, ad_soyad, kayit_tarihi)
                VALUES (?, ?, ?, ?, ?)
            ''', (kullanici_adi, email, parola_hash, ad_soyad, datetime.now()))
            self.db.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
    
    def giris(self, kullanici_adi, parola):
        """Kullanıcı girişi yapar"""
        parola_hash = hashlib.sha256(parola.encode()).hexdigest()
        
        self.db.cursor.execute('''
            SELECT id, kullanici_adi, email, ad_soyad
            FROM kullanicilar
            WHERE kullanici_adi = ? AND parola = ?
        ''', (kullanici_adi, parola_hash))
        
        kullanici = self.db.cursor.fetchone()
        if kullanici:
            # Son giriş tarihini güncelle
            self.db.cursor.execute('''
                UPDATE kullanicilar SET son_giris = ? WHERE id = ?
            ''', (datetime.now(), kullanici[0]))
            self.db.conn.commit()
            return kullanici
        return None

class Yazi:
    def __init__(self, db):
        self.db = db
    
    def olustur(self, baslik, icerik, yazar_id, kategori_id=None, etiketler=None):
        """Yeni yazı oluşturur"""
        try:
            # Yazıyı ekle
            self.db.cursor.execute('''
                INSERT INTO yazilar (baslik, icerik, yazar_id, kategori_id, olusturma_tarihi)
                VALUES (?, ?, ?, ?, ?)
            ''', (baslik, icerik, yazar_id, kategori_id, datetime.now()))
            
            yazi_id = self.db.cursor.lastrowid
            
            # Etiketleri ekle
            if etiketler:
                for etiket in etiketler:
                    # Önce etiketi ekle veya var olanı bul
                    self.db.cursor.execute('''
                        INSERT OR IGNORE INTO etiketler (ad) VALUES (?)
                    ''', (etiket,))
                    
                    # Etiket ID'sini al
                    self.db.cursor.execute('SELECT id FROM etiketler WHERE ad = ?', (etiket,))
                    etiket_id = self.db.cursor.fetchone()[0]
                    
                    # Yazı-Etiket ilişkisini kur
                    self.db.cursor.execute('''
                        INSERT INTO yazi_etiketler (yazi_id, etiket_id)
                        VALUES (?, ?)
                    ''', (yazi_id, etiket_id))
            
            self.db.conn.commit()
            return yazi_id
        except Exception as e:
            print(f"Hata: {e}")
            return None
    
    def guncelle(self, yazi_id, baslik=None, icerik=None, kategori_id=None, etiketler=None):
        """Yazıyı günceller"""
        try:
            update_fields = []
            params = []
            
            if baslik:
                update_fields.append("baslik = ?")
                params.append(baslik)
            if icerik:
                update_fields.append("icerik = ?")
                params.append(icerik)
            if kategori_id:
                update_fields.append("kategori_id = ?")
                params.append(kategori_id)
            
            if update_fields:
                update_fields.append("guncelleme_tarihi = ?")
                params.append(datetime.now())
                params.append(yazi_id)
                
                query = f'''
                    UPDATE yazilar 
                    SET {", ".join(update_fields)}
                    WHERE id = ?
                '''
                self.db.cursor.execute(query, params)
                
                # Etiketleri güncelle
                if etiketler is not None:
                    # Eski etiketleri sil
                    self.db.cursor.execute('''
                        DELETE FROM yazi_etiketler WHERE yazi_id = ?
                    ''', (yazi_id,))
                    
                    # Yeni etiketleri ekle
                    for etiket in etiketler:
                        self.db.cursor.execute('''
                            INSERT OR IGNORE INTO etiketler (ad) VALUES (?)
                        ''', (etiket,))
                        
                        self.db.cursor.execute('SELECT id FROM etiketler WHERE ad = ?', (etiket,))
                        etiket_id = self.db.cursor.fetchone()[0]
                        
                        self.db.cursor.execute('''
                            INSERT INTO yazi_etiketler (yazi_id, etiket_id)
                            VALUES (?, ?)
                        ''', (yazi_id, etiket_id))
                
                self.db.conn.commit()
                return True
        except Exception as e:
            print(f"Hata: {e}")
            return False
    
    def sil(self, yazi_id):
        """Yazıyı siler"""
        try:
            # Önce yazıya ait etiket ilişkilerini sil
            self.db.cursor.execute('DELETE FROM yazi_etiketler WHERE yazi_id = ?', (yazi_id,))
            # Sonra yazıya ait yorumları sil
            self.db.cursor.execute('DELETE FROM yorumlar WHERE yazi_id = ?', (yazi_id,))
            # En son yazıyı sil
            self.db.cursor.execute('DELETE FROM yazilar WHERE id = ?', (yazi_id,))
            
            self.db.conn.commit()
            return True
        except Exception as e:
            print(f"Hata: {e}")
            return False
    
    def getir(self, yazi_id):
        """Yazı detaylarını getirir"""
        try:
            # Yazı bilgilerini al
            self.db.cursor.execute('''
                SELECT y.*, k.kullanici_adi, kat.ad as kategori_adi
                FROM yazilar y
                LEFT JOIN kullanicilar k ON y.yazar_id = k.id
                LEFT JOIN kategoriler kat ON y.kategori_id = kat.id
                WHERE y.id = ?
            ''', (yazi_id,))
            yazi = self.db.cursor.fetchone()
            
            if yazi:
                # Yazının etiketlerini al
                self.db.cursor.execute('''
                    SELECT e.ad
                    FROM etiketler e
                    JOIN yazi_etiketler ye ON e.id = ye.etiket_id
                    WHERE ye.yazi_id = ?
                ''', (yazi_id,))
                etiketler = [row[0] for row in self.db.cursor.fetchall()]
                
                # Görüntülenme sayısını artır
                self.db.cursor.execute('''
                    UPDATE yazilar 
                    SET goruntulenme = goruntulenme + 1 
                    WHERE id = ?
                ''', (yazi_id,))
                self.db.conn.commit()
                
                return {
                    'id': yazi[0],
                    'baslik': yazi[1],
                    'icerik': yazi[2],
                    'yazar_id': yazi[3],
                    'kategori_id': yazi[4],
                    'olusturma_tarihi': yazi[5],
                    'guncelleme_tarihi': yazi[6],
                    'goruntulenme': yazi[7],
                    'durum': yazi[8],
                    'yazar_adi': yazi[9],
                    'kategori_adi': yazi[10],
                    'etiketler': etiketler
                }
            return None
        except Exception as e:
            print(f"Hata: {e}")
            return None

class Yorum:
    def __init__(self, db):
        self.db = db
    
    def ekle(self, yazi_id, yazar_id, icerik):
        """Yeni yorum ekler"""
        try:
            self.db.cursor.execute('''
                INSERT INTO yorumlar (yazi_id, yazar_id, icerik, olusturma_tarihi)
                VALUES (?, ?, ?, ?)
            ''', (yazi_id, yazar_id, icerik, datetime.now()))
            self.db.conn.commit()
            return True
        except Exception as e:
            print(f"Hata: {e}")
            return False
    
    def listele(self, yazi_id):
        """Yazıya ait yorumları listeler"""
        self.db.cursor.execute('''
            SELECT y.*, k.kullanici_adi
            FROM yorumlar y
            JOIN kullanicilar k ON y.yazar_id = k.id
            WHERE y.yazi_id = ? AND y.durum = 'onaylandi'
            ORDER BY y.olusturma_tarihi DESC
        ''', (yazi_id,))
        return self.db.cursor.fetchall()

class Kategori:
    def __init__(self, db):
        self.db = db
    
    def ekle(self, ad, aciklama=None):
        """Yeni kategori ekler"""
        try:
            self.db.cursor.execute('''
                INSERT INTO kategoriler (ad, aciklama)
                VALUES (?, ?)
            ''', (ad, aciklama))
            self.db.conn.commit()
            return True
        except Exception as e:
            print(f"Hata: {e}")
            return False
    
    def listele(self):
        """Tüm kategorileri listeler"""
        self.db.cursor.execute('SELECT * FROM kategoriler ORDER BY ad')
        return self.db.cursor.fetchall() 