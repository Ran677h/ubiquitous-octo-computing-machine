import requests
import time
import telebot
from flask import Flask
import threading


app = Flask(__name__)


TOKEN = "8534335755:AAGWG-L_M2EIVHzv1lil7bYgCnLooS0iyHI"
bot = telebot.TeleBot(TOKEN)


CHANNEL_ID = "@ton_price0"
currencies = {"usd": "🇺🇸", "eur": "🇪🇺"}


def get_ton_price():
    try:
        res = requests.get(
            "https://api.coingecko.com/api/v3/simple/price",
            params={"ids": "the-open-network", "vs_currencies": ",".join(currencies)},
            timeout=5
        )
        return res.json()["the-open-network"]
    except:
        return {}


def run_bot():
    while True:
        data = get_ton_price()
        if data:
            text = ""
            for k, flag in currencies.items():
                text += f"{flag}: {data.get(k, 0)}$\n"
            bot.send_message(CHANNEL_ID, text)
        time.sleep(60)


@app.route('/')
def home():
    return "✅ Bot is running successfully!"


def run_flask():
    app.run(host='0.0.0.0', port=8080)

threading.Thread(target=run_flask).start()
threading.Thread(target=run_bot).start()