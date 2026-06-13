from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

TOKEN = "8961201117:AAFQiKojOho3uVvEc38-Zla84yZKN0CWptc"

total_seconds = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً 👋\n"
        "ابعتي Voice Messages أو اعملي Forward لها.\n"
        "/total لمعرفة المجموع\n"
        "/reset لتصفير الحساب"
    )


async def voice_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    duration = update.message.voice.duration

    if user_id not in total_seconds:
        total_seconds[user_id] = 0

    total_seconds[user_id] += duration

    hours = total_seconds[user_id] // 3600
    minutes = (total_seconds[user_id] % 3600) // 60
    seconds = total_seconds[user_id] % 60

    await update.message.reply_text(
        f"✅ تمت الإضافة.\n"
        f"المجموع الحالي:\n"
        f"{hours} ساعة، {minutes} دقيقة، {seconds} ثانية"
    )


async def total(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    seconds = total_seconds.get(user_id, 0)

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    await update.message.reply_text(
        f"📊 إجمالي الوقت:\n"
        f"{hours} ساعة، {minutes} دقيقة، {secs} ثانية"
    )


async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    total_seconds[user_id] = 0
    await update.message.reply_text("✅ تم تصفير العداد.")


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("total", total))
app.add_handler(CommandHandler("reset", reset))
app.add_handler(MessageHandler(filters.VOICE, voice_handler))

app.run_polling()
