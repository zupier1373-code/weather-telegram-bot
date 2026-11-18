from config import BOT_TOKEN
from telegram.ext import Application
from telegram.ext import CommandHandler
from telegram import KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import MessageHandler , filters


application = Application.builder().token(BOT_TOKEN).build()

async def start(update, context):
    await update.message.reply_text(
        "سلام به ربات آب و هوا خوش آمدید ",
        reply_markup=reply_keyboard
                                    )

async def help_command(update, context):
    await update.message.reply_text("برای دریافت وضعیت آب و هوا میتونی "
                                    "نام شهر مورد نظر رو بفرستی یا موقعیتتو با ما به اشتراک بزاری")

async def receive_location(update, context):
    location = update.message.location
    latitude = location.latitude
    longitude = location.longitude
    await update.message.reply_text(f"موقعیت شما دریافت شد:\n"
                                    f"Latitude: {latitude}\n"
                                    f"Longitude: {longitude}"
    )
async def receive_city(update, context):
    city = update.message.text
    await update.message.reply_text(f"شهر انتخابی شما : {city} ")
location_button = KeyboardButton(
    text="ارسال موقعیت من 📍",
    request_location=True
)

reply_keyboard = ReplyKeyboardMarkup(
    [[location_button]],
    resize_keyboard=True,
    one_time_keyboard=True
)



application.add_handler(CommandHandler("start", start  ))
application.add_handler(CommandHandler("help", help_command))
application.add_handler(MessageHandler(filters.LOCATION, receive_location))
application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_city))
application.run_polling()