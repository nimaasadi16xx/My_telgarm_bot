import telebot

TOKEN = "9142197260:AAG2yxoKzWIrbRURAdAiwe9y05RjJPuXdcs"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "سلام! 👋 به ربات خوش اومدی."
    )

bot.infinity_polling()
