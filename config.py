import os
from dotenv import load_dotenv
 
# .env dosyasındaki değişkenleri sisteme yükler
load_dotenv()
 
# Değişkenleri diğer dosyalardan erişilebilir yapıyoruz
TOKEN = os.getenv("TELEGRAM_TOKEN")
WEATHER_KEY = os.getenv("WEATHER_API_KEY")