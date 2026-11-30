import os
import requests
import time

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def get_gold_price():
    try:
        url = "https://data-asg.goldprice.org/dbXRates/USD"
        r = requests.get(url, timeout=10)
        data = r.json()
        price = data["items"][0]["curr"]
        return round(price, 2)
    except Exception as e:
        print("Error:", e)
        return None

def send_msg(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"})

while True:
    price = get_gold_price()
    if price:
        msg = f"🟡 <b>GOLD PRICE UPDATE</b>\n\n💰 Gold: <b>${price} / oz</b>\n\n📊 Live Rate | @Wynefx"
        send_msg(msg)
        print("Sent:", price)
    else:
        print("Price nahi mili")
    time.sleep(1800)
