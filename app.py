from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html dir="rtl" lang="ar">
    <head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>ECU VAULT - ملفات سوفتوير</title>
    <style>
    body{font-family:sans-serif;background:#0f0f1a;margin:0;color:white}
    .header{background:linear-gradient(135deg,#6d28d9,#db2777,#f97316);padding:30px 20px;text-align:center;border-bottom-left-radius:40px;border-bottom-right-radius:40px}
    .header h1{margin:0;font-size:36px}
    .badge{background:white;color:#6d28d9;padding:8px 16px;border-radius:20px;display:inline-block;font-weight:bold;margin:5px}
    .box{background:#1e1e30;max-width:650px;margin:20px auto;padding:25px;border-radius:25px;border:1px solid #333}
    .box label{display:block;margin:12px 0 5px;font-weight:bold}
    .box select,.box input{width:100%;padding:13px;border-radius:12px;border:1px solid #444;background:#111;color:white;font-size:16px}
    .btn{background:linear-gradient(90deg,#0088cc,#00c6ff);color:white;padding:14px 22px;border-radius:25px;text-decoration:none;display:inline-block;margin-top:15px;font-weight:bold;border:none;width:100%;font-size:18px;cursor:pointer}
    .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;padding:20px;max-width:1100px;margin:auto}
    .card{background:linear-gradient(145deg,#1e1e30,#2a2a45);border-radius:20px;padding:20px;text-align:center;border:1px solid #333}
    .price{color:#facc15;font-weight:bold;font-size:19px}
    .pay{background:linear-gradient(135deg,#111827,#1f2937);max-width:650px;margin:20px auto;padding:25px;border-radius:25px;text-align:center;border:2px dashed #facc15}
    .addr{background:#000;padding:14px;border-radius:12px;word-break:break-all;font-weight:bold;color:#4ade80}
    .float{position:fixed;bottom:20px;left:20px;background:#0088cc;color:white;width:65px;height:65px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px;text-decoration:none;z-index:999}
    </style></head>
    <body>
    <div class="header"><div style="font-size:55px;">💻🔧⚡</div><h1>ECU VAULT</h1><p>متجر ملفات سوفتوير ECU فقط</p><span class="badge">🔥 خصم 20% على جميع الملفات</span></div>

    <div class="box">
    <h2 style="text-align:center;margin:0;">📋 اطلب ملفك - املأ بيانات عربيتك</h2>
    <p style="text-align:center;opacity:0.8;">جاوب على الاسئلة دي عشان نجهز ليك الملف الصح</p>
    <label>1. ماركة العربية 🚗</label>
    <select id="brand"><option>تويوتا Toyota</option><option>هيونداي Hyundai</option><option>كيا Kia</option><option>نيسان Nissan</option><option>ميتسوبيشي Mitsubishi</option><option>مرسيدس Mercedes</option><option>BMW</option><option>هوندا Honda</option><option>ايسوزو Isuzu</option><option>BYD</option><option>جيلي Geely</option><option>فولكس واجن Volkswagen</option><option>شاحنة / دفار</option><option>ماركة اخرى</option></select>
    <label>2. موديل العربية؟ مثال: كورولا، النترا، بوكس، دفار</label>
    <input id="model" placeholder="اكتب الموديل هنا... مثال: كورولا 2018">
    <label>3. سنة الصنع؟</label>
    <select id="year"><option>2024</option><option>2023</option><option>2022</option><option>2021</option><option>2020</option><option>2019</option><option>2018</option><option>2017</option><option>2016</option><option>2015</option><option>2014</option><option>2013</option><option>2012</option><option>2011</option><option>2010</option><option>اقدم من 2010</option></select>
    <label>4. نوع الوقود؟</label>
    <select id="fuel"><option>بنزين</option><option>ديزل / جاز</option><option>هايبرد</option></select>
    <label>5. نوع الملف العايزو؟ 📁</label>
    <select id="file"><option>ايمو اوف Immo Off</option><option>DPF Off</option><option>EGR Off</option><option>AdBlue Off</option><option>DTC Off</option><option>Lambda Off</option><option>Stage 1</option><option>Speed Limit Off</option><option>سوفتوير اصلي</option><option>ملف تاني - حاكتبو تحت</option></select>
    <label>6. رقم الكمبيوتر ECU / رقم القطعة؟ لو عندك اكتبو، لو ما عندك خليهو فاضي</label>
    <input id="ecu" placeholder="مثال: 028101xxxx او صور الاستيكر">
    <label>7. مشكلة العربية شنو؟ او عايز الملف ليه؟</label>
    <input id="problem" placeholder="مثال: العربية ما بتدور، لمبة الجيك مولعة...">
    <button class="btn" onclick="goTelegram()">ارسل الطلب للتلغرام ✈️</button>
    <p style="text-align:center;opacity:0.7;font-size:13px;">بالضغط على الزر، حيتم تحويلك للتلغرام وكل بياناتك مكتوبة جاهزة</p>
    </div>

    <h2 style="text-align:center;">🔧 كل تعديلات الملفات - 20 دولار لاي ملف</h2>
    <div class="grid">
    <div class="card"><div style="font-size:45px;">🔓</div><h3>ايمو اوف Immo Off</h3><p>الغاء نظام الحماية</p><p class="price">20 دولار - USDT</p></div>
    <div class="card"><div style="font-size:45px;">💨</div><h3>DPF Off</h3><p>الغاء فلتر الديزل</p><p class="price">20 دولار - USDT</p></div>
    <div class="card"><div style="font-size:45px;">♻️</div><h3>EGR Off</h3><p>الغاء صمام EGR</p><p class="price">20 دولار - USDT</p></div>
    <div class="card"><div style="font-size:45px;">🧪</div><h3>AdBlue Off</h3><p>الغاء نظام اليوريا</p><p class="price">20 دولار - USDT</p></div>
    <div class="card"><div style="font-size:45px;">🛠️</div><h3>DTC Off</h3><p>مسح اكواد الاعطال</p><p class="price">20 دولار - USDT</p></div>
    <div class="card"><div style="font-size:45px;">📈</div><h3>Stage 1</h3><p>زيادة القوة والعزم</p><p class="price">20 دولار - USDT</p></div>
    </div>

    <div class="pay"><h2>💳 طريقة الدفع</h2><p><b>السعر: 20 دولار لاي ملف</b></p><p>ادفع USDT - شبكة TRC20</p><p class="addr">TBuH4Sga3ssPMD5BFyUU6bfWLEQHFs48Yy</p><p>1. انسخ العنوان وادفع 20 USDT<br>2. رسل صورة الدفع في التلغرام<br>3. بنرسل ليك الملف طوالي</p></div>
    <a class="float" href="https://t.me/+249963395439">✈️</a>
    <script>
    function goTelegram(){
      var brand=document.getElementById('brand').value;
      var model=document.getElementById('model').value;
      var year=document.getElementById('year').value;
      var fuel=document.getElementById('fuel').value;
      var file=document.getElementById('file').value;
      var ecu=document.getElementById('ecu').value;
      var problem=document.getElementById('problem').value;
      if(!model){alert('اكتب موديل العربية اول');return;}
      var msg = 'طلب ملف جديد%0A%0A' + 'ماركة العربية: ' + brand + '%0A' + 'الموديل: ' + model + '%0A' + 'السنة: ' + year + '%0A' + 'الوقود: ' + fuel + '%0A' + 'نوع الملف: ' + file + '%0A' + 'رقم ECU: ' + ecu + '%0A' + 'المشكلة: ' + problem;
      window.open('https://t.me/+249963395439?text=' + msg, '_blank');
    }
    </script>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
