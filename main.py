from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data received'}), 400

    symbol = data.get('symbol', 'N/A')
    price = data.get('price', 'N/A')
    signal = data.get('signal', 'N/A')

    message = f"🚀 **تنبيه نظام AGAF الذكي** 🚀\n\n📈 السهم: {symbol}\n💰 السعر الحالي: {price}\n📡 الإشارة: {signal}"

    # إرسال الإشعار إلى ntfy
    requests.post("https://ntfy.sh/agaf-alerts", data=message.encode('utf-8'))

    print(f"[AGAF] Alert sent for {symbol} at price {price}")
    return jsonify({'status': 'ok'}), 200


@app.route('/')
def index():
    return 'AGAF System is running ✅', 200
