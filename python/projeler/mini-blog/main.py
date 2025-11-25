from database import Database
from models import Kullanici, Yazi, Yorum, Kategori

def ornek_veriler_ekle():
    """Test için örnek veriler ekler"""
    with Database() as db:
        # Kategoriler
        kategori = Kategori(db)
        kategori.ekle("Teknoloji", "Teknoloji ile ilgili yazılar")
        kategori.ekle("Programlama", "Programlama ile ilgili yazılar")
        kategori.ekle("Yapay Zeka", "Yapay zeka ve makine öğrenimi")
        
        # Kullanıcılar
        kullanici = Kullanici(db)
        kullanici.kayit(
            "admin",
            "admin@example.com",
            "1234",
            "Admin User"
        )
        kullanici.kayit(
            "yazar",
            "yazar@example.com",
            "1234",
            "Yazar User"
        )
        
        # Yazılar
        yazi = Yazi(db)
        yazi_id = yazi.olustur(
            "Python ile Web Geliştirme",
            "Python kullanarak web uygulamaları geliştirmeye giriş...",
            1,  # admin kullanıcısı
            2,  # Programlama kategorisi
            ["python", "web", "programlama"]
        )
        
        # Yorumlar
        if yazi_id:
            yorum = Yorum(db)
            yorum.ekle(yazi_id, 2, "Harika bir yazı olmuş!")

def ana_menu():
    """Ana menüyü gösterir"""
    while True:
        print("\n=== Mini Blog Sistemi ===")
        print("1. Giriş Yap")
        print("2. Kayıt Ol")
        print("3. Yazıları Listele")
        print("4. Kategorileri Listele")
        print("5. Örnek Verileri Yükle")
        print("0. Çıkış")
        
        secim = input("\nSeçiminiz: ")
        
        if secim == "1":
            giris_yap()
        elif secim == "2":
            kayit_ol()
        elif secim == "3":
            yazilari_listele()
        elif secim == "4":
            kategorileri_listele()
        elif secim == "5":
            ornek_veriler_ekle()
            print("✅ Örnek veriler yüklendi!")
        elif secim == "0":
            print("Güle güle!")
            break
        else:
            print("❌ Geçersiz seçim!")

def giris_yap():
    """Kullanıcı girişi"""
    print("\n=== Giriş ===")
    kullanici_adi = input("Kullanıcı Adı: ")
    parola = input("Parola: ")
    
    with Database() as db:
        kullanici = Kullanici(db)
        sonuc = kullanici.giris(kullanici_adi, parola)
        
        if sonuc:
            print(f"✅ Hoş geldiniz, {sonuc[1]}!")
            kullanici_menu(sonuc[0])  # kullanıcı ID'sini gönder
        else:
            print("❌ Hatalı kullanıcı adı veya parola!")

def kayit_ol():
    """Yeni kullanıcı kaydı"""
    print("\n=== Kayıt ===")
    kullanici_adi = input("Kullanıcı Adı: ")
    email = input("E-posta: ")
    parola = input("Parola: ")
    ad_soyad = input("Ad Soyad: ")
    
    with Database() as db:
        kullanici = Kullanici(db)
        if kullanici.kayit(kullanici_adi, email, parola, ad_soyad):
            print("✅ Kayıt başarılı! Giriş yapabilirsiniz.")
        else:
            print("❌ Bu kullanıcı adı veya e-posta zaten kullanımda!")

def kullanici_menu(kullanici_id):
    """Giriş yapmış kullanıcı menüsü"""
    while True:
        print("\n=== Kullanıcı Menüsü ===")
        print("1. Yeni Yazı Ekle")
        print("2. Yazılarımı Listele")
        print("3. Yazı Güncelle")
        print("4. Yazı Sil")
        print("0. Çıkış")
        
        secim = input("\nSeçiminiz: ")
        
        if secim == "1":
            yazi_ekle(kullanici_id)
        elif secim == "2":
            yazilari_listele(kullanici_id)
        elif secim == "3":
            yazi_guncelle(kullanici_id)
        elif secim == "4":
            yazi_sil(kullanici_id)
        elif secim == "0":
            break
        else:
            print("❌ Geçersiz seçim!")

def yazi_ekle(kullanici_id):
    """Yeni yazı ekleme"""
    print("\n=== Yeni Yazı ===")
    baslik = input("Başlık: ")
    icerik = input("İçerik: ")
    
    # Kategorileri listele
    with Database() as db:
        kategori = Kategori(db)
        kategoriler = kategori.listele()
        
        print("\nKategoriler:")
        for kat in kategoriler:
            print(f"{kat[0]}. {kat[1]}")
        
        kategori_id = int(input("\nKategori ID: "))
        etiketler = input("Etiketler (virgülle ayırın): ").split(",")
        etiketler = [etiket.strip() for etiket in etiketler if etiket.strip()]
        
        yazi = Yazi(db)
        if yazi.olustur(baslik, icerik, kullanici_id, kategori_id, etiketler):
            print("✅ Yazı başarıyla eklendi!")
        else:
            print("❌ Yazı eklenirken bir hata oluştu!")

def yazilari_listele(kullanici_id=None):
    """Yazıları listeler"""
    with Database() as db:
        db.cursor.execute('''
            SELECT y.id, y.baslik, k.kullanici_adi, kat.ad, y.olusturma_tarihi, y.goruntulenme
            FROM yazilar y
            JOIN kullanicilar k ON y.yazar_id = k.id
            LEFT JOIN kategoriler kat ON y.kategori_id = kat.id
            WHERE (? IS NULL OR y.yazar_id = ?)
            ORDER BY y.olusturma_tarihi DESC
        ''', (kullanici_id, kullanici_id))
        
        yazilar = db.cursor.fetchall()
        
        print("\n=== Yazılar ===")
        for yazi in yazilar:
            print(f"\nID: {yazi[0]}")
            print(f"Başlık: {yazi[1]}")
            print(f"Yazar: {yazi[2]}")
            print(f"Kategori: {yazi[3]}")
            print(f"Tarih: {yazi[4]}")
            print(f"Görüntülenme: {yazi[5]}")
            print("-" * 50)
        
        yazi_id = input("\nDetay için yazı ID (0 için ana menü): ")
        if yazi_id != "0":
            yazi_detay(int(yazi_id))

def yazi_detay(yazi_id):
    """Yazı detaylarını gösterir"""
    with Database() as db:
        yazi = Yazi(db)
        yazi_bilgi = yazi.getir(yazi_id)
        
        if yazi_bilgi:
            print(f"\n=== {yazi_bilgi['baslik']} ===")
            print(f"Yazar: {yazi_bilgi['yazar_adi']}")
            print(f"Kategori: {yazi_bilgi['kategori_adi']}")
            print(f"Tarih: {yazi_bilgi['olusturma_tarihi']}")
            print(f"Etiketler: {', '.join(yazi_bilgi['etiketler'])}")
            print("\nİçerik:")
            print(yazi_bilgi['icerik'])
            print(f"\nGörüntülenme: {yazi_bilgi['goruntulenme']}")
            
            # Yorumları göster
            yorum = Yorum(db)
            yorumlar = yorum.listele(yazi_id)
            
            if yorumlar:
                print("\n=== Yorumlar ===")
                for y in yorumlar:
                    print(f"\n{y[7]} diyor ki:")
                    print(y[3])
                    print(f"Tarih: {y[4]}")
            else:
                print("\nHenüz yorum yapılmamış.")

def yazi_guncelle(kullanici_id):
    """Yazı güncelleme"""
    yazilari_listele(kullanici_id)
    yazi_id = int(input("\nGüncellenecek yazı ID: "))
    
    with Database() as db:
        yazi = Yazi(db)
        yazi_bilgi = yazi.getir(yazi_id)
        
        if yazi_bilgi and yazi_bilgi['yazar_id'] == kullanici_id:
            print("\n=== Yazı Güncelle ===")
            print("(Değişiklik yapmak istemediğiniz alanları boş bırakın)")
            
            baslik = input(f"Başlık [{yazi_bilgi['baslik']}]: ")
            icerik = input(f"İçerik [{yazi_bilgi['icerik']}]: ")
            
            kategori = Kategori(db)
            kategoriler = kategori.listele()
            print("\nKategoriler:")
            for kat in kategoriler:
                print(f"{kat[0]}. {kat[1]}")
            
            kategori_id = input(f"Kategori ID [{yazi_bilgi['kategori_id']}]: ")
            etiketler = input(f"Etiketler (virgülle ayırın) [{', '.join(yazi_bilgi['etiketler'])}]: ")
            
            # Boş değerleri kontrol et
            baslik = baslik if baslik else None
            icerik = icerik if icerik else None
            kategori_id = int(kategori_id) if kategori_id else None
            etiketler = etiketler.split(",") if etiketler else None
            
            if yazi.guncelle(yazi_id, baslik, icerik, kategori_id, etiketler):
                print("✅ Yazı başarıyla güncellendi!")
            else:
                print("❌ Yazı güncellenirken bir hata oluştu!")
        else:
            print("❌ Yazı bulunamadı veya düzenleme yetkiniz yok!")

def yazi_sil(kullanici_id):
    """Yazı silme"""
    yazilari_listele(kullanici_id)
    yazi_id = int(input("\nSilinecek yazı ID: "))
    
    with Database() as db:
        yazi = Yazi(db)
        yazi_bilgi = yazi.getir(yazi_id)
        
        if yazi_bilgi and yazi_bilgi['yazar_id'] == kullanici_id:
            onay = input("Yazıyı silmek istediğinize emin misiniz? (E/H): ")
            if onay.upper() == "E":
                if yazi.sil(yazi_id):
                    print("✅ Yazı başarıyla silindi!")
                else:
                    print("❌ Yazı silinirken bir hata oluştu!")
        else:
            print("❌ Yazı bulunamadı veya silme yetkiniz yok!")

def kategorileri_listele():
    """Kategorileri listeler"""
    with Database() as db:
        kategori = Kategori(db)
        kategoriler = kategori.listele()
        
        print("\n=== Kategoriler ===")
        for kat in kategoriler:
            print(f"\nID: {kat[0]}")
            print(f"Ad: {kat[1]}")
            if kat[2]:
                print(f"Açıklama: {kat[2]}")
            print("-" * 30)

if __name__ == "__main__":
    ana_menu() 