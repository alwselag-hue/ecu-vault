from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html dir="rtl" lang="ar">
    <head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>ECU VAULT - ملفات سوفتوير</title>
    <style>
    *{box-sizing:border-box}
    body{font-family:sans-serif;background:#0f0f1a;margin:0;color:white}
    .header{background:linear-gradient(135deg,#6d28d9,#db2777,#f97316);padding:35px 20px;text-align:center;border-bottom-left-radius:40px;border-bottom-right-radius:40px}
    .header h1{margin:0;font-size:38px;letter-spacing:2px}
    .header p{font-size:16px;opacity:0.95}
    .badge{background:white;color:#6d28d9;padding:8px 16px;border-radius:20px;display:inline-block;font-weight:bold;margin:5px}
    .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;padding:20px;max-width:1100px;margin:auto}
    .card{background:linear-gradient(145deg,#1e1e30,#2a2a45);border-radius:20px;padding:22px;text-align:center;box-shadow:0 8px 25px rgba(0,0,0,0.4);border:1px solid #333}
    .icon{font-size:50px;background:#6d28d9;width:80px;height:80px;border-radius:50%;display:flex;align-items:center;justify-content:center;margin:auto}
    .card h3{margin:12px 0 5px;font-size:20px}
    .price{color:#facc15;font-weight:bold;font-size:20px;margin:10px 0}
    .btn{background:linear-gradient(90deg,#0088cc,#00c6ff);color:white;padding:12px 22px;border-radius:25px;text-decoration:none;display:inline-block;margin-top:10px;font-weight:bold}
    .pay{background:linear-gradient(135deg,#111827,#1f2937);max-width:650px;margin:20px auto;padding:25px;border-radius:25px;text-align:center;border:2px dashed #facc15}
    .addr{background:#000;padding:14px;border-radius:12px;word-break:break-all;font-weight:bold;color:#4ade80;border:1px solid #333}
    .float{position:fixed;bottom:20px;left:20px;background:#0088cc;color:white;width:65px;height:65px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px;text-decoration:none;z-index:999;box-shadow:0 5px 20px rgba(0,136,204,0.6)}
    .feat{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;padding:0 20px}
    .feat span{background:#1e1e30;padding:10px 15px;border-radius:20px;border:1px solid #333}
    </style></head>
    <body>
    <div class="header"><div style="font-size:60px;">💻🔧⚡</div><h1>ECU VAULT</h1><p>متجر ملفات سوفتوير ECU فقط</p><span class="badge">🔥 خصم 20% على جميع الملفات</span><br><span class="badge">✅ ملفات مجربة + دعم فني</span></div>
    <div class="feat" style="margin-top:20px;"><span>⚡ تسليم سريع</span><span>📁 ملفات أصلية</span><span>💳 دفع USDT</span><span>✈️ دعم تلغرام</span></div>
    <h2 style="text-align:center;font-size:26px;">🔧 كل تعديلات الملفات</h2>
    <div class="grid">
    <div class="card"><div class="icon">🔓</div><h3>ايمو اوف Immo Off</h3><p>الغاء نظام الحماية</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20ايمو%20اوف">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">💨</div><h3>DPF Off</h3><p>الغاء فلتر الديزل</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20DPF%20Off">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">♻️</div><h3>EGR Off</h3><p>الغاء صمام EGR</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20EGR%20Off">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">🧪</div><h3>AdBlue Off</h3><p>الغاء نظام اليوريا</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20AdBlue%20Off">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">🛠️</div><h3>DTC Off</h3><p>مسح اكواد الاعطال</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20DTC%20Off">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">📈</div><h3>Stage 1</h3><p>زيادة القوة والعزم</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20Stage%201">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">🚀</div><h3>Speed Limit Off</h3><p>الغاء محدد السرعة</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20Speed%20Limit%20Off">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">📁</div><h3>سوفتوير اصلي</h3><p>ارجاع الملف الاصلي</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20سوفتوير%20اصلي">اطلب تلغرام ✈️</a></div>
    </div>
    <div class="pay"><h2>💳 طريقة الدفع</h2><p style="font-size:20px;"><b>السعر: 20 دولار لاي ملف</b></p><p>ادفع USDT - شبكة TRC20</p><p class="addr">TBuH4Sga3ssPMD5BFyUU6bfWLEQHFs48Yy</p><p>1️⃣ انسخ العنوان وادفع 20 USDT<br>2️⃣ رسل صورة الدفع في التلغرام<br>3️⃣ بنرسل ليك الملف طوالي</p><a class="btn" href="https://t.me/+249963395439?text=دفعت%2020%20USDT%20وعايز%20الملف">ارسل الاشعار تلغرام ✈️</a></div>
    <p style="text-align:center;opacity:0.6;padding:20px;">ECU VAULT - ملفات سوفتوير احترافية © 2026</p>
    <a class="float" href="https://t.me/+249963395439">✈️</a>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
