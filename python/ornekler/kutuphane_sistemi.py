"""
Mahalle Kütüphanesi Yönetim Sistemi 📚

Hikaye:
Mahallemizin kütüphanecisi Zeynep Hanım, kütüphaneyi modernleştirmek istiyor.
Kitapların takibi, ödünç verme işlemleri ve üye yönetimi için bir sistem geliştirmemizi istedi.
Ayrıca kitap önerileri ve popüler kitapların takibi de yapılacak.

Gereksinimler:
1. Kitap kataloğu yönetimi
2. Üye kaydı ve takibi
3. Ödünç verme/alma işlemleri
4. Kitap önerileri sistemi
"""

from datetime import datetime, timedelta
import json
from collections import defaultdict

class Kitap:
    """Kitap sınıfı"""
    def __init__(self, isbn, ad, yazar, kategori):
        self.isbn = isbn
        self.ad = ad
        self.yazar = yazar
        self.kategori = kategori
        self.durum = "Rafta"  # Rafta, Ödünç Verildi
        self.odunc_alan = None
        self.iade_tarihi = None
        self.odunc_gecmisi = []  # Kitabın popülerliğini ölçmek için
    
    def odunc_ver(self, uye, gun=14):
        """Kitabı ödünç verme"""
        if self.durum == "Rafta":
            self.durum = "Ödünç Verildi"
            self.odunc_alan = uye
            self.iade_tarihi = datetime.now() + timedelta(days=gun)
            self.odunc_gecmisi.append({
                "uye": uye,
                "verilis_tarihi": datetime.now(),
                "iade_tarihi": self.iade_tarihi
            })
            print(f"'{self.ad}' kitabı {uye.ad} {uye.soyad}'a ödünç verildi.")
            return True
        return False
    
    def iade_al(self):
        """Kitabı iade alma"""
        if self.durum == "Ödünç Verildi":
            self.durum = "Rafta"
            self.odunc_alan = None
            self.iade_tarihi = None
            print(f"'{self.ad}' kitabı iade alındı.")
            return True
        return False
    
    def gecikme_kontrolu(self):
        """Gecikme durumunu kontrol etme"""
        if self.durum == "Ödünç Verildi" and self.iade_tarihi:
            if datetime.now() > self.iade_tarihi:
                gecikme = datetime.now() - self.iade_tarihi
                return gecikme.days
        return 0

class Uye:
    """Üye sınıfı"""
    def __init__(self, tc_no, ad, soyad, telefon):
        self.tc_no = tc_no
        self.ad = ad
        self.soyad = soyad
        self.telefon = telefon
        self.odunc_kitaplar = []  # Şu an ödünç aldığı kitaplar
        self.gecmis = []  # Geçmiş ödünç alma kayıtları
        self.ceza_puani = 0  # Gecikmelerden dolayı ceza puanı
    
    def kitap_alabilir_mi(self):
        """Üyenin kitap alıp alamayacağını kontrol etme"""
        return len(self.odunc_kitaplar) < 3 and self.ceza_puani < 100
    
    def kitap_odunc_al(self, kitap):
        """Kitap ödünç alma"""
        if self.kitap_alabilir_mi():
            if kitap.odunc_ver(self):
                self.odunc_kitaplar.append(kitap)
                self.gecmis.append({
                    "kitap": kitap,
                    "islem": "Ödünç Alma",
                    "tarih": datetime.now()
                })
                return True
        return False
    
    def kitap_iade_et(self, kitap):
        """Kitap iade etme"""
        if kitap in self.odunc_kitaplar:
            gecikme = kitap.gecikme_kontrolu()
            if gecikme > 0:
                self.ceza_puani += gecikme * 5  # Her gün için 5 ceza puanı
                print(f"Gecikme cezası: {gecikme} gün * 5 = {gecikme * 5} puan")
            
            kitap.iade_al()
            self.odunc_kitaplar.remove(kitap)
            self.gecmis.append({
                "kitap": kitap,
                "islem": "İade",
                "tarih": datetime.now()
            })
            return True
        return False

class KitapOneriSistemi:
    """Kitap öneri sistemi"""
    def __init__(self):
        self.kategori_puanlari = defaultdict(int)
        self.yazar_puanlari = defaultdict(int)
    
    def kullanici_gecmisini_analiz_et(self, uye):
        """Üyenin okuma geçmişini analiz etme"""
        for kayit in uye.gecmis:
            kitap = kayit["kitap"]
            # Kategori ve yazar puanlarını güncelle
            self.kategori_puanlari[kitap.kategori] += 1
            self.yazar_puanlari[kitap.yazar] += 1
    
    def kitap_onerisi_al(self, kutuphane, uye):
        """Kişiye özel kitap önerileri"""
        self.kullanici_gecmisini_analiz_et(uye)
        
        # En çok okunan kategoriler ve yazarlar
        favori_kategoriler = sorted(
            self.kategori_puanlari.items(),
            key=lambda x: x[1],
            reverse=True
        )[:2]
        
        favori_yazarlar = sorted(
            self.yazar_puanlari.items(),
            key=lambda x: x[1],
            reverse=True
        )[:2]
        
        oneriler = []
        for kitap in kutuphane.kitaplar:
            if kitap.durum == "Rafta" and kitap not in uye.gecmis:
                # Favori kategori veya yazardan ise öner
                if kitap.kategori in [k[0] for k in favori_kategoriler] or \
                   kitap.yazar in [y[0] for y in favori_yazarlar]:
                    oneriler.append(kitap)
        
        return oneriler[:5]  # En fazla 5 öneri

class Kutuphane:
    """Ana sistem sınıfı"""
    def __init__(self):
        self.kitaplar = []
        self.uyeler = []
        self.oneri_sistemi = KitapOneriSistemi()
    
    def kitap_ekle(self, isbn, ad, yazar, kategori):
        """Yeni kitap ekleme"""
        kitap = Kitap(isbn, ad, yazar, kategori)
        self.kitaplar.append(kitap)
        print(f"Yeni kitap eklendi: {ad}")
        return kitap
    
    def uye_ekle(self, tc_no, ad, soyad, telefon):
        """Yeni üye ekleme"""
        uye = Uye(tc_no, ad, soyad, telefon)
        self.uyeler.append(uye)
        print(f"Yeni üye eklendi: {ad} {soyad}")
        return uye
    
    def kitap_ara(self, **kwargs):
        """Kitap arama (isbn, ad, yazar veya kategoriye göre)"""
        sonuclar = []
        for kitap in self.kitaplar:
            eslesme = True
            for key, value in kwargs.items():
                if getattr(kitap, key).lower() != value.lower():
                    eslesme = False
                    break
            if eslesme:
                sonuclar.append(kitap)
        return sonuclar
    
    def uye_ara(self, tc_no):
        """TC numarasına göre üye arama"""
        for uye in self.uyeler:
            if uye.tc_no == tc_no:
                return uye
        return None
    
    def geciken_kitaplar(self):
        """Geciken kitapları listeleme"""
        gecikenler = []
        for kitap in self.kitaplar:
            gecikme = kitap.gecikme_kontrolu()
            if gecikme > 0:
                gecikenler.append({
                    "kitap": kitap,
                    "uye": kitap.odunc_alan,
                    "gecikme_gun": gecikme
                })
        return gecikenler
    
    def populer_kitaplar(self, limit=5):
        """En çok ödünç alınan kitapları listeleme"""
        return sorted(
            self.kitaplar,
            key=lambda k: len(k.odunc_gecmisi),
            reverse=True
        )[:limit]

def ornek_senaryo():
    """Örnek bir kütüphane senaryosu"""
    print("📚 Mahalle Kütüphanesi Sistemi Başlatılıyor...")
    kutuphane = Kutuphane()
    
    # 1. Kitapları ekle
    print("\n📖 Kitaplar ekleniyor...")
    kitap1 = kutuphane.kitap_ekle("111", "Suç ve Ceza", "Dostoyevski", "Roman")
    kitap2 = kutuphane.kitap_ekle("222", "1984", "George Orwell", "Roman")
    kitap3 = kutuphane.kitap_ekle("333", "Python Programlama", "Guido van Rossum", "Bilgisayar")
    kitap4 = kutuphane.kitap_ekle("444", "Sefiller", "Victor Hugo", "Roman")
    kitap5 = kutuphane.kitap_ekle("555", "Veri Yapıları", "Robert Sedgewick", "Bilgisayar")
    
    # 2. Üyeleri ekle
    print("\n👥 Üyeler ekleniyor...")
    uye1 = kutuphane.uye_ekle("11111", "Ali", "Yılmaz", "555-1111")
    uye2 = kutuphane.uye_ekle("22222", "Ayşe", "Demir", "555-2222")
    
    # 3. Kitap ödünç alma işlemleri
    print("\n📚 Kitap ödünç alma işlemleri...")
    uye1.kitap_odunc_al(kitap1)  # Suç ve Ceza
    uye1.kitap_odunc_al(kitap3)  # Python Programlama
    uye2.kitap_odunc_al(kitap2)  # 1984
    
    # 4. Kitap arama
    print("\n🔍 Kitap arama...")
    roman_sonuclari = kutuphane.kitap_ara(kategori="Roman")
    print(f"Roman kategorisinde {len(roman_sonuclari)} kitap bulundu:")
    for kitap in roman_sonuclari:
        print(f"- {kitap.ad} ({kitap.durum})")
    
    # 5. Kitap iade işlemleri
    print("\n📗 Kitap iade işlemleri...")
    uye1.kitap_iade_et(kitap1)
    
    # 6. Kitap önerileri
    print("\n💡 Kitap önerileri alınıyor...")
    oneriler = kutuphane.oneri_sistemi.kitap_onerisi_al(kutuphane, uye1)
    print(f"{uye1.ad} için önerilen kitaplar:")
    for kitap in oneriler:
        print(f"- {kitap.ad} ({kitap.yazar})")
    
    # 7. Popüler kitaplar
    print("\n🌟 En popüler kitaplar...")
    populer_kitaplar = kutuphane.populer_kitaplar(3)
    for i, kitap in enumerate(populer_kitaplar, 1):
        print(f"{i}. {kitap.ad} - {len(kitap.odunc_gecmisi)} kez ödünç alındı")

if __name__ == "__main__":
    ornek_senaryo() 