#!/usr/bin/env python3
"""
URL Status Checker
Check if URLs are alive
"""

import urllib.request
import sys

def check_url(url):
    try:
        req = urllib.request.Request(url, method='HEAD')
        with urllib.request.urlopen(req, timeout=10) as response:
            return response.status
    except Exception as e:
        return str(e)

def main():
    if len(sys.argv) < 2:
        print("Usage: python url-checker.py <url>")
        return
    
    url = sys.argv[1]
    status = check_url(url)
    print(f"{url}: {status}")

if __name__ == "__main__":
    main()
