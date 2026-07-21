# 📋 Duty Related - Görev Yönetim Sistemi

Bu proje Flask ile geliştirilmiş, yerel ağda çalışabilen kişisel görev yönetim uygulamasıdır.

Özellikler:

- Kullanıcı kayıt sistemi
- Kullanıcı giriş sistemi
- Her kullanıcının kendi görevleri
- Görev ekleme
- Görev silme
- Görev tamamlama
- Kategori sistemi
- Öncelik sistemi
- Tarih ekleme
- Dark mode
- Mobil uyumlu tasarım
- SQLite veritabanı


---

# 📁 Proje Yapısı

```
todo-proje/

├── app.py
├── config.py
├── requirements.txt
├── run.sh
│
├── instance/
│   └── todo.db
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   └── register.html
│
└── static/
    ├── style.css
    └── app.js

```


---

# ⚙️ Kurulum


## 1. Python sanal ortam oluşturma


Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```


Windows CMD:

```cmd
python3 -m venv venv
venv\Scripts\activate
```


Windows PowerShell:

```powershell
python3 -m venv venv
venv\Scripts\Activate.ps1
```


---

## 2. Paketleri yükleme


```bash
pip install -r requirements.txt
```


---

# ▶️ Çalıştırma


Linux:

```bash
python3 app.py
```


Windows:

```cmd
python app.py
```


Başarılı çalışırsa:

```
Running on http://0.0.0.0:5000
```


görülür.


---

# 🌐 Aynı Ağdaki Kişiler Nasıl Bağlanır?


Bu uygulama yerel ağ üzerinde çalışabilir.


Öncelikle uygulamanın çalıştığı bilgisayarın IP adresini öğrenin.


## Windows:

CMD aç:

```cmd
ipconfig
```


Şu satırı bulun:

```
IPv4 Address
```


Örnek:

```
192.168.1.50
```


## Linux:

Terminal:

```bash
ip addr
```


veya:

```bash
hostname -I
```


Örnek:

```
192.168.1.50
```



---

Diğer kişiler aynı Wi-Fi ağına bağlıysa tarayıcıya:


```
http://192.168.1.50:5000
```


yazarak bağlanabilir.


Önemli:

`192.168.1.50` yerine uygulamanın çalıştığı bilgisayarın gerçek IP adresi yazılmalıdır.


---

# 🔥 Bağlantı Olmazsa


## 1. Flask dış bağlantıya açık mı?


`app.py` sonunda şu olmalıdır:


```python
app.run(
    host="0.0.0.0",
    port=5000,
    debug=True
)
```


---

## 2. Güvenlik duvarı kontrolü


Windows:

```
Ayarlar
→ Gizlilik ve Güvenlik
→ Windows Güvenliği
→ Güvenlik Duvarı
→ Uygulamaya izin ver
```


Python için:

```
Özel Ağ
```

izni verilmelidir.


---

## 3. Aynı ağ kontrolü


Çalışan bilgisayar:

```
192.168.1.50
```


Bağlanan cihaz:

```
192.168.1.x
```


olmalıdır.


Farklı ağlardaysa çalışmaz.


---

# 👤 Kullanıcı Sistemi


Her kullanıcı kayıt olduktan sonra kendi hesabına girer.


Örneğin:


Ali:

```
Ali hesabı
 ├── Sunucu kur
 └── Python öğren
```


Ayşe:

```
Ayşe hesabı
 ├── Kitap oku
 └── Spor yap
```


Ali, Ayşe'nin görevlerini göremez.


---

# 🗄️ Veritabanı


Uygulama SQLite kullanır.


Veritabanı:

```
instance/todo.db
```


içerisinde tutulur.


---

# 🔄 Veritabanını sıfırlama


Tüm kullanıcıları ve görevleri silmek için:


```bash
rm instance/todo.db
```


Sonra uygulamayı tekrar başlatın.


---

# 🛠️ Geliştirme


Yeni özellik eklemek için:


HTML:

```
templates/
```


CSS:

```
static/style.css
```


JavaScript:

```
static/app.js
```


Python:

```
app.py
```


üzerinden geliştirme yapılır.


---

# 🚀 Gelecek Geliştirmeler


Planlanan özellikler:


- AI görev asistanı
- Bildirim sistemi
- Kanban görünümü
- Grafik dashboard
- Docker desteği
- HTTPS yayınlama
- Mobil uygulama desteği


---

# Lisans

Kişisel kullanım ve geliştirme amaçlıdır.
