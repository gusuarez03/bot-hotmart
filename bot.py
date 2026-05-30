import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("TOKEN_TELEGRAM", "")

async def start(update, context):
    await update.message.reply_text("¡Hola! 👋 Escribe precios o ayuda")

async def responder(update, context):
    t = update.message.text.lower()
    if "precio" in t:
        await update.message.reply_text("💰 Planes: Básico $47, Premium $97")
    elif "ayuda" in t:
        await update.message.reply_text("🆘 Email: soporte@tumarca.com")
    else:
        await update.message.reply_text("🤔 Escribe precios o ayuda")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))
print("🤖 Bot iniciado!")
app.run_polling()
