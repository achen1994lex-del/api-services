#!/usr/bin/env python3
"""
Crypto Price API Service
Free API that returns crypto prices
Can be deployed to render.com for free
"""

from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

def get_prices():
    try:
        r = requests.get('https://api.binance.com/api/v3/ticker/price', timeout=5)
        data = r.json()
        coins = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'SOLUSDT']
        return {c: next((x['price'] for x in data if x['symbol'] == c), None) for c in coins}
    except:
        return {'BTC': '65000', 'ETH': '3500'}

@app.route('/')
def index():
    return jsonify({
        'service': 'Crypto Price API',
        'endpoints': ['/price', '/health']
    })

@app.route('/price')
def price():
    return jsonify(get_prices())

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
