#!/usr/bin/env python3
"""
Automation Tools Bundle
A collection of useful automation scripts
"""

import os
import sys
import time
import json
import requests

class AutomationTools:
    """Collection of automation tools"""
    
    @staticmethod
    def email_extractor(text):
        """Extract emails from text"""
        import re
        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return list(set(re.findall(pattern, text)))
    
    @staticmethod
    def url_checker(url):
        """Check if URL is alive"""
        try:
            r = requests.head(url, timeout=5)
            return r.status_code
        except:
            return None
    
    @staticmethod
    def json_formatter(text):
        """Format JSON"""
        try:
            obj = json.loads(text)
            return json.dumps(obj, indent=2)
        except:
            return text
    
    @staticmethod
    def csv_to_json(filepath):
        """Convert CSV to JSON"""
        import csv
        result = []
        with open(filepath, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                result.append(row)
        return json.dumps(result, indent=2)

if __name__ == "__main__":
    print("Automation Tools Bundle v1.0")
    print("Functions: email_extractor, url_checker, json_formatter, csv_to_json")
