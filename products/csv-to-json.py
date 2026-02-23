#!/usr/bin/env python3
"""
CSV to JSON Converter
Simple CSV to JSON conversion
"""

import csv
import json
import sys

def csv_to_json(csv_file):
    result = []
    with open(csv_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            result.append(row)
    return json.dumps(result, indent=2)

def main():
    if len(sys.argv) < 2:
        print("Usage: python csv-to-json.py <file.csv>")
        return
    
    print(csv_to_json(sys.argv[1]))

if __name__ == "__main__":
    main()
