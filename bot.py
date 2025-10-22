import telebot

BOT_TOKEN = "توکن-BotFather"
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.InlineKeyboardMarkup()
    web_app = telebot.types.WebAppInfo("https://YOUR-SERVER-URL")  # لینک سرور
    markup.add(telebot.types.InlineKeyboardButton("باز کردن اپ آگهی", web_app=web_app))
    bot.send_message(message.chat.id, "سلام! اپ آگهی رو باز کن:", reply_markup=markup)

@bot.message_handler(content_types=['web_app_data'])
def webapp_data(msg):
    bot.send_message(msg.chat.id, f"داده دریافت شد: {msg.web_app_data.data}")

bot.infinity_polling()
