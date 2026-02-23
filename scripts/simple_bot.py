#!/usr/bin/env python3
"""
Simple Telegram Bot - Ready to use
"""

import requests

# Configuration
BOT_TOKEN = "YOUR_BOT_TOKEN"
ADMIN_ID = "YOUR_ADMIN_ID"

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": chat_id, "text": text}
    return requests.post(url, json=data)

def main():
    print("Telegram Bot Template")
    print("1. Create bot: @BotFather")
    print("2. Get token")
    print("3. Replace BOT_TOKEN")
    print("4. Run: python3 simple_bot.py")

if __name__ == "__main__":
    main()
