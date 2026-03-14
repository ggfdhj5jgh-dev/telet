import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("8390939059:AAEl_4xnErU3Cn4XOouiFdIAMwJYLRWQL74")  # حط التوكن هنا أو في متغير البيئة

# أمر /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً! أنا بوت تجربة\n"
        "أرسل لي أي رسالة وراح أرجعها إليك\n"
        "أو استخدم /echo [نص] لترجيع النص"
    )

# أمر /echo
async def echo_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = " ".join(context.args)
    if text:
        await update.message.reply_text(text)
    else:
        await update.message.reply_text("اكتب نص بعد الأمر مثل: /echo مرحبا")

# يرجع أي رسالة عادية
async def echo_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(update.message.text)

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("echo", echo_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo_message))
    print("البوت شغال...")
    app.run_polling()