#!/usr/bin/env python3
"""
Email Scraper Tool
Extract emails from text or files
"""

import re
import sys

def extract_emails(text):
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return list(set(re.findall(pattern, text)))

def main():
    if len(sys.argv) < 2:
        print("Usage: python email-scraper.py <file_or_text>")
        return
    
    text = sys.argv[1]
    emails = extract_emails(text)
    
    if emails:
        print(f"Found {len(emails)} emails:")
        for email in emails:
            print(email)
    else:
        print("No emails found")

if __name__ == "__main__":
    main()
