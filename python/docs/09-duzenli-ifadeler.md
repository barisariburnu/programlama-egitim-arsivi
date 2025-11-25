# Düzenli İfadeler (Regular Expressions) 🎯

## Düzenli İfade Nedir? 🤔

Düzenli ifadeler (Regular Expressions veya kısaca Regex), metin içinde belirli kalıpları aramak, bulmak ve değiştirmek için kullanılan güçlü bir araçtır. Günlük hayattan bir örnekle açıklayalım:

### 🔍 Kütüphane Kataloğu Analojisi
Bir kütüphanede kitap ararken farklı kriterlere göre arama yapabilirsiniz:
- Kitap adının başlangıcı ("Harry" ile başlayan kitaplar)
- Yazar soyadının sonu ("oğlu" ile biten soyadları)
- ISBN numarası (belirli bir formatta olan numaralar)
- Yayın yılı (2020-2024 arası)

Düzenli ifadeler de tıpkı bu şekilde çalışır. Metinler içinde istediğiniz kalıplara uyan kısımları bulmanızı sağlar.

### 📝 Metin Şablonu Analojisi
Düzenli ifadeleri başka bir örnekle pekiştirelim:
- Bir mektup şablonunda bazı yerler sabit, bazı yerler değişkendir
  - Örneğin: "Sayın [İSİM] [SOYİSİM]," şeklinde bir hitap satırında [İSİM] ve [SOYİSİM] değişken, "Sayın" ve virgül sabittir
- Düzenli ifadeler de metinlerde belirli kalıpları aramak için kullanılan şablonlardır
  - Örneğin: E-posta adresi her zaman "@" işareti içerir ve nokta ile biter
  - Telefon numarası belirli sayıda rakam içerir ve bazen boşluklar veya tire ile ayrılır
  - TC kimlik numarası tam olarak 11 rakamdan oluşur

## Temel Karakterler ve Anlamları 📚

Düzenli ifadelerde kullanılan özel karakterleri günlük hayattan örneklerle açıklayalım:

```python
import re  # Python'da düzenli ifadeleri kullanmak için gerekli modül

# 1. Nokta (.) - Herhangi bir karakteri temsil eder
# Örnek: Bir bulmacada eksik harf yerine nokta koymak gibi
# "k.t" kalıbı: "kat", "kit", "kot", "kut" gibi kelimeleri bulabilir
pattern = "k.t"
text = "kat kit kot kut"
print(re.findall(pattern, text))  # ['kat', 'kit', 'kot', 'kut']

# 2. Yıldız (*) - Kendinden önceki karakterin 0 veya daha fazla tekrarını belirtir
# Örnek: Bir alışveriş listesinde ürün miktarı gibi (hiç almayabilir veya çok alabilirsiniz)
# "ba*t" kalıbı: "bt", "bat", "baat", "baaat" gibi kelimeleri bulabilir
pattern = "ba*t"
text = "bt bat baat baaat"
print(re.findall(pattern, text))  # ['bt', 'bat', 'baat', 'baaat']

# 3. Artı (+) - Kendinden önceki karakterin 1 veya daha fazla tekrarını belirtir
# Örnek: Bir isimde en az bir harf olması gerektiği gibi
# "ba+t" kalıbı: "bat", "baat", "baaat" gibi kelimeleri bulabilir (ama "bt" bulamaz)
pattern = "ba+t"
text = "bt bat baat baaat"
print(re.findall(pattern, text))  # ['bat', 'baat', 'baaat']

# 4. Soru işareti (?) - Kendinden önceki karakterin 0 veya 1 kez tekrarını belirtir
# Örnek: İngilizce ve Amerikan İngilizcesi yazım farkları (colour/color)
# "colou?r" kalıbı: hem "color" hem "colour" kelimesini bulabilir
pattern = "colou?r"
text = "color colour"
print(re.findall(pattern, text))  # ['color', 'colour']

# 5. Köşeli parantez [] - İçindeki karakterlerden herhangi birini temsil eder
# Örnek: Çoktan seçmeli bir soruda doğru cevap gibi (a, b, c veya d)
# "[aeiou]" kalıbı: Tüm sesli harfleri bulabilir
pattern = "[aeiou]"
text = "python programlama"
print(re.findall(pattern, text))  # ['o', 'o', 'a', 'a', 'a']

# 6. Şapka (^) - Satır başını belirtir
# Örnek: Bir paragrafın başlangıcı gibi
# "^Merhaba" kalıbı: "Merhaba" ile başlayan satırları bulur
pattern = "^Merhaba"
text = "Merhaba Dünya\nBu bir test"
print(re.findall(pattern, text))  # ['Merhaba']

# 7. Dolar ($) - Satır sonunu belirtir
# Örnek: Bir cümlenin bitişi gibi
# "Dünya$" kalıbı: "Dünya" ile biten satırları bulur
pattern = "Dünya$"
text = "Merhaba Dünya\nBu bir test"
print(re.findall(pattern, text))  # ['Dünya']
```

## Sık Kullanılan Kalıplar 🔄

Günlük hayatta en çok karşılaşacağınız düzenli ifade örneklerini inceleyelim:

### 1. E-posta Kontrolü
Bir e-posta adresi şu parçalardan oluşur (örnek: user.name@example.com):
- Kullanıcı adı: 
  - Harfler (a-z, A-Z)
  - Rakamlar (0-9)
  - Nokta (.), tire (-) ve alt çizgi (_)
- @ işareti
- Domain adı:
  - Harfler ve rakamlar
  - Nokta ve tire
- Uzantı (.com, .org, .edu.tr gibi)

```python
def email_kontrol(email):
    # Adım adım açıklama:
    # ^ : Metnin başlangıcı
    # [\w\.-]+ : Bir veya daha fazla harf, rakam, nokta, tire veya alt çizgi
    # @ : @ işareti (zorunlu)
    # [\w\.-]+ : Domain adı (bir veya daha fazla karakter)
    # \. : Nokta (uzantı öncesi zorunlu)
    # \w+ : Uzantı (bir veya daha fazla harf)
    # $ : Metnin sonu
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    
    if re.match(pattern, email):
        return "✅ Geçerli e-posta adresi"
    return "❌ Geçersiz e-posta adresi"

# Test örnekleri
print(email_kontrol("user@example.com"))      # ✅ Geçerli
print(email_kontrol("user.name@site.co.uk"))  # ✅ Geçerli
print(email_kontrol("invalid@email"))         # ❌ Geçersiz (uzantı yok)
print(email_kontrol("no.at.sign.com"))        # ❌ Geçersiz (@ yok)
```

### 2. Telefon Numarası Kontrolü
Türkiye'deki cep telefonu numaraları için farklı yazım formatları:
- +90 555 123 45 67 (uluslararası format)
- 0555 123 45 67 (ulusal format)
- 5551234567 (boşluksuz format)

```python
def telefon_kontrol(telefon):
    # Adım adım açıklama:
    # ^\+?90? : Başta opsiyonel +90 olabilir
    # \s? : Opsiyonel boşluk
    # 5 : 5 ile başlamalı (Türkiye cep telefonu)
    # \d{2} : İki rakamlı operatör kodu
    # \s? : Opsiyonel boşluk
    # \d{3} : Üç rakam
    # \s? : Opsiyonel boşluk
    # \d{2} : İki rakam
    # \s? : Opsiyonel boşluk
    # \d{2} : Son iki rakam
    # $ : Metnin sonu
    pattern = r'^\+?90?\s?5\d{2}\s?\d{3}\s?\d{2}\s?\d{2}$'
    
    if re.match(pattern, telefon):
        return "✅ Geçerli telefon numarası"
    return "❌ Geçersiz telefon numarası"

# Test örnekleri
print(telefon_kontrol("+90 555 123 45 67"))  # ✅ Geçerli
print(telefon_kontrol("0555 123 45 67"))     # ✅ Geçerli
print(telefon_kontrol("5551234567"))         # ✅ Geçerli
print(telefon_kontrol("123 456 78"))         # ❌ Geçersiz (5 ile başlamıyor)
print(telefon_kontrol("555 123"))            # ❌ Geçersiz (eksik numara)
```

### 3. TC Kimlik Numarası Kontrolü
TC Kimlik numarası kontrolü iki aşamadan oluşur:
1. Format kontrolü:
   - 11 haneli olmalı
   - Sadece rakamlardan oluşmalı
   - İlk rakam 0 olamaz
2. Algoritma kontrolü:
   - İlk 10 rakamın toplamının birler basamağı, 11. rakama eşit olmalı

```python
def tc_kontrol(tc):
    # Format kontrolü
    # ^\d{11}$ : Tam olarak 11 rakam
    pattern = r'^\d{11}$'
    if not re.match(pattern, tc):
        return "❌ Geçersiz format (11 rakam olmalı)"
    
    # Algoritma kontrolü
    if tc[0] == '0':
        return "❌ Geçersiz (0 ile başlayamaz)"
    
    # Rakamları listeye çevir
    rakamlar = [int(d) for d in tc]
    
    # Son rakam, ilk 10 rakamın toplamının mod 10'u olmalı
    if (sum(rakamlar[:10]) % 10) != rakamlar[10]:
        return "❌ Geçersiz (algoritma kontrolü başarısız)"
    
    return "✅ Geçerli TC Kimlik No"

# Test örnekleri
print(tc_kontrol("12345678901"))  # Örnek (gerçek TC no değil)
print(tc_kontrol("01234567890"))  # ❌ Geçersiz (0 ile başlıyor)
print(tc_kontrol("1234"))         # ❌ Geçersiz (11 rakam değil)
```

## Metin İşleme Örnekleri 📝

### 1. HTML Etiketlerini Temizleme
Web sayfalarından metin çekerken HTML etiketlerini temizleme:
- Örnek: "<p>Merhaba <b>Dünya</b></p>" → "Merhaba Dünya"

```python
def html_temizle(html):
    # Adım adım açıklama:
    # < : HTML etiketi başlangıcı
    # [^>]+ : > karakteri dışında bir veya daha fazla karakter
    # > : HTML etiketi bitişi
    pattern = r'<[^>]+>'
    temiz_metin = re.sub(pattern, '', html)
    return temiz_metin.strip()  # Baştaki ve sondaki boşlukları temizle

# Test örnekleri
html_ornekleri = [
    "<p>Bu bir <b>örnek</b> metindir.</p>",
    "<div>Merhaba <span style='color:red'>Dünya</span>!</div>",
    "<h1>Başlık</h1><p>Paragraf</p>"
]

for html in html_ornekleri:
    print(f"Orijinal: {html}")
    print(f"Temiz: {html_temizle(html)}\n")
```

### 2. URL Parçalama
Bir URL'nin bileşenlerini analiz etme:
- Protokol: http:// veya https://
- Domain: www.example.com
- Yol: /path/to/page
- Parametreler: ?param1=value1&param2=value2

```python
def url_parcala(url):
    # Adım adım açıklama:
    # (https?://)? : Opsiyonel http:// veya https://
    # ([\w\.-]+) : Domain adı (harfler, rakamlar, nokta ve tire)
    # (/[\w\.-]*)*: Yol (sıfır veya daha fazla /)
    # (\?[\w=&]*)?: Opsiyonel query parametreleri
    pattern = r'^(https?://)?([\w\.-]+)(/[\w\.-]*)*(\?[\w=&]*)?$'
    
    match = re.match(pattern, url)
    if match:
        protokol = match.group(1) or "http://"  # Varsayılan: http://
        domain = match.group(2)
        yol = match.group(3) or "/"  # Varsayılan: /
        parametreler = match.group(4) or ""  # Varsayılan: boş string
        
        return {
            "protokol": protokol,
            "domain": domain,
            "yol": yol,
            "parametreler": parametreler
        }
    return "❌ Geçersiz URL"

# Test örnekleri
urls = [
    "https://www.example.com",
    "http://site.com/path/to/page",
    "www.test.com/blog?id=123&user=admin",
    "invalid url"
]

for url in urls:
    print(f"\nURL: {url}")
    print(f"Sonuç: {url_parcala(url)}")
```

## 🎯 Ödevler

### Ödev 1: Güçlü Şifre Kontrolü
Modern güvenlik standartlarına uygun şifre kontrolü:

```python
def sifre_kontrol(sifre):
    # Kriterler:
    kriterler = {
        'uzunluk': len(sifre) >= 8,                    # En az 8 karakter
        'buyuk_harf': bool(re.search(r'[A-Z]', sifre)),  # En az 1 büyük harf
        'kucuk_harf': bool(re.search(r'[a-z]', sifre)),  # En az 1 küçük harf
        'rakam': bool(re.search(r'\d', sifre)),          # En az 1 rakam
        'ozel_karakter': bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', sifre))  # En az 1 özel karakter
    }
    
    # Başarısız kriterleri bul
    basarisiz = [k for k, v in kriterler.items() if not v]
    
    if not basarisiz:  # Tüm kriterler başarılı
        return "✅ Güçlü şifre"
    
    # Başarısız kriterleri listele
    mesajlar = {
        'uzunluk': "❌ Şifre en az 8 karakter olmalı",
        'buyuk_harf': "❌ En az bir büyük harf içermeli",
        'kucuk_harf': "❌ En az bir küçük harf içermeli",
        'rakam': "❌ En az bir rakam içermeli",
        'ozel_karakter': "❌ En az bir özel karakter içermeli"
    }
    
    return "\n".join(mesajlar[k] for k in basarisiz)

# Test örnekleri
sifreler = [
    "password",          # Zayıf (sadece küçük harf)
    "Password1",         # Orta (büyük harf, küçük harf ve rakam var)
    "Password1!",        # Güçlü (tüm kriterleri karşılıyor)
    "Pwd1!",            # Zayıf (çok kısa)
    "PASSWORD123!"      # Orta (küçük harf eksik)
]

for sifre in sifreler:
    print(f"\nŞifre: {sifre}")
    print(sifre_kontrol(sifre))
```

### Ödev 2: Metin Analizi
Kapsamlı metin analizi yapan program:

```python
def metin_analiz(metin):
    analiz = {}
    
    # 1. Kelime sayısı
    # \w+ : Bir veya daha fazla harf/rakam
    kelimeler = re.findall(r'\w+', metin)
    analiz['kelime_sayisi'] = len(kelimeler)
    
    # 2. Cümle sayısı
    # [.!?]+ : Bir veya daha fazla nokta, ünlem veya soru işareti
    cumleler = re.split(r'[.!?]+', metin)
    analiz['cumle_sayisi'] = len([c for c in cumleler if c.strip()])
    
    # 3. E-posta adresleri
    # [\w\.-]+@[\w\.-]+\.\w+ : Standart e-posta formatı
    emailler = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', metin)
    analiz['emailler'] = emailler
    
    # 4. URL'ler
    # https?://[\w\.-]+/?\S* : http veya https ile başlayan URL'ler
    urller = re.findall(r'https?://[\w\.-]+/?\S*', metin)
    analiz['urller'] = urller
    
    # 5. Tarihler (farklı formatlar)
    # \d{2}[-/.]\d{2}[-/.]\d{4} : 25/12/2024, 25.12.2024, 25-12-2024
    tarihler = re.findall(r'\d{2}[-/.]\d{2}[-/.]\d{4}', metin)
    analiz['tarihler'] = tarihler
    
    return analiz

# Test örneği
ornek_metin = """
Bu bir örnek metindir. Test için yazılmıştır! Acaba kaç cümle var?
İletişim: user@example.com veya admin@site.com
Web sitemiz: https://www.example.com/page?id=123
Önemli tarihler: 25.12.2024, 01/01/2025 ve 15-03-2024
"""

analiz = metin_analiz(ornek_metin)
for key, value in analiz.items():
    print(f"\n{key.upper()}:")
    print(value)
```

## 💡 İpuçları ve Püf Noktalar

### 1. Özel Karakterlerin Kaçışı
Regex'te özel anlam taşıyan karakterleri normal karakter olarak kullanmak:

```python
# Özel karakterler: . * + ? ^ $ [ ] { } ( ) | \

# 1. Nokta (.) karakterini aramak
# Yanlış: pattern = "."  # Her karakteri bulur!
# Doğru: pattern = "\."  # Sadece nokta karakterini bulur
pattern = r'\.'
text = "www.example.com"
print(re.findall(pattern, text))  # ['.', '.']

# 2. Soru işareti (?) karakterini aramak
pattern = r'\?'
text = "Nasılsın? İyi misin?"
print(re.findall(pattern, text))  # ['?', '?']

# 3. Yıldız (*) karakterini aramak
pattern = r'\*'
text = "2 * 3 = 6"
print(re.findall(pattern, text))  # ['*']

# 4. Artı (+) karakterini aramak
pattern = r'\+'
text = "3 + 4 = 7"
print(re.findall(pattern, text))  # ['+']

# 5. Köşeli parantez ([]) karakterlerini aramak
pattern = r'\[\]'
text = "Liste: [1, 2, 3]"
print(re.findall(pattern, text))  # []

# 6. Ters slash (\) karakterini aramak
pattern = r'\\'
text = "C:\\Program Files\\Python"
print(re.findall(pattern, text))  # ['\\', '\\']
```

### 2. Yaygın Hatalar ve Çözümleri

1. **Greedy vs Non-Greedy Matching**
```python
# Greedy (açgözlü) eşleşme: Mümkün olan en uzun eşleşmeyi bulur
text = "<div>İçerik 1</div><div>İçerik 2</div>"
pattern = r'<div>.*</div>'  # Tüm metni tek eşleşme olarak alır
print(re.findall(pattern, text))  # ['<div>İçerik 1</div><div>İçerik 2</div>']

# Non-Greedy (tembel) eşleşme: Mümkün olan en kısa eşleşmeyi bulur
pattern = r'<div>.*?</div>'  # Her div'i ayrı eşleşme olarak alır
print(re.findall(pattern, text))  # ['<div>İçerik 1</div>', '<div>İçerik 2</div>']
```

2. **Başlangıç ve Bitiş Sınırları**
```python
# ^ ve $ kullanımı
text = "python python python"
pattern = r'python'  # Tüm 'python' kelimelerini bulur
print(re.findall(pattern, text))  # ['python', 'python', 'python']

pattern = r'^python'  # Sadece başta olan 'python'u bulur
print(re.findall(pattern, text))  # ['python']

pattern = r'python$'  # Sadece sonda olan 'python'u bulur
print(re.findall(pattern, text))  # ['python']
```

3. **Boşluk Karakterleri**
```python
# \s : Herhangi bir boşluk karakteri (boşluk, tab, yeni satır)
# \S : Boşluk olmayan herhangi bir karakter
text = "Merhaba  Dünya\tPython\nProgramlama"
pattern = r'\s+'  # Bir veya daha fazla boşluk karakteri
print(len(re.split(pattern, text)))  # 4 kelime
```

4. **Sayı ve Harf Karakterleri**
```python
# \d : Herhangi bir rakam [0-9]
# \D : Rakam olmayan herhangi bir karakter
# \w : Harf, rakam veya alt çizgi [a-zA-Z0-9_]
# \W : Harf, rakam veya alt çizgi olmayan herhangi bir karakter
text = "Python3.9_2024!"
print(re.findall(r'\d', text))   # ['3', '9', '2', '0', '2', '4']
print(re.findall(r'\w', text))   # ['P', 'y', 't', 'h', 'o', 'n', '3', '9', '_', ...]