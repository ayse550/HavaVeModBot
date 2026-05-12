# 🌤️ Hava ve Mod Botu: Akıllı Yaşam Asistanı
 
Bu proje, Python programlama dili kullanılarak geliştirilmiş, kullanıcıların günlük yaşamsal verilerini (hava durumu, UV indeksi, motivasyon) tek bir merkezden, kullanıcı dostu bir arayüzle takip etmelerini sağlayan gelişmiş bir **Telegram Botu**dur.
 
## 🚀 Temel Özellikler
Bot, kullanıcı deneyimini (UX) ön planda tutan **4 satırlı özel menü** mimarisiyle şu hizmetleri sunar:
 
* 🌡️ **Anlık Hava Durumu:** Şehir bazlı sıcaklık, hissedilen sıcaklık, nem ve durum bilgilerini gerçek zamanlı sunar.
* ☀️ **Canlı UV Raporu:** Konum bazlı UV indeksi analizi yaparak cilt ve göz sağlığı için tavsiyelerde bulunur.
* ✨ **Günün Motivasyonu:** Global kaynaklardan çekilen ilham verici sözleri anlık Türkçe çevirisiyle paylaşır.
* 🕶️ **Optik Sağlık Köşesi:** UV400 koruması ve göz sağlığı hakkında farkındalık yaratan ipuçları içerir.
* 🌟 **Bütünsel Esenlik:** Günlük olumlamalar ve su içme hatırlatıcıları ile kişisel gelişimi destekler.
 
## 🛠️ Teknik Altyapı
Proje, modüler ve ölçeklenebilir bir yazılım mimarisi üzerine inşa edilmiştir:
* **Dil:** Python 3.14
* **Kütüphaneler:** `python-telegram-bot`, `requests`, `python-dotenv`
* **API Kaynakları:** OpenWeatherMap API, ZenQuotes API, MyMemory Translation API
 
## 📂 Proje Yapısı
Sorumlulukların ayrılması (Separation of Concerns) prensibiyle dosyalar şu şekilde organize edilmiştir:
* `main.py`: Uygulamanın giriş noktası ve komut yönlendirmeleri.
* `handlers.py`: API haberleşmesi ve botun mantıksal işlevleri.
* `config.py`: Yapılandırma ve çevre değişkenlerinin yönetimi.
 
## ⚙️ Kurulum ve Çalıştırma
 
### 1. Bağımlılıkları Yükleyin
```bash
pip install python-telegram-bot requests python-dotenv

## Bir .env dosyası oluşturarak aşağıdaki anahtarları ekleyin:
TELEGRAM_TOKEN=SENIN_BOT_TOKENIN
WEATHER_API_KEY=SENIN_OPENWEATHER_ANAHTARIN ##

## Uygulamayı başlatın.
python main.py ##


Güvenlik ve Hata Yönetimi
Hassas Veri: API anahtarları asla kod içerisine gömülmemiş, .env dosyası ve .gitignore filtresi ile korunmuştur.
Hata Yönetimi: API kesintileri veya kullanıcı hatalarında botun çökmesini engelleyen try-except blokları ve fallback mekanizmaları uygulanmıştır.
Geliştiren: Ayşe Altınkaya 241701052| Mayıs 2026
