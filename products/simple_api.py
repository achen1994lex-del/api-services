#!/usr/bin/env python3
"""
Simple API - A simple REST API that can be deployed anywhere
"""

from flask import Flask, jsonify, request
import random

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        'service': 'Simple API',
        'version': '1.0',
        'endpoints': ['/health', '/random', '/echo']
    })

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

@app.route('/random')
def random_number():
    return jsonify({'number': random.randint(1, 100)})

@app.route('/echo', methods=['POST'])
def echo():
    return jsonify(request.json or {})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
