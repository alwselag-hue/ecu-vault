from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html dir="rtl" lang="ar">
    <head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>ECU VAULT</title>
    <style>
    body{font-family:sans-serif;background:#0f0f1a;margin:0;color:white}
    .header{background:linear-gradient(135deg,#6d28d9,#db2777,#f97316);padding:30px 20px;text-align:center;border-bottom-left-radius:40px;border-bottom-right-radius:40px}
    .lang button{background:white;border:none;padding:8px 15px;border-radius:20px;margin:3px;font-weight:bold;cursor:pointer}
    .box{background:#1e1e30;max-width:650px;margin:20px auto;padding:25px;border-radius:25px;border:1px solid #333}
    .box label{display:block;margin:12px 0 5px;font-weight:bold}
    .box select,.box input{width:100%;padding:13px;border-radius:12px;border:1px solid #444;background:#111;color:white;font-size:16px}
    .btn{background:linear-gradient(90deg,#0088cc,#00c6ff);color:white;padding:14px 22px;border-radius:25px;display:block;margin-top:15px;font-weight:bold;border:none;width:100%;font-size:18px;cursor:pointer;text-align:center}
    .priceBox{background:#facc15;color:#111;padding:15px;border-radius:15px;text-align:center;font-weight:bold;font-size:22px;margin:15px 0}
    .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:15px;padding:20px;max-width:1100px;margin:auto}
    .card{background:#1e1e30;border-radius:20px;padding:20px;text-align:center;border:1px solid #333}
    .pay{background:#111827;max-width:650px;margin:20px auto;padding:25px;border-radius:25px;text-align:center;border:2px dashed #facc15}
    .addr{background:#000;padding:14px;border-radius:12px;word-break:break-all;font-weight:bold;color:#4ade80}
    .float{position:fixed;bottom:20px;left:20px;background:#0088cc;color:white;width:65px;height:65px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px;text-decoration:none}
    </style></head>
    <body>
    <div class="header">
    <div class="lang"><button onclick="setLang('ar')">🇸🇩 عربي</button><button onclick="setLang('en')">🇺🇸 English</button><button onclick="setLang('fr')">🇫🇷 Francais</button></div>
    <div style="font-size:55px;">💻🔧⚡</div><h1>ECU VAULT</h1><p>متجر ملفات سوفتوير ECU - السعر حسب نوع الكمبيوتر</p>
    </div>
    <div class="box">
    <h2 style="text-align:center;margin:0;">📋 اطلب ملفك</h2>
    <label>1. ماركة العربية</label>
    <select id="brand"><option>Hyundai - هيونداي</option><option>Kia - كيا</option><option>Toyota - تويوتا</option><option>Nissan - نيسان</option><option>Mitsubishi - ميتسوبيشي</option><option>Mercedes - مرسيدس</option><option>BMW</option><option>Honda - هوندا</option><option>Isuzu - ايسوزو</option><option>BYD</option><option>Geely - جيلي</option><option>Volkswagen</option><option>Truck - شاحنة</option></select>
    <label>2. موديل العربية</label>
    <input id="model" placeholder="مثال: النترا 2018 - Elantra">
    <label>3. سنة الصنع</label>
    <select id="year"><option>2024</option><option>2023</option><option>2022</option><option>2021</option><option>2020</option><option>2019</option><option>2018</option><option>2017</option><option>2016</option><option>2015</option><option>2014</option><option>2013</option><option>2012</option><option>2011</option><option>2010</option><option>اقدم</option></select>
    <label>4. نوع الكمبيوتر ECU - اختار نوعو 👇</label>
    <select id="ecuType" onchange="updatePrice()">
    <option value="40">SIM2K-241 / 242 - هيونداي / كيا - 40$</option>
    <option value="40">SIM2K-251 / 252 - هيونداي / كيا - 40$</option>
    <option value="40">SIM2K-260 / 261 - هيونداي / كيا - 40$</option>
    <option value="40">SIM2K-270 / D160 - هيونداي / كيا - 40$</option>
    <option value="35">Bosch EDC17 / MED17 - 35$</option>
    <option value="30">Bosch EDC16 / ME17.9 - 30$</option>
    <option value="30">Delphi DCM3.7 / DCM6.2 - 30$</option>
    <option value="25">Denso - تويوتا / نيسان - 25$</option>
    <option value="30">Continental SIMOS / SID - 30$</option>
    <option value="25">Mitsubishi - MELCO - 25$</option>
    <option value="40">Truck - شاحنات - Bosch / Cummins - 40$</option>
    <option value="20">ما عارف نوع الكمبيوتر - 20$ مبدئي</option>
    </select>
    <label>5. نوع الملف العايزو</label>
    <select id="file"><option>Immo Off - ايمو اوف</option><option>DPF Off</option><option>EGR Off</option><option>AdBlue Off</option><option>DTC Off</option><option>Lambda Off</option><option>Stage 1</option><option>Speed Limit Off</option><option>Original Software - سوفتوير اصلي</option></select>
    <label>6. رقم الكمبيوتر بالكامل / صورة الاستيكر</label>
    <input id="ecu" placeholder="مثال: SIM2K-251 - 39110-2Bxxx">
    <label>7. مشكلة العربية؟</label>
    <input id="problem" placeholder="العربية ما بتدور...">
    <div class="priceBox" id="priceBox">💰 السعر: 40 USDT</div>
    <button class="btn" onclick="goTelegram()">ارسل الطلب للتلغرام ✈️</button>
    </div>
    <h2 style="text-align:center;">💰 قائمة الاسعار حسب نوع الكمبيوتر</h2>
    <div class="grid">
    <div class="card" style="border:2px solid #facc15;"><h3>SIM2K - هيونداي / كيا</h3><p>241 / 242 / 251 / 260 / 270</p><p style="color:#facc15;font-weight:bold;font-size:24px;">40 USDT</p><p>ايمو اوف - DPF - EGR - DTC</p></div>
    <div class="card"><h3>Bosch EDC17 / MED17</h3><p>فولكس - مرسيدس - BMW</p><p style="color:#facc15;font-weight:bold;font-size:22px;">35 USDT</p><p>Boot / Tricore</p></div>
    <div class="card"><h3>Delphi DCM</h3><p>DCM3.7 / DCM6.2</p><p style="color:#facc15;font-weight:bold;font-size:22px;">30 USDT</p><p>رينو - نيسان - هيونداي ديزل</p></div>
    <div class="card"><h3>Denso</h3><p>تويوتا - نيسان - ميتسوبيشي</p><p style="color:#facc15;font-weight:bold;font-size:22px;">25 USDT</p><p>بنزين / ديزل</p></div>
    <div class="card"><h3>Continental SIMOS / SID</h3><p>فولكس - فورد</p><p style="color:#facc15;font-weight:bold;font-size:22px;">30 USDT</p><p>Boot Mode</p></div>
    <div class="card"><h3>شاحنات Truck</h3><p>Bosch / Cummins / Denso</p><p style="color:#facc15;font-weight:bold;font-size:22px;">40 USDT</p><p>AdBlue - DPF - Speed Limit</p></div>
    </div>
    <div class="pay"><h2>💳 طريقة الدفع</h2><p>ادفع حسب سعر كمبيوتر عربيتك - USDT TRC20</p><p class="addr">TBuH4Sga3ssPMD5BFyUU6bfWLEQHFs48Yy</p><p>1. انسخ العنوان وادفع - 2. رسل صورة الدفع في التلغرام - 3. بنرسل ليك الملف</p></div>
    <a class="float" href="https://t.me/+249963395439">✈️</a>
    <script>
    function updatePrice(){
      var p=document.getElementById('ecuType').value;
      document.getElementById('priceBox').innerText='💰 السعر: ' + p + ' USDT';
    }
    function setLang(l){
      if(l=='ar') document.body.dir='rtl';
      if(l=='en'||l=='fr') document.body.dir='ltr';
    }
    function goTelegram(){
      var brand=document.getElementById('brand').value;
      var model=document.getElementById('model').value;
      var year=document.getElementById('year').value;
      var ecuType=document.getElementById('ecuType').options[document.getElementById('ecuType').selectedIndex].text;
      var price=document.getElementById('ecuType').value;
      var file=document.getElementById('file').value;
      var ecu=document.getElementById('ecu').value;
      var problem=document.getElementById('problem').value;
      if(!model){alert('اكتب موديل العربية اول');return;}
      var msg = 'طلب ملف جديد%0A%0A' + 'الماركة: ' + brand + '%0A' + 'الموديل: ' + model + '%0A' + 'السنة: ' + year + '%0A' + 'نوع الكمبيوتر: ' + ecuType + '%0A' + 'السعر: ' + price + ' USDT%0A' + 'نوع الملف: ' + file + '%0A' + 'رقم ECU: ' + ecu + '%0A' + 'المشكلة: ' + problem;
      window.open('https://t.me/+249963395439?text=' + msg, '_blank');
    }
    </script>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
