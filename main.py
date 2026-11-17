
from config import BOT_TOKEN
from telegram.ext import Application
from telegram.ext import CommandHandler


application = Application.builder().token(BOT_TOKEN).build()

async def start(update, context):
    await update.message.reply_text("سلام به ربات آب و هوا خوش آمدید ")

async def help_command(update, context):
    await update.message.reply_text("برای دریافت وضعیت آب و هوا میتونی "
                                    "نام شهر مورد نظر رو بفرستی یا موقعیتتو با ما به اشتراک بزاری")






application.add_handler(CommandHandler("start", start  ))
application.add_handler(CommandHandler("help", help_command))
application.run_polling()