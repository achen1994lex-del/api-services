#!/usr/bin/env python3
"""
加密货币价格监控机器人
功能: 监控价格，微信/Telegram 推送
"""

import json
import time
import urllib.request
import os

# 配置
CONFIG = {
    "coins": ["BTC", "ETH", "USDT", "BNB", "SOL"],
    "currency": "USD",
    "threshold_alert": {
        "BTC": {"up": 70000, "down": 60000},
        "ETH": {"up": 4000, "down": 3000},
    },
    "check_interval": 300,  # 秒
    "telegram_bot_token": "",
    "telegram_chat_id": "",
}

def get_price(coin):
    """获取币价"""
    try:
        url = f"https://api.coinbase.com/v2/prices/{coin}-{CONFIG['currency']}/spot"
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode())
            return float(data["data"]["amount"])
    except Exception as e:
        print(f"获取 {coin} 价格失败: {e}")
        return None

def check_alerts(prices):
    """检查价格警报"""
    alerts = []
    for coin, price in prices.items():
        if coin in CONFIG["threshold_alert"]:
            thresholds = CONFIG["threshold_alert"][coin]
            if price >= thresholds.get("up", float('inf")):
                alerts.append(f"🔺 {coin} 突破 ${price:.2f} (上限 ${thresholds['up']})")
            if price <= thresholds.get("down", 0):
                alerts.append(f"🔻 {coin} 跌破 ${price:.2f} (下限 ${thresholds['down']})")
    return alerts

def send_telegram(message):
    """发送 Telegram 消息"""
    if not CONFIG["telegram_bot_token"]:
        return
    url = f"https://api.telegram.org/bot{CONFIG['telegram_bot_token']}/sendMessage"
    data = {"chat_id": CONFIG["telegram_chat_id"], "text": message}
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode(),
        headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(req):
            pass
    except:
        pass

def main():
    print("=" * 50)
    print("加密货币价格监控机器人 v1.0")
    print("=" * 50)
    print()
    print("监控币种:", ", ".join(CONFIG["coins"]))
    print(f"检查间隔: {CONFIG['check_interval']}秒")
    print()
    
    while True:
        print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 获取价格...")
        
        prices = {}
        for coin in CONFIG["coins"]:
            price = get_price(coin)
            if price:
                prices[coin] = price
                print(f"  {coin}: ${price:,.2f}")
        
        alerts = check_alerts(prices)
        if alerts:
            print("\n⚠️ 价格警报:")
            for alert in alerts:
                print(f"  {alert}")
            send_telegram("\n".join(alerts))
        
        time.sleep(CONFIG["check_interval"])

if __name__ == "__main__":
    main()
