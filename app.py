from flask import Flask, jsonify, Response
app = Flask(__name__)

@app.route('/manifest.json')
def manifest():
    return jsonify({
        "name": "ECU VAULT",
        "short_name": "ECU VAULT",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0f0f1a",
        "theme_color": "#6d28d9",
        "icons": [{"src": "https://i.ibb.co/mCmm2sVv/IMG-20261211-WA6724.jpg", "sizes": "512x512", "type": "image/jpeg"}]
    })

@app.route('/')
def home():
    return open('index.html', encoding='utf-8').read() if False else """<html dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>ECU VAULT</title><link rel="manifest" href="/manifest.json"></head><body style="font-family:sans-serif;background:#0f0f1a;color:white;text-align:center;padding:40px 15px;"><img src="https://i.ibb.co/mCmm2sVv/IMG-20261211-WA6724.jpg" style="width:140px;height:140px;border-radius:50%;border:4px solid white;"><h1>ECU VAULT</h1><p>الموقع شغال - جاري تحميل النسخة الكاملة...</p><a href="https://t.me/+249963395439" style="background:#0088cc;color:white;padding:14px 25px;border-radius:25px;text-decoration:none;display:inline-block;margin-top:20px;">اطلب في التلغرام</a></body></html>"""

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
