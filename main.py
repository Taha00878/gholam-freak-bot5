
import os
import random
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

JOKES = [
    "😂 مغزت امروز مرخصیه یا کلاً استعفا داده؟",
    "داداش تو خودت یه اتفاق غیرمنتظره‌ای!",
    "برو بابا، حتی گوگل هم جوابتو نمی‌دونه!",
    "چه خبرته سلطان شلوغ‌کاری؟ 🤣",
    "این چه وضعشه؟ گند زدی به آرامش گروه!"
]

ROASTS = [
    "تو اگه سکوت کنی، دنیا جای قشنگ‌تری می‌شه 😂",
    "اعتمادبه‌نفست از سرعت اینترنتت بیشتره!",
    "یه کم آروم‌تر، گروه ظرفیت این همه شاهکار رو نداره!",
    "تو دیگه کی هستی؟ 😂",
    "برو یه لیوان آب بخور، شاید تنظیماتت درست شد!"
]

TRUTHS = [
    "آخرین دروغی که گفتی چی بود؟",
    "خنده‌دارترین خاطره‌ات چیه؟",
    "از کدوم عضو گروه بیشتر خجالت می‌کشی؟",
    "اگه نامرئی می‌شدی چیکار می‌کردی؟"
]

DARES = [
    "یه جوک تعریف کن!",
    "تا ۵ دقیقه فقط با ایموجی حرف بزن!",
    "از یکی از اعضای گروه تعریف کن!",
    "یه اسم خنده‌دار برای خودت انتخاب کن!"
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! من غلام فریکم 😂🔥\n"
        "برای بازی و شیطنت آماده‌ام!\n\n"
        "/joke شوخی\n"
        "/roast تیکه\n"
        "/truth حقیقت\n"
        "/dare جرئت"
    )

async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(JOKES))

async def roast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(ROASTS))

async def truth(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(TRUTHS))

async def dare(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(DARES))

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    if not message or not message.text:
        return

    text = message.text.lower()

    if "غلام" in text or "فریک" in text:
        await message.reply_text(random.choice(JOKES + ROASTS))

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("joke", joke))
    app.add_handler(CommandHandler("roast", roast))
    app.add_handler(CommandHandler("truth", truth))
    app.add_handler(CommandHandler("dare", dare))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

    print("Gholam Freak is running!")
    app.run_polling()

if __name__ == "__main__":
    main()
