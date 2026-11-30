import os
import requests
import time

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def get_gold_price():
    try:
        # TradingView XAUUSD - same feed
        url = "https://query1.finance.yahoo.com/v8/finance/chart/XAUUSD=X"
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers, timeout=10)
        data = r.json()
        price = data["chart"]["result"][0]["meta"]["regularMarketPrice"]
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
        msg = f"🟡 <b>GOLD PRICE UPDATE | XAUUSD</b>\n\n💰 Gold: <b>${price} / oz</b>\n\n📊 Source: TradingView XAUUSD | @Wynefx"
        send_msg(msg)
        print("Sent:", price)
    else:
        print("Price nahi mili")
    time.sleep(3)
