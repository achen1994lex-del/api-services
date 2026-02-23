#!/usr/bin/env python3
"""
网站内容抓取工具
功能: 批量抓取网页，导出 JSON/CSV
"""

import urllib.request
import urllib.parse
import json
import time
import ssl
import re
from datetime import datetime

class WebScraper:
    def __init__(self, user_agent="Mozilla/5.0"):
        self.user_agent = user_agent
        self.headers = {"User-Agent": user_agent}
    
    def fetch(self, url, timeout=30):
        """获取网页内容"""
        try:
            # 忽略 SSL 证书
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            
            req = urllib.request.Request(url, headers=self.headers)
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as response:
                return response.read().decode("utf-8", errors="ignore")
        except Exception as e:
            print(f"抓取失败: {e}")
            return None
    
    def extract_emails(self, text):
        """提取邮箱"""
        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return list(set(re.findall(pattern, text)))
    
    def extract_phones(self, text):
        """提取电话"""
        patterns = [
            r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b',
            r'\b\+\d{1,3}[-.\s]?\d{2,4}[-.\s]?\d{2,4}[-.\s]?\d{2,4}\b',
        ]
        phones = []
        for p in patterns:
            phones.extend(re.findall(p, text))
        return list(set(phones))
    
    def extract_links(self, text, base_url=""):
        """提取链接"""
        pattern = r'href=["\']([^"\']+)["\']'
        links = re.findall(pattern, text)
        if base_url:
            from urllib.parse import urljoin
            links = [urljoin(base_url, l) for l in links]
        return links
    
    def extract_text(self, html, selector=""):
        """提取文本 (简单版)"""
        # 移除脚本和样式
        text = re.sub(r'<script[^>]*>.*?</script>', '', html, flags=re.DOTALL)
        text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL)
        # 移除 HTML 标签
        text = re.sub(r'<[^>]+>', ' ', text)
        # 清理空白
        text = re.sub(r'\s+', ' ', text).strip()
        return text

def main():
    print("=" * 50)
    print("网站内容抓取工具 v1.0")
    print("=" * 50)
    print()
    print("使用示例:")
    print("  scraper = WebScraper()")
    print("  html = scraper.fetch('https://example.com')")
    print("  emails = scraper.extract_emails(html)")
    print("  phones = scraper.extract_phones(html)")
    print()
    
    # 示例
    scraper = WebScraper()
    test_url = "https://example.com"
    print(f"测试抓取: {test_url}")
    html = scraper.fetch(test_url)
    if html:
        text = scraper.extract_text(html)
        print(f"标题/前200字符: {text[:200]}...")

if __name__ == "__main__":
    main()
