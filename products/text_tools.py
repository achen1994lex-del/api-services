#!/usr/bin/env python3
"""
Text Processing Tools
"""

import re
import json

def extract_emails(text):
    return re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', text)

def extract_phones(text):
    return re.findall(r'\d{3}[-.\s]?\d{3}[-.\s]?\d{4}', text)

def extract_urls(text):
    return re.findall(r'https?://[^\s]+', text)

def word_count(text):
    return len(text.split())

def char_count(text):
    return len(text)

if __name__ == '__main__':
    print("Text Tools: extract_emails, extract_phones, extract_urls, word_count, char_count")
