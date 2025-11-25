# Django ile Web Programlama 🌐

## Django Nedir? 🤔

Django, Python ile web siteleri yapmamızı sağlayan güçlü bir araçtır. Günlük hayattan bir örnekle açıklayalım:

Bir restoran düşünün. Bu restoranın nasıl çalıştığını Django'ya benzetebiliriz:

**Restoran Analojisi:**
- Django: Büyük bir restoran mutfağı gibidir. Nasıl ki bir restoranda her şey düzenli ve sistematik çalışıyorsa, Django da web sitenizi aynı düzen içinde çalıştırır.
- URL'ler: Garsonlar gibidir. Müşterilerin (kullanıcıların) isteklerini alır ve doğru yere (view'lara) iletir.
- Views: Aşçılar gibidir. Gelen istekleri işler ve gerekli malzemeleri (verileri) kullanarak sonucu hazırlar.
- Models: Yemek tarifleri gibidir. Verilerin nasıl saklanacağını ve kullanılacağını tanımlar.
- Templates: Sunum tabakları gibidir. Hazırlanan içeriğin kullanıcıya nasıl gösterileceğini belirler.

## Neden Django? 🎯

Django'yu neden kullanmalıyız? Basit bir örnekle açıklayalım:

1. **Hızlı Geliştirme:** 
   - Bir ev yaparken hazır tuğlalar kullanmak gibi, Django da size hazır yapılar sunar.
   - Örnek: Kullanıcı girişi sistemini sıfırdan yazmak yerine, Django'nun hazır sistemini kullanabilirsiniz.

2. **Güvenli:** 
   - Evinizde güvenlik sistemi olması gibi, Django da sitenizi korur.
   - Örnek: Şifrelerin güvenli saklanması, SQL injection koruması gibi güvenlik önlemleri hazır gelir.

3. **Ölçeklenebilir:** 
   - Küçük bir dükkânı büyük bir mağazaya dönüştürmek gibi, sitenizi kolayca büyütebilirsiniz.
   - Örnek: Başlangıçta küçük bir blog olarak başlayıp, sonra büyük bir haber sitesine dönüştürebilirsiniz.

4. **Geniş Ekosistem:** 
   - Büyük bir yapboz gibi, ihtiyacınız olan her parçayı bulabilirsiniz.
   - Örnek: Hazır blog uygulamaları, ödeme sistemleri, dosya yükleme araçları gibi.

## Kurulum ve İlk Proje 🚀

Şimdi adım adım Django'yu kuralım ve ilk projemizi oluşturalım. Bu süreci bir ev inşa etmeye benzetebiliriz:

### 1. Python Kurulumu
Önce temelimizi atalım - Python'u kuralım:

```bash
# 1. python.org adresine gidin
# 2. En son Python sürümünü indirin
# 3. "Add Python to PATH" seçeneğini işaretleyin - bu çok önemli!
# 4. Kurulumu tamamlayın
```

Python'un kurulu olup olmadığını kontrol etmek için:
```bash
python --version
# Eğer bir versiyon numarası görüyorsanız (örn: Python 3.9.0), kurulum başarılı demektir!
```

### 2. Django Kurulumu
Python'u kurduktan sonra, Django'yu ekleyelim:

```bash
# Terminal veya Komut İstemi'ni açın ve şu komutu yazın:
pip install django

# Django'nun kurulduğunu kontrol edin:
python -m django --version
# Bir versiyon numarası görüyorsanız (örn: 4.2.0), kurulum başarılı!
```

### 3. İlk Projemizi Oluşturalım
Şimdi basit bir blog sitesi yapalım. Bu, Django öğrenmek için harika bir başlangıç projesidir:

```bash
# Blog projesi oluşturalım
django-admin startproject blog

# Proje klasörüne gidelim
cd blog

# Geliştirme sunucusunu başlatalım
python manage.py runserver
```

Tarayıcınızda `http://127.0.0.1:8000` adresine giderek Django'nun karşılama sayfasını görebilirsiniz. Bu sayfa, her şeyin doğru çalıştığını gösterir.

## Proje Yapısı 📁

Django projemizin klasör yapısını bir ev planına benzetebiliriz. Her odanın bir görevi olduğu gibi, her dosyanın da bir görevi var:

```
blog/
    ├── manage.py          # Evin anahtarı gibi - projeyi yönetir
    └── blog/
        ├── __init__.py    # Boş dosya - klasörün Python paketi olduğunu belirtir
        ├── settings.py    # Evin kuralları gibi - proje ayarlarını içerir
        ├── urls.py        # Evin kapıları gibi - hangi URL'nin nereye gideceğini belirtir
        ├── asgi.py        # Sunucu bağlantısı için gerekli
        └── wsgi.py        # Sunucu bağlantısı için gerekli
```

## İlk Uygulamamızı Oluşturalım 🛠️

Django'da her özellik bir "uygulama" içinde geliştirilir. Bunu bir evin odaları gibi düşünebilirsiniz:

```bash
# Blog uygulaması oluşturalım
python manage.py startapp posts
```

Bu komut bize yeni bir klasör yapısı oluşturur:

```
blog/
    ├── manage.py
    ├── blog/
    │   └── ...
    └── posts/
        ├── migrations/    # Veritabanı değişikliklerinin kaydı
        ├── __init__.py
        ├── admin.py      # Yönetici paneli ayarları
        ├── apps.py       # Uygulama ayarları
        ├── models.py     # Veri yapılarını tanımladığımız yer
        ├── tests.py      # Test dosyası
        └── views.py      # Sayfaların işleyişini yazdığımız yer
```

### Uygulamayı Projeye Ekleyelim
Yeni oluşturduğumuz uygulamayı Django'ya tanıtmalıyız. Bu işlemi `blog/settings.py` dosyasında yaparız:

```python
INSTALLED_APPS = [
    'django.contrib.admin',  # Django'nun hazır admin paneli
    'django.contrib.auth',   # Kullanıcı işlemleri
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'posts',  # Bizim yeni eklediğimiz uygulama
]
```

## Model Oluşturma 📝

Modeller, veritabanı tablolarımızı tanımlar. Bunu bir Excel tablosuna benzetebiliriz:

```python
# posts/models.py
from django.db import models
from django.utils import timezone

class BlogPost(models.Model):
    # Başlık alanı - en fazla 200 karakter
    baslik = models.CharField(max_length=200)
    
    # İçerik alanı - sınırsız metin
    icerik = models.TextField()
    
    # Tarih alanı - otomatik şimdiki zaman
    tarih = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.baslik  # Admin panelinde görünecek isim
```

Bu model, her blog yazısı için:
- Bir başlık (örn: "İlk Blog Yazım")
- Bir içerik (örn: "Bugün Django öğrenmeye başladım...")
- Bir tarih (örn: "2024-01-20 15:30")
saklar.

### Veritabanını Güncelleme
Model oluşturduktan sonra veritabanına bu değişiklikleri bildirmeliyiz:

```bash
# Değişiklikleri hazırla
python manage.py makemigrations

# Değişiklikleri uygula
python manage.py migrate
```

Bu komutlar, modelimizi veritabanı tablosuna dönüştürür.

## Admin Paneli 👨‍💼

Django'nun en güzel özelliklerinden biri hazır admin panelidir. Bunu sitenizin yönetim paneli gibi düşünebilirsiniz:

```python
# posts/admin.py
from django.contrib import admin
from .models import BlogPost

admin.site.register(BlogPost)  # BlogPost modelini admin paneline ekle
```

### Admin Kullanıcısı Oluşturma
Admin paneline giriş yapabilmek için bir yönetici hesabı oluşturalım:

```bash
python manage.py createsuperuser
# Size kullanıcı adı, email ve şifre soracak
```

Admin paneline `http://127.0.0.1:8000/admin` adresinden erişebilirsiniz.

## URL ve Görünümler 🌍

### URL Tanımlama
URL'leri evinizin kapıları gibi düşünün. Her kapı farklı bir odaya açılır:

```python
# blog/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # Admin paneli için
    path('', include('posts.urls')),  # Blog sayfaları için
]
```

Blog sayfaları için URL'leri tanımlayalım:

```python
# posts/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),  # Ana sayfa
    path('post/<int:pk>/', views.post_detail, name='post_detail'),  # Detay sayfası
]
```

### Görünümler (Views)
Görünümler, URL'lere gelen istekleri işler. Bir garson gibi, isteği alır ve gerekli işlemleri yapar:

```python
# posts/views.py
from django.shortcuts import render, get_object_or_404
from .models import BlogPost

def post_list(request):
    # Tüm blog yazılarını al ve tarihe göre sırala
    posts = BlogPost.objects.all().order_by('-tarih')
    # Template'e gönder
    return render(request, 'posts/post_list.html', {'posts': posts})

def post_detail(request, pk):
    # Belirli bir blog yazısını al
    post = get_object_or_404(BlogPost, pk=pk)
    # Template'e gönder
    return render(request, 'posts/post_detail.html', {'post': post})
```

## Şablonlar (Templates) 🎨

Şablonlar, sitenizin görünen yüzüdür. Bir restoranın menüsü gibi, içeriği güzel bir şekilde sunar:

```html
<!-- posts/templates/posts/base.html -->
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}Blog{% endblock %}</title>
    <!-- Bootstrap CSS - hazır stil kütüphanesi -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <!-- Navigasyon çubuğu -->
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
        <div class="container">
            <a class="navbar-brand" href="{% url 'post_list' %}">Blog</a>
        </div>
    </nav>
    
    <!-- Ana içerik -->
    <main class="container mt-4">
        {% block content %}
        {% endblock %}
    </main>
</body>
</html>

<!-- posts/templates/posts/post_list.html -->
{% extends 'posts/base.html' %}

{% block content %}
    {% for post in posts %}
        <!-- Her blog yazısı için bir kart -->
        <article class="card mb-4">
            <div class="card-body">
                <h2 class="card-title">
                    <a href="{% url 'post_detail' pk=post.pk %}">
                        {{ post.baslik }}
                    </a>
                </h2>
                <p class="text-muted">{{ post.tarih|date:"d F Y" }}</p>
                <p class="card-text">{{ post.icerik|truncatewords:30 }}</p>
            </div>
        </article>
    {% endfor %}
{% endblock %}

<!-- posts/templates/posts/post_detail.html -->
{% extends 'posts/base.html' %}

{% block content %}
    <!-- Blog yazısının detay sayfası -->
    <article class="card">
        <div class="card-body">
            <h1 class="card-title">{{ post.baslik }}</h1>
            <p class="text-muted">{{ post.tarih|date:"d F Y" }}</p>
            <p class="card-text">{{ post.icerik }}</p>
        </div>
    </article>
{% endblock %}
```

## Form İşlemleri 📝

Formlar, kullanıcıdan bilgi almak için kullanılır. Bir sipariş formu gibi düşünebilirsiniz:

```python
# posts/forms.py
from django import forms
from .models import BlogPost

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['baslik', 'icerik']  # Hangi alanları göstereceğiz
```

Form için görünüm ekleyelim:

```python
# posts/views.py
from django.shortcuts import render, redirect
from .forms import BlogPostForm

def post_create(request):
    if request.method == "POST":  # Form gönderildiğinde
        form = BlogPostForm(request.POST)
        if form.is_valid():  # Form doğru doldurulmuş mu?
            post = form.save()  # Kaydet
            return redirect('post_detail', pk=post.pk)  # Detay sayfasına yönlendir
    else:  # Sayfa ilk açıldığında
        form = BlogPostForm()
    return render(request, 'posts/post_form.html', {'form': form})
```

Form şablonu oluşturalım:

```html
<!-- posts/templates/posts/post_form.html -->
{% extends 'posts/base.html' %}

{% block content %}
    <h2>Yeni Blog Yazısı</h2>
    <form method="POST">
        {% csrf_token %}  <!-- Güvenlik için gerekli -->
        {{ form.as_p }}  <!-- Formu paragraflar halinde göster -->
        <button type="submit" class="btn btn-primary">Kaydet</button>
    </form>
{% endblock %}
```

## Ödevler 🎯

### Ödev 1: Yorum Sistemi
Blog yazılarına yorum yapılabilmesini sağlayın. Adımlar:

1. Yorum modeli oluşturun:
```python
class Yorum(models.Model):
    post = models.ForeignKey(BlogPost, on_delete=models.CASCADE)
    yazar = models.CharField(max_length=100)
    icerik = models.TextField()
    tarih = models.DateTimeField(auto_now_add=True)
```

2. Yorum formu ekleyin
3. Yorumları blog yazısının altında listeleyin

### Ödev 2: Kategori Sistemi
Blog yazılarını kategorilere ayırın:

1. Kategori modeli oluşturun:
```python
class Kategori(models.Model):
    isim = models.CharField(max_length=100)
    aciklama = models.TextField(blank=True)
```

2. BlogPost modeline kategori alanı ekleyin
3. Kategoriye göre yazıları filtreleme özelliği ekleyin

## İpuçları ve Püf Noktalar 💡

1. **Veritabanı İşlemleri**
Veritabanı işlemlerini bir kütüphane gibi düşünün:

```python
# Yeni bir kitap (blog yazısı) eklemek
post = BlogPost(baslik="Django Öğreniyorum", icerik="Harika bir framework!")
post.save()

# Kitapları (blog yazılarını) listelemek
posts = BlogPost.objects.all()  # Tüm yazıları getir
post = BlogPost.objects.get(id=1)  # ID'si 1 olan yazıyı getir
recent_posts = BlogPost.objects.order_by('-tarih')[:5]  # Son 5 yazı
```

2. **Template Filtreleri**
Template filtreleri, verilerinizi göstermeden önce düzenler:

```html
{{ post.tarih|date:"d F Y" }}  <!-- Tarihi "20 Ocak 2024" formatında göster -->
{{ post.icerik|truncatewords:30 }}  <!-- İlk 30 kelimeyi göster -->
{{ post.baslik|upper }}  <!-- Başlığı büyük harflerle göster -->
```

3. **Static Dosyalar**
CSS, JavaScript gibi dosyaları eklemek için:

```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">
```

## Sık Sorulan Sorular ❓

1. **Django nedir ve ne için kullanılır?**
   - Django, web siteleri yapmak için kullanılan bir Python aracıdır
   - Bir şef gibi, size web sitesi yapmanız için gerekli her şeyi hazır sunar
   - Örnek: Blog siteleri, e-ticaret siteleri, sosyal medya siteleri yapabilirsiniz

2. **MTV nedir?**
   - Model: Veritabanı yapısı (Excel tablosu gibi)
   - Template: Görsel tasarım (Sitenin görünen yüzü)
   - View: İş mantığı (Garson gibi istekleri işler)

3. **Migrations ne işe yarar?**
   - Veritabanı değişikliklerini yönetir
   - Örnek: Yeni bir alan eklediğinizde veya bir alanı sildiğinizde bu değişiklikleri kaydeder

## Faydalı Kaynaklar 📚

1. [Django Resmi Dokümantasyon](https://docs.djangoproject.com/)
   - Django'nun resmi kılavuzu
   - Detaylı örnekler ve açıklamalar içerir

2. [Django Girls Tutorial](https://tutorial.djangogirls.org/tr/)
   - Başlangıç seviyesi için harika bir kaynak
   - Adım adım blog sitesi yapımını öğretir

3. [Mozilla Django Tutorial](https://developer.mozilla.org/en-US/docs/Learn/Server-side/Django)
   - Kapsamlı bir Django eğitimi
   - Pratik örneklerle öğrenme 