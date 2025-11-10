from flask import Flask, request, jsonify
import requests
from config import TELEGRAM_TOKEN, CHAT_ID

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ AGAF Bridge is running — waiting for TradingView signals!"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    print("⚡ New signal received:")
    print(data)

    message = (f"🚨 *New Trading Signal!*

"
               f"📊 Symbol: {data.get('symbol')}
"
               f"💰 Price: {data.get('price')}
"
               f"📈 Signal: {data.get('signal')}
"
               f"⚙️ Strategy: {data.get('strategy')}")

    send_to_telegram(message)
    return jsonify({"status": "success", "message": "Signal received"}), 200

def send_to_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "Markdown"}
    requests.post(url, json=payload)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
