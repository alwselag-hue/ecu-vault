from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html dir="rtl" lang="ar">
    <head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>ECU VAULT - ملفات سوفتوير</title>
    <style>
    body{font-family:sans-serif;background:#f3f0ff;margin:0}
    .header{background:#6d28d9;color:white;padding:25px;text-align:center}
    .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:20px;padding:20px;max-width:1000px;margin:auto}
    .card{background:white;border-radius:15px;padding:20px;text-align:center;box-shadow:0 2px 10px rgba(0,0,0,0.1)}
    .price{color:#7c3aed;font-weight:bold;font-size:18px}
    .btn{background:#0088cc;color:white;padding:10px 20px;border-radius:10px;text-decoration:none;display:inline-block;margin-top:10px}
    .pay{background:white;max-width:600px;margin:20px auto;padding:20px;border-radius:15px;text-align:center;box-shadow:0 2px 10px rgba(0,0,0,0.1)}
    .addr{background:#f3f0ff;padding:12px;border-radius:10px;word-break:break-all;font-weight:bold}
    .float{position:fixed;bottom:20px;left:20px;background:#0088cc;color:white;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:30px;text-decoration:none;z-index:999}
    </style></head>
    <body>
    <div class="header"><h1>ECU VAULT</h1><p>متجر ملفات سوفتوير ECU فقط</p><p>خصم 20% على جميع ملفات السوفتوير</p></div>
    <h2 style="text-align:center;">كل تعديلات الملفات</h2>
    <div class="grid">
    <div class="card"><h3>ايمو اوف Immo Off</h3><p>الغاء نظام الحماية</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20ايمو%20اوف">اطلب تلغرام</a></div>
    <div class="card"><h3>DPF Off</h3><p>الغاء فلتر الديزل</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20DPF%20Off">اطلب تلغرام</a></div>
    <div class="card"><h3>EGR Off</h3><p>الغاء صمام EGR</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20EGR%20Off">اطلب تلغرام</a></div>
    <div class="card"><h3>AdBlue Off</h3><p>الغاء نظام اليوريا</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20AdBlue%20Off">اطلب تلغرام</a></div>
    <div class="card"><h3>DTC Off</h3><p>مسح اكواد الاعطال</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20DTC%20Off">اطلب تلغرام</a></div>
    <div class="card"><h3>Lambda Off</h3><p>الغاء حساس الشكمان</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20Lambda%20Off">اطلب تلغرام</a></div>
    <div class="card"><h3>Stage 1</h3><p>زيادة القوة والعزم</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20Stage%201">اطلب تلغرام</a></div>
    <div class="card"><h3>Speed Limit Off</h3><p>الغاء محدد السرعة</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20Speed%20Limit%20Off">اطلب تلغرام</a></div>
    <div class="card"><h3>سوفتوير اصلي</h3><p>ارجاع الملف الاصلي</p><p class="price">20 دولار - USDT</p><a class="btn" href="https://t.me/+249963395439?text=عايز%20ملف%20سوفتوير%20اصلي">اطلب تلغرام</a></div>
    </div>
    <div class="pay">
    <h2>طريقة الدفع</h2>
    <p><b>السعر: 20 دولار لاي ملف</b></p>
    <p>ادفع USDT - شبكة TRC20</p>
    <p class="addr">TBuH4Sga3ssPMD5BFyUU6bfWLEQHFs48Yy</p>
    <p>1. انسخ العنوان وادفع 20 USDT</p>
    <p>2. رسل صورة الدفع في التلغرام</p>
    <p>3. بنرسل ليك الملف طوالي</p>
    <a class="btn" href="https://t.me/+249963395439?text=دفعت%2020%20USDT%20وعايز%20الملف">ارسل الاشعار تلغرام</a>
    </div>
    <a class="float" href="https://t.me/+249963395439">✈️</a>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
