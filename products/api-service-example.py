#!/usr/bin/env python3
"""
Simple API Service Template
Can be deployed to render.com, Railway, etc.
"""

from flask import Flask, jsonify, request
import random

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({
        'service': 'API Service',
        'version': '1.0',
        'endpoints': ['/api/quote', '/api/weather']
    })

@app.route('/api/quote')
def quote():
    quotes = [
        "The best way to predict the future is to create it.",
        "Code is like humor. When you have to explain it, it's bad.",
        "First, solve the problem. Then, write the code.",
    ]
    return jsonify({'quote': random.choice(quotes), 'author': 'Unknown'})

@app.route('/api/weather')
def weather():
    return jsonify({
        'temp': random.randint(15, 30),
        'condition': random.choice(['sunny', 'cloudy', 'rainy']),
        'location': 'Los Angeles'
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
