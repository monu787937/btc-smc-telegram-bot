import requests
import time
import os

TOKEN = os.getenv("8322705887:AAFuAF7aFLGZi7AavYHrVtTdW-BOZwJ-700")
CHAT_ID = os.getenv("1815391301")

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def get_candles(tf="5m", limit=50):
    url = f"https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval={tf}&limit={limit}"
    return requests.get(url).json()

def bullish_bos(candles):
    highs = [float(c[2]) for c in candles]
    closes = [float(c[4]) for c in candles]
    return closes[-1] > max(highs[:-1])

def bearish_bos(candles):
    lows = [float(c[3]) for c in candles]
    closes = [float(c[4]) for c in candles]
    return closes[-1] < min(lows[:-1])

send("🤖 Bot started successfully")

while True:
    try:
        c5 = get_candles("5m")

        if bullish_bos(c5):
            send(
                "🔔 BTC BUY SIGNAL\n\n"
                "• 5m Bullish BOS\n"
                "• Trend bullish\n\n"
                "⚠️ Entry: Pullback wait\n"
                "Risk: 1%"
            )
            time.sleep(900)

        elif bearish_bos(c5):
            send(
                "🔔 BTC SELL SIGNAL\n\n"
                "• 5m Bearish BOS\n"
                "• Trend bearish\n\n"
                "⚠️ Entry: Pullback wait\n"
                "Risk: 1%"
            )
            time.sleep(900)

        time.sleep(60)

    except Exception as e:
        print("Error:", e)
        time.sleep(60)
