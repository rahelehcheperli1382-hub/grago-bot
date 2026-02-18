import telebot
import os

TOKEN = os.environ.get("8525004415:AAFY6OWpNey7V-BG29Jv-xjAqAbJsruPEOA")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "سلام! من آماده‌ام 😎")

# نمونه تگ کردن
@bot.message_handler(commands=['tag'])
def tag(message):
    bot.reply_to(message, "این یه تست تگ هست!")

bot.infinity_polling()
