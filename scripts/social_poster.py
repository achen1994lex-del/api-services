#!/usr/bin/env python3
"""
社交媒体自动发帖工具
支持: Twitter, Telegram, Discord
"""

import json
import time
import urllib.request
import urllib.parse
import os

class SocialPoster:
    def __init__(self):
        self.config = {
            "twitter": {
                "bearer_token": "",
                "api_key": "",
                "api_secret": "",
            },
            "telegram": {
                "bot_token": "",
                "chat_id": "",
            },
            "discord": {
                "webhook_url": "",
            }
        }
    
    # ===== Telegram =====
    def post_telegram(self, message):
        """发 Telegram 消息"""
        if not self.config["telegram"]["bot_token"]:
            return {"ok": False, "error": "No bot token"}
        
        url = f"https://api.telegram.org/bot{self.config['telegram']['bot_token']}/sendMessage"
        data = {
            "chat_id": self.config["telegram"]["chat_id"],
            "text": message
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(data).encode(),
            headers={"Content-Type": "application/json"}
        )
        try:
            with urllib.request.urlopen(req) as response:
                return json.loads(response.read().decode())
        except Exception as e:
            return {"ok": False, "error": str(e)}
    
    # ===== Discord =====
    def post_discord(self, message, username="Bot"):
        """发 Discord 消息"""
        if not self.config["discord"]["webhook_url"]:
            return {"ok": False, "error": "No webhook URL"}
        
        data = {
            "content": message,
            "username": username
        }
        req = urllib.request.Request(
            self.config["discord"]["webhook_url"],
            data=json.dumps(data).encode(),
            headers={"Content-Type": "application/json"}
        )
        try:
            with urllib.request.urlopen(req, timeout=10) as response:
                return {"ok": response.status == 204}
        except Exception as e:
            return {"ok": False, "error": str(e)}
    
    # ===== Twitter =====
    def post_twitter(self, message):
        """发 Twitter (需要 OAuth)"""
        return {"ok": False, "error": "Twitter API 需要 OAuth 认证"}

def main():
    print("=" * 50)
    print("社交媒体自动发帖工具 v1.0")
    print("=" * 50)
    print()
    print("支持平台:")
    print("  - Telegram")
    print("  - Discord")
    print("  - Twitter (需 API)")
    print()
    print("使用方法:")
    poster = SocialPoster()
    # poster.config["telegram"]["bot_token"] = "YOUR_TOKEN"
    # poster.post_telegram("Hello!")

if __name__ == "__main__":
    main()
