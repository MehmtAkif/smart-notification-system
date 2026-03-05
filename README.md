# 🔔 Smart Notification System

## Proje Tanımı
Polymorphism kullanarak Email, SMS ve Push bildirimlerini 
tek bir arayüzden yöneten modüler bir bildirim sistemi.

## 📁 Dosya Yapısı
```
smart_notification_system/
│
├── notifications.py   → Bildirim class'ları (Email, SMS, Push)
├── utils.py           → Mesaj üretimi ve zaman damgası
└── main.ipynb         → Ana sistem akışı
```

## 🛠️ Kullanılan Kavramlar
- **Polymorphism** → Her bildirim türü farklı davranış sergiler
- **Özel Metodlar** → `__str__` ile okunabilir çıktı
- **Hata Yönetimi** → `try/except` ile boş mesaj kontrolü
- **Standart Kütüphaneler** → `datetime`, `random`
- **Modüler Yapı** → `.py` dosyaları ve import

## 📌 Sistem Akışı
1. Rastgele mesaj üretilir
2. Email, SMS, Push bildirimleri oluşturulur
3. Her bildirim kendi `send()` metoduyla gönderilir
4. Boş mesaj kontrolü `try/except` ile yapılır