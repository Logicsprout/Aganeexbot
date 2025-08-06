import os
import telebot
from keep_alive import keep_alive

# Get token from Replit secrets
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🚀 AganeeX Bot Activated! Ready to send buy/sell alerts!")

@bot.message_handler(commands=['buy'])
def buy_signal(message):
    bot.send_message(message.chat.id, "📈 BUY Signal 🔔 \nReason: Breakout above resistance ⚡")

@bot.message_handler(commands=['sell'])
def sell_signal(message):
    bot.send_message(message.chat.id, "📉 SELL Signal 🔻 \nReason: Breakdown below support ⚠️")

# Keep the bot running
keep_alive()
bot.polling()
