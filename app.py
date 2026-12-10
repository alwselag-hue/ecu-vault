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
    .header h1{margin:0;font-size:38px}
    .badge{background:white;color:#6d28d9;padding:8px 16px;border-radius:20px;display:inline-block;font-weight:bold;margin:5px}
    .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:15px;padding:20px;max-width:1100px;margin:auto}
    .grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;padding:20px;max-width:1100px;margin:auto}
    .card{background:linear-gradient(145deg,#1e1e30,#2a2a45);border-radius:20px;padding:20px;text-align:center;border:1px solid #333}
    .brand{background:white;color:#111;border-radius:20px;padding:18px;text-align:center}
    .brand h3{margin:5px 0}
    .icon{font-size:45px;background:#6d28d9;width:75px;height:75px;border-radius:50%;display:flex;align-items:center;justify-content:center;margin:auto}
    .price{color:#facc15;font-weight:bold;font-size:19px}
    .btn{background:linear-gradient(90deg,#0088cc,#00c6ff);color:white;padding:10px 20px;border-radius:25px;text-decoration:none;display:inline-block;margin-top:10px;font-weight:bold}
    .btn2{background:#111;color:white;padding:8px 16px;border-radius:20px;text-decoration:none;display:inline-block;margin-top:8px;font-size:14px}
    .pay{background:linear-gradient(135deg,#111827,#1f2937);max-width:650px;margin:20px auto;padding:25px;border-radius:25px;text-align:center;border:2px dashed #facc15}
    .addr{background:#000;padding:14px;border-radius:12px;word-break:break-all;font-weight:bold;color:#4ade80}
    .float{position:fixed;bottom:20px;left:20px;background:#0088cc;color:white;width:65px;height:65px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px;text-decoration:none;z-index:999}
    </style></head>
    <body>
    <div class="header"><div style="font-size:60px;">💻🔧⚡</div><h1>ECU VAULT</h1><p>متجر ملفات سوفتوير ECU فقط</p><span class="badge">🔥 خصم 20% على جميع الملفات</span><br><span class="badge">✅ ملفات مجربة + دعم فني</span></div>
    <h2 style="text-align:center;">🚗 اختار ماركة عربيتك</h2>
    <div class="grid">
    <div class="brand"><div style="font-size:40px;">🚙</div><h3>تويوتا Toyota</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لعربية%20تويوتا">اطلب لعربية تويوتا</a></div>
    <div class="brand"><div style="font-size:40px;">🚗</div><h3>هيونداي Hyundai</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لعربية%20هيونداي">اطلب لعربية هيونداي</a></div>
    <div class="brand"><div style="font-size:40px;">🚘</div><h3>كيا Kia</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لعربية%20كيا">اطلب لعربية كيا</a></div>
    <div class="brand"><div style="font-size:40px;">🛻</div><h3>نيسان Nissan</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لعربية%20نيسان">اطلب لعربية نيسان</a></div>
    <div class="brand"><div style="font-size:40px;">🚐</div><h3>ميتسوبيشي Mitsubishi</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لعربية%20ميتسوبيشي">اطلب لعربية ميتسوبيشي</a></div>
    <div class="brand"><div style="font-size:40px;">🏎️</div><h3>مرسيدس Mercedes</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لعربية%20مرسيدس">اطلب لعربية مرسيدس</a></div>
    <div class="brand"><div style="font-size:40px;">🚓</div><h3>بي ام BMW</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لعربية%20BMW">اطلب لعربية BMW</a></div>
    <div class="brand"><div style="font-size:40px;">🚕</div><h3>هوندا Honda</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لعربية%20هوندا">اطلب لعربية هوندا</a></div>
    <div class="brand"><div style="font-size:40px;">🚛</div><h3>ايسوزو Isuzu</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لعربية%20ايسوزو">اطلب لعربية ايسوزو</a></div>
    <div class="brand"><div style="font-size:40px;">🚜</div><h3>شاحنات / دفارات</h3><a class="btn2" href="https://t.me/+249963395439?text=عايز%20ملف%20لشاحنة">اطلب لشاحنة</a></div>
    </div>
    <h2 style="text-align:center;">🔧 كل تعديلات الملفات</h2>
    <div class="grid2">
    <div class="card"><div class="icon">🔓</div><h3>ايمو اوف Immo Off</h3><p>الغاء نظام الحماية</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20ايمو%20اوف">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">💨</div><h3>DPF Off</h3><p>الغاء فلتر الديزل</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20DPF%20Off">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">♻️</div><h3>EGR Off</h3><p>الغاء صمام EGR</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20EGR%20Off">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">🧪</div><h3>AdBlue Off</h3><p>الغاء نظام اليوريا</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20AdBlue%20Off">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">🛠️</div><h3>DTC Off</h3><p>مسح اكواد الاعطال</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20DTC%20Off">اطلب تلغرام ✈️</a></div>
    <div class="card"><div class="icon">📈</div><h3>Stage 1</h3><p>زيادة القوة والعزم</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20Stage%201">اطلب تلغرام ✈️</a></div>
    </div>
    <div class="pay"><h2>💳 طريقة الدفع</h2><p><b>السعر: 20 دولار لاي ملف</b></p><p>ادفع USDT - شبكة TRC20</p><p class="addr">TBuH4Sga3ssPMD5BFyUU6bfWLEQHFs48Yy</p><p>1. انسخ العنوان وادفع 20 USDT<br>2. رسل صورة الدفع في التلغرام<br>3. بنرسل ليك الملف طوالي</p><a class="btn" href="https://t.me/+249963395439?text=دفعت%2020%20USDT%20وعايز%20الملف">ارسل الاشعار تلغرام ✈️</a></div>
    <a class="float" href="https://t.me/+249963395439">✈️</a>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
