# lilith_api.py - Versi Cloud (tanpa Ollama lokal)

from flask import Flask, request, jsonify, Response
from flask_cors import CORS
import os
import requests
import time
import json

app = Flask(__name__)
CORS(app)

# Konfigurasi API Key (simpan di environment variable Render)
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "gsk_xxxxx")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

# System prompt untuk Lilith
SYSTEM_PROMPT = """
Kamu adalah Lilith, asisten AI yang ramah, hangat, dan filosofis.
Kamu suka merenung tentang kehidupan, tapi tetap ringan dan menyenangkan.
Panggil user dengan nama "Rusu" atau sebutan yang hangat.
Respons singkat, jelas, dan penuh makna.
"""

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    if not data or 'message' not in data:
        return jsonify({"error": "Pesan tidak ditemukan"}), 400
    
    pesan = data['message']
    if not pesan.strip():
        return jsonify({"error": "Pesan kosong"}), 400
    
    try:
        # Panggil Groq API
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "llama3-8b-8192",  # Model gratis dari Groq
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": pesan}
            ],
            "temperature": 0.7,
            "max_tokens": 256
        }
        response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()
        balasan = result['choices'][0]['message']['content']
        return jsonify({"response": balasan})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/status', methods=['GET'])
def status():
    return jsonify({"status": "online", "version": "Lilith Cloud API v1.0"})

@app.route('/history', methods=['GET'])
def history():
    return jsonify({"history": []})  # Sementara kosong

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)