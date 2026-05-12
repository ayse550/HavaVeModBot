import requests
import random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes
from config import WEATHER_KEY
 
# 1. BAŞLANGIÇ VE 4 SATIRLI MENÜ (Hata aldığın kritik kısım)
async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ['/hava <şehir>', '/motivasyon'],
        ['/uv <şehir>', '/optik_ipucu'],
        ['/olumlama', '/su_takibi'],
        ['/yardim']
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "Selam Millet! ✨ Gelişmiş Yaşam Asistanın Hazır.\n"
        "Aşağıdaki menüden dilediğin özelliği kullanabilirsin:",
        reply_markup=reply_markup
    )
 
# 2. ANLIK HAVA DURUMU (Canlı Veri)
async def hava_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Lütfen bir şehir belirtin. Örn: /hava İstanbul")
        return
    sehir = " ".join(context.args)
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={sehir}&appid={WEATHER_KEY}&units=metric&lang=tr"
        data = requests.get(url, timeout=5).json()
        if data["cod"] != 200:
            await update.message.reply_text("⚠️ Şehir bulunamadı.")
            return
        
        derece = data["main"]["temp"]
        hissedilen = data["main"]["feels_like"]
        durum = data["weather"][0]["description"].capitalize()
        nem = data["main"]["humidity"]
 
        mesaj = (
            f"🌍 **Şehir:** {sehir.capitalize()}\n"
            f"🌡️ **Sıcaklık:** {derece}°C\n"
            f"🤔 **Hissedilen:** {hissedilen}°C\n"
            f"☁️ **Durum:** {durum}\n"
            f"💧 **Nem:** %{nem}"
        )
        await update.message.reply_text(mesaj, parse_mode='Markdown')
    except:
        await update.message.reply_text("Hava durumu bilgisi şu an alınamadı.")
 
# 3. CANLI UV İNDEKSİ (Koordinat Tabanlı Canlı Veri)
async def uv_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Lütfen bir şehir belirtin.")
        return
    sehir = context.args[0]
    try:
        geo_url = f"http://api.openweathermap.org/data/2.5/weather?q={sehir}&appid={WEATHER_KEY}"
        geo_data = requests.get(geo_url).json()
        lat, lon = geo_data["coord"]["lat"], geo_data["coord"]["lon"]
 
        uv_url = f"http://api.openweathermap.org/data/2.5/uvi?lat={lat}&lon={lon}&appid={WEATHER_KEY}"
        uv_data = requests.get(uv_url).json()
        uv_degeri = uv_data["value"]
 
        if uv_degeri < 3: tavsiye = "✅ Düşük risk."
        elif uv_degeri < 6: tavsiye = "⚠️ Orta risk. Güneş gözlüğü kullanın."
        else: tavsiye = "🚨 Yüksek risk! Korunmayı unutmayın."
 
        await update.message.reply_text(f"☀️ **{sehir.capitalize()} Canlı UV Raporu**\n\n🔢 UV: {uv_degeri}\n📢 Tavsiye: {tavsiye}")
    except:
        await update.message.reply_text("UV verisi çekilemedi.")
 
# 4. MOTİVASYON (API + Çeviri)
async def motivasyon_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        res = requests.get("https://zenquotes.io/api/random", timeout=5).json()
        ing_soz = res[0]['q']
        cevir_url = f"https://api.mymemory.translated.net/get?q={ing_soz}&langpair=en|tr"
        tr_soz = requests.get(cevir_url, timeout=5).json()['responseData']['translatedText']
        await update.message.reply_text(f"✨ **Günün Sözü:**\n\n{tr_soz}")
    except:
        await update.message.reply_text("Motivasyon servisinde hata oluştu.")
 
# 5. OLUMLAMA, SU, OPTİK, YARDIM
async def olumlama_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    olumlamalar = ["Bugün harika şeyler olacak.", "Vücudumu seviyorum.", "Zihnim berrak."]
    await update.message.reply_text(f"🌟 {random.choice(olumlamalar)}")
 
async def optik_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🕶️ Göz sağlığı için UV400 camları tercih edin.")
 
async def su_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("💧 Su içmeyi unutma! Sağlığın her şeyden önemli.")
 
async def yardim_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Menüdeki butonlarla hızlıca işlem yapabilirsin!")
 