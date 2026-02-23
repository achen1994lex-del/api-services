#!/usr/bin/env python3
"""
Crypto Trading Bot - Simple automated trading
"""

import time
import requests

# Configuration
API_KEY = "YOUR_API_KEY"
SYMBOL = "BTCUSDT"

def get_price():
    try:
        r = requests.get('https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT')
        return float(r.json()['price'])
    except:
        return None

def main():
    print("Crypto Trading Bot v1.0")
    print("Configure API_KEY before use")
    
    while True:
        price = get_price()
        if price:
            print(f"BTC: ${price}")
        time.sleep(60)

if __name__ == "__main__":
    main()
