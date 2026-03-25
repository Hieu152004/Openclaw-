import telebot

TOKEN = "8406735664:AAECJqhOuYpSXjh5D7YiUYr4F15ZxBE_g78"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda m: True)
def reply(message):
    bot.reply_to(message, "Bot Railway đang chạy 😎")

bot.polling()
