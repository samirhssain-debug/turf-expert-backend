from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import os
from supabase import create_client, Client
import re

app = Flask(__name__)
CORS(app)

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

HEADERS = {'User-Agent': 'Mozilla/5.0'}

@app.route('/api/programme/<country>')
def get_programme(country):
    date = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
    stored = supabase.table('programmes').select("*").eq('country', country).eq('date', date).execute()
    if stored.data: return jsonify({"races": stored.data[0]['data'], "source": "ذاكرة"})
    return jsonify({"races": [], "msg": "مازال ما تحطش"})

@app.route('/api/race/<country>/<code>')
def get_race(country, code):
    return jsonify({"error": "جرب R1C8"})

@app.route('/api/chat', methods=['POST'])
def chat():
    q = request.json['question']
    return jsonify({"answer": f"سولتيني على: {q}"})

if __name__ == '__main__':
    app.run()
