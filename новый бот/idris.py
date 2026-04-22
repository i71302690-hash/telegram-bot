import telebot

TOKEN = "8139497272:AAFGI8BIRNEi1JqTVswduhg1dIgVT5M5yaQ"

bot = telebot.TeleBot(TOKEN)

# /start
@bot.message_handler(commands=['start'])
def start_message(message):
    bot.reply_to(message, "Привет! Я твой первый Telegram-бот.")

# /help
@bot.message_handler(commands=['help'])
def help_message(message):
    bot.reply_to(message, "Доступные команды: /start, /help, /about")

# /about
@bot.message_handler(commands=['about'])
def about_message(message):
    bot.reply_to(message, "Я очень простой бот, созданный на Python.")

bot.polling()