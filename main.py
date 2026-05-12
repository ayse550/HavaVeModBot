from telegram.ext import ApplicationBuilder, CommandHandler
from config import TOKEN
from handlers import (
    start_handler,
    motivasyon_handler,
    hava_handler,
    uv_handler,
    olumlama_handler,
    optik_handler,
    su_handler,
    yardim_handler
)
 
if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
 
    # Tüm komutları sisteme kaydediyoruz
    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("hava", hava_handler))
    app.add_handler(CommandHandler("motivasyon", motivasyon_handler))
    app.add_handler(CommandHandler("uv", uv_handler))
    app.add_handler(CommandHandler("olumlama", olumlama_handler))
    app.add_handler(CommandHandler("optik_ipucu", optik_handler))
    app.add_handler(CommandHandler("su_takibi", su_handler))
    app.add_handler(CommandHandler("yardim", yardim_handler))
 
    print("🚀 Botun başarıyla çalışıyor Ayşe!")
    app.run_polling()