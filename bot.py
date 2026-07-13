import telebot
from config import token

bot = telebot.TeleBot(token)

    
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.send_message(message, "Куку")
bot.polling()

