from flask import Flask, request
import telebot

TOKEN = "7959340550:AAFTSMvWMP83I4Cs5npfA97V_hh4PXUiF7c"
WEBHOOK_PATH = "/webhook"
WEBHOOK_URL = "https://your-app-name.onrender.com" + WEBHOOK_PATH

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

bot.remove_webhook()
bot.set_webhook(url=WEBHOOK_URL)

@app.route(WEBHOOK_PATH, methods=['POST'])
def webhook():
    json_str = request.get_data().decode('utf-8')
    update = telebot.types.Update.de_json(json_str)
    bot.process_new_updates([update])
    return "OK", 200

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "سلام! بات روی Render فعال است.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"شما گفتید: {message.text}")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)