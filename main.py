
from config import BOT_TOKEN
from telegram.ext import Application
from telegram.ext import CommandHandler


application = Application.builder().token(BOT_TOKEN).build()

async def start(update, context):
    await update.message.reply_text("سلام به ربات آب و هوا خوش آمدید ")

application.add_handler(CommandHandler("start", start  ))
application.run_polling()
