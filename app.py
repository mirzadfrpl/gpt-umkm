# app.py (versi final dengan Google Gemini)

import os
import google.generativeai as genai
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Mengaktifkan CORS

# Konfigurasi API Key Gemini Anda
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

# Inisialisasi model Gemini
# Kode baru yang sudah diperbaiki
model = genai.GenerativeModel('gemini-1.5-flash-latest')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate-caption', methods=['POST'])
def generate_caption():
    try:
        data = request.json
        
        # Membuat prompt yang terstruktur
        prompt = f"""
        Anda adalah seorang copywriter ahli untuk media sosial di Indonesia. 
        Buat 3 opsi caption untuk platform {data.get('platform')} dengan gaya bahasa {data.get('gaya_bahasa')}.

        Nama Produk: {data.get('nama_produk')}
        Deskripsi: {data.get('deskripsi')}

        Setiap caption harus menarik, singkat, dan diakhiri dengan ajakan untuk membeli (call-to-action). 
        Sertakan juga 5 hashtag yang relevan dan populer di akhir setiap caption.
        Format respons sebagai teks biasa yang mudah dibaca dengan nomor.
        """
        
        # Mengirim prompt ke Gemini
        response = model.generate_content(prompt)
        
        # Mengembalikan hasil sebagai JSON ke frontend
        return jsonify({
            'success': True,
            'captions': response.text
        })
    except Exception as e:
        # Penanganan jika terjadi error
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True)