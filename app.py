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
    .header h1{margin:0;font-size:28px}
    .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:20px;padding:20px;max-width:1000px;margin:auto}
    .card{background:white;border-radius:15px;padding:20px;text-align:center;box-shadow:0 2px 10px rgba(0,0,0,0.1)}
    .card h3{margin:10px 0}
    .price{color:#7c3aed;font-weight:bold}
    .btn{background:#25D366;color:white;padding:10px 20px;border-radius:10px;text-decoration:none;display:inline-block;margin-top:10px}
    .float{position:fixed;bottom:20px;left:20px;background:#25D366;color:white;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:30px;text-decoration:none;z-index:999;box-shadow:0 4px 15px rgba(0,0,0,0.4)}
    </style></head>
    <body>
    <div class="header">
    <h1>ECU VAULT</h1>
    <p>متجر ملفات سوفتوير ECU فقط</p>
    <p>🔥 خصم 20% على جميع ملفات السوفتوير</p>
    <p>📁 ملفات مجربة + دعم فني</p>
    </div>
    <h2 style="text-align:center;">🔧 كل تعديلات الملفات</h2>
    <div class="grid">
    <div class="card"><h3>📁 إيمو أوف Immo Off</h3><p>إلغاء نظام الحماية</p><p class="price">السعر في الواتساب</p><a class="btn" href="https://wa.me/249963395439?text=عايز%20ملف%20ايمو%20اوف">اطلب واتساب 💬</a></div>
    <div class="card"><h3>📁 DPF Off</h3><p>إلغاء فلتر الديزل</p><p class="price">السعر في الواتساب</p><a class="btn" href="https://wa.me/249963395439?text=عايز%20ملف%20DPF%20Off">اطلب واتساب 💬</a></div>
    <div class="card"><h3>📁 EGR Off</h3><p>إلغاء صمام EGR</p><p class="price">السعر في الواتساب</p><a class="btn" href="https://wa.me/249963395439?text=عايز%20ملف%20EGR%20Off">اطلب واتساب 💬</a></div>
    <div class="card"><h3>📁 AdBlue Off</h3><p>إلغاء نظام اليوريا</p><p class="price">السعر في الواتساب</p><a class="btn" href="https://wa.me/249963395439?text=عايز%20ملف%20AdBlue%20Off">اطلب واتساب 💬</a></div>
    <div class="card"><h3>📁 DTC Off</h3><p>مسح أكواد الأعطال</p><p class="price">السعر في الواتساب</p><a class="btn" href="https://wa.me/249963395439?text=عايز%20ملف%20DTC%20Off">اطلب واتساب 💬</a></div>
    <div class="card"><h3>📁 Lambda Off</h3><p>إلغاء حساس الشكمان</p><p class="price">السعر في الواتساب</p><a class="btn" href="https://wa.me/249963395439?text=عايز%20ملف%20Lambda%20Off">اطلب واتساب 💬</a></div>
    <div class="card"><h3>📁 Stage 1</h3><p>زيادة القوة والعزم</p><p class="price">السعر في الواتساب</p><a class="btn" href="https://wa.me/249963395439?text=عايز%20ملف%20Stage%201">اطلب واتساب 💬</a></div>
    <div class="card"><h3>📁 سوفتوير أصلي</h3><p>إرجاع الملف الأصلي</p><p class="price">السعر في الواتساب</p><a class="btn" href="https://wa.me/249963395439?text=عايز%20ملف%20سوفتوير%20اصلي">اطلب واتساب 💬</a></div>
    <div class="card"><h3>📁 Speed Limit Off</h3><p>إلغاء محدد السرعة</p><p class="price">السعر في الواتساب</p><a class="btn" href="https://wa.me/249963395439?text=عايز%20ملف%20Speed%20Limit%20Off">اطلب واتساب 💬</a></div>
    </div>
    <p style="text-align:center;color:#666;padding:20px;">عايز ملف تاني؟ راسلنا واتساب ونوفره ليك</p>
    <a class="float" href="https://wa.me/249963395439">💬</a>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
    """

**4.** Commit -> Render Manual Deploy -> استنى Live

هسه الموقع حيكون **ملفات بس**، مافي أي كمبيوترات ولا قطع غيار.

عملتو؟
