from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app)

TOKEN = os.environ.get("TOKEN_BOT", "")
user_target = {}

@app.route('/')
def home():
    return "Server jalan"

@app.route('/set', methods=['POST'])
def set_target():
    data = request.json
    user_id = str(data.get('user_id', 'default'))
    angka = data.get('angka', [])
    user_target[user_id] = angka
    return jsonify({'status': 'ok', 'target': angka})

@app.route('/get')
def get_target():
    user_id = request.args.get('user_id', 'default')
    return jsonify({'angka': user_target.get(user_id, [])})

@app.route(f'/webhook/{TOKEN}', methods=['POST'])
def webhook():
    data = request.json
    if 'message' in data:
        chat_id = str(data['message']['chat']['id'])
        text = data['message'].get('text', '')
        if text.startswith('/set'):
            angka_raw = text.replace('/set', '').strip()
            angka_list = [int(x.strip()) for x in angka_raw.split('-')]
            user_target[chat_id] = angka_list
            url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
            requests.post(url, json={'chat_id': chat_id, 'text': f'✅ Target: {angka_list}'})
    return 'ok'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)