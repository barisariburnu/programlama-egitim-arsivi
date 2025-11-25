# Katkıda Bulunma Rehberi

Programlama Eğitim Arşivi projesine katkıda bulunmayı düşündüğünüz için teşekkür ederiz! 🎉

## 🌟 Nasıl Katkıda Bulunabilirim?

### 1. Hata Bildirimi (Bug Report)

Bir hata bulduysanız:

1. [Issues](https://github.com/barisariburnu/programlama-egitim-arsivi/issues) sayfasını kontrol edin, daha önce bildirilmiş mi?
2. Bildirilmemişse, yeni bir issue açın
3. Issue'da şunları belirtin:
   - Hatanın açık tanımı
   - Hatayı tekrar üretme adımları
   - Beklenen davranış
   - Gerçekleşen davranış
   - Ekran görüntüleri (varsa)
   - Ortam bilgileri (işletim sistemi, Python versiyonu vb.)

### 2. Özellik Önerisi (Feature Request)

Yeni bir özellik öneriniz varsa:

1. [Issues](https://github.com/barisariburnu/programlama-egitim-arsivi/issues) sayfasında yeni bir issue açın
2. Issue başlığına `[Özellik]` ön ekini ekleyin
3. Özelliği detaylı açıklayın:
   - Ne yapmasını istiyorsunuz?
   - Neden bu özellik gerekli?
   - Örnek kullanım senaryoları

### 3. Dokümantasyon İyileştirmeleri

Dokümantasyonu geliştirmek için:

- Yazım hatalarını düzeltin
- Örnekleri iyileştirin
- Eksik konuları ekleyin
- Açıklamaları daha anlaşılır hale getirin

### 4. Kod Katkısı

Kod katkısında bulunmak için aşağıdaki adımları izleyin.

## 🔧 Geliştirme Süreci

### 1. Fork ve Clone

```bash
# Projeyi fork edin (GitHub web arayüzünden)

# Fork'unuzu klonlayın
git clone https://github.com/KULLANICI_ADINIZ/programlama-egitim-arsivi.git
cd programlama-egitim-arsivi

# Upstream remote ekleyin
git remote add upstream https://github.com/barisariburnu/programlama-egitim-arsivi.git
```

### 2. Branch Oluşturma

```bash
# Ana branch'i güncelleyin
git checkout main
git pull upstream main

# Yeni bir branch oluşturun
git checkout -b ozellik/aciklayici-isim
# veya
git checkout -b hata/aciklayici-isim
```

**Branch İsimlendirme Kuralları:**
- `ozellik/` - Yeni özellikler için
- `hata/` - Hata düzeltmeleri için
- `dokuман/` - Dokümantasyon güncellemeleri için
- `refactor/` - Kod iyileştirmeleri için

### 3. Değişikliklerinizi Yapın

- Kodunuzu yazın
- Açıklayıcı yorumlar ekleyin (Türkçe)
- Gerekirse örnekler ekleyin

### 4. Commit

```bash
# Değişiklikleri ekleyin
git add .

# Commit mesajı yazın
git commit -m "Kısa ve açıklayıcı commit mesajı"
```

**Commit Mesajı Kuralları:**
- Türkçe yazın
- Açıklayıcı olun
- İmperativ kip kullanın (örn: "ekle", "düzelt", "güncelle")
- 50 karakteri geçmeyin (başlık için)

Örnekler:
```
✅ İyi:
- "Python dokümantasyonuna context manager bölümü ekle"
- "Mini blog projesindeki veritabanı yolu hatasını düzelt"
- "README'ye kurulum talimatları ekle"

❌ Kötü:
- "güncelleme"
- "birkaç düzeltme"
- "kodları değiştirdim"
```

### 5. Push ve Pull Request

```bash
# Branch'inizi push edin
git push origin ozellik/aciklayici-isim
```

GitHub'da:
1. Repository'nize gidin
2. "Pull Request" butonuna tıklayın
3. Base branch: `main`, Compare branch: sizin branch'iniz
4. PR başlığını ve açıklamayı yazın
5. "Create Pull Request" tıklayın

**Pull Request Açıklaması:**
- Ne değiştirdiğinizi açıklayın
- Neden bu değişikliği yaptığınızı belirtin
- İlgili issue'ları linkleyin (varsa)
- Ekran görüntüleri ekleyin (UI değişiklikleri için)

## 📋 Kod Standartları

### Python Kodlama Standartları

1. **PEP 8** standartlarına uyun
2. **Türkçe** değişken ve fonksiyon isimleri kullanın
3. Fonksiyonlara **docstring** ekleyin
4. Karmaşık kodları **yorumlayın**

```python
def ornek_fonksiyon(parametre1, parametre2):
    """
    Fonksiyonun ne yaptığını açıklayan docstring.
    
    Args:
        parametre1 (str): İlk parametrenin açıklaması
        parametre2 (int): İkinci parametrenin açıklaması
    
    Returns:
        bool: Dönüş değerinin açıklaması
    """
    # Kod burada
    pass
```

### Markdown Standartları

1. Başlıkları düzenli kullanın (`#`, `##`, `###`)
2. Kod blokları için dil belirtin (\`\`\`python)
3. Linkler açıklayıcı olsun
4. Liste ve tablolar düzenli olsun

### Dosya Yapısı

```
python/
├── docs/                  # Dokümantasyon dosyaları
│   └── *.md              # Markdown formatında
├── ornekler/             # Tek dosyalık örnekler
│   └── *.py
└── projeler/             # Çoklu dosyalı projeler
    └── proje-adi/
        ├── README.md     # Proje dokümantasyonu
        ├── requirements.txt  # Bağımlılıklar
        └── *.py          # Proje dosyaları
```

## 🧪 Test

### Python Projeleri İçin

```bash
# Projeyi çalıştırın
cd python/projeler/mini-blog
python main.py

# Hataları kontrol edin
python -m py_compile main.py
```

### Dokümantasyon İçin

- Markdown'ın düzgün render edildiğini kontrol edin
- Linklerin çalıştığını doğrulayın
- Kod örneklerinin çalıştığını test edin

## ✅ PR Onay Süreci

Pull request'iniz şu kriterlere göre değerlendirilir:

1. **Kod Kalitesi**: Standartlara uygunluk
2. **Dokümantasyon**: Yeterli açıklama ve örnekler
3. **Test**: Kod çalışıyor mu?
4. **Amaç**: Proje hedefleriyle uyumlu mu?

Geri bildirim alabileceğinizi unutmayın. Bu normaldir ve geliştirme sürecinin bir parçasıdır!

## 🎯 İyi Katkı Örnekleri

### Dokümantasyon
- Yeni Python konusu ekleme
- Mevcut konuları örneklerle zenginleştirme
- Yazım hatalarını düzeltme
- İngilizce terimlerin Türkçe karşılıklarını ekleme

### Kod
- Yeni örnek proje ekleme
- Mevcut projeleri iyileştirme
- Performans optimizasyonu
- Hata düzeltmeleri

### Diğer
- README iyileştirmeleri
- Eğitim materyalleri ekleme
- Alıştırma soruları ekleme

## 💬 İletişim

Sorularınız için:
- [GitHub Issues](https://github.com/barisariburnu/programlama-egitim-arsivi/issues)
- [GitHub Discussions](https://github.com/barisariburnu/programlama-egitim-arsivi/discussions)

## 📚 Kaynaklar

- [Markdown Rehberi](https://www.markdownguide.org/)
- [PEP 8 - Python Stil Rehberi](https://peps.python.org/pep-0008/)
- [Git Kullanım Rehberi](https://git-scm.com/book/tr/v2)

## 🙏 Teşekkürler

Katkılarınız için şimdiden teşekkür ederiz! Her katkı, Türkçe programlama kaynaklarını zenginleştirir ve daha fazla insanın programlama öğrenmesine yardımcı olur.

---

**Not**: İlk katkınızı mı yapıyorsunuz? Harika! Tereddüt etmeyin, topluluğumuz yeni katılımcılara yardımcı olmaktan mutluluk duyar. 🎉
