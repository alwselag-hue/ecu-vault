from flask import Flask, jsonify, Response, request
import os, time
app = Flask(__name__)

LOGO = "https://i.ibb.co/PZ1ZPN9r/IMG-20261211-WA5208.jpg"
ADMIN_PASSWORD = "Yazn2026"

# --- عداد الزوار ---
COUNTER_FILE = "counter.txt"
if not os.path.exists(COUNTER_FILE):
    open(COUNTER_FILE, "w").write("0")

def get_visitors():
    try:
        with open(COUNTER_FILE, "r") as f:
            count = int(f.read().strip() or "0")
    except:
        count = 0
    count += 1
    with open(COUNTER_FILE, "w") as f:
        f.write(str(count))
    return count

# --- المتواجدين الان ---
online_users = {}
def get_online():
    now = time.time()
    for ip in list(online_users.keys()):
        if now - online_users[ip] > 120:
            del online_users[ip]
    return len(online_users)

@app.route('/manifest.json')
def manifest():
    return jsonify({
        "name": "ECU VAULT",
        "short_name": "ECU VAULT",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0f0f1a",
        "theme_color": "#6d28d9",
        "icons": [{"src": LOGO, "sizes": "512x512", "type": "image/jpeg"}]
    })

@app.route('/sw.js')
def sw():
    js = "self.addEventListener('install', e=>{self.skipWaiting()});"
    return Response(js, mimetype='application/javascript')

@app.route('/admin')
def admin():
    password = request.args.get('pass')
    if password != ADMIN_PASSWORD:
        return "<h1 style='text-align:center;font-family:sans-serif;padding:50px;'>⛔ ممنوع - اكتب كلمة السر</h1>"
    now = get_online()
    try:
        with open(COUNTER_FILE, "r") as f:
            total = f.read()
    except:
        total = "0"
    return f"""
    <div style="font-family:sans-serif;text-align:center;padding:30px;background:#0f0f1a;color:white;min-height:100vh;">
    <img src="{LOGO}" style="width:100px;height:100px;border-radius:20px;">
    <h1>ECU VAULT - لوحة المدير</h1>
    <div style="background:#1e1e30;padding:25px;border-radius:20px;max-width:400px;margin:20px auto;">
    <h2 style="color:#22c55e;">🟢 متواجدين الآن: {now}</h2>
    <h2>👁️ إجمالي الزوار: {total}</h2>
    <p style="color:#aaa;">الصفحة بتتحدث كل 5 ثواني</p>
    </div>
    <p>الرابط ده ليك انت بس، ما ترسلو لزول</p>
    <meta http-equiv="refresh" content="5">
    </div>
    """

@app.route('/')
def home():
    # سجل الزائر - مخفي عن الزبون
    online_users[request.remote_addr] = time.time()
    get_visitors()
    return f"""
    <html dir="rtl" lang="ar">
    <head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>ECU VAULT</title>
    <link rel="manifest" href="/manifest.json">
    <meta name="theme-color" content="#6d28d9">
    <style>
    *{{box-sizing:border-box}}
    body{{font-family:sans-serif;background:#0f0f1a;margin:0;color:white;overflow-x:hidden}}
    .header{{background:linear-gradient(135deg,#6d28d9,#db2777,#f97316);padding:40px 15px 30px 15px;text-align:center;border-bottom-left-radius:30px;border-bottom-right-radius:30px}}
    .header h1{{margin:10px 0 0 0;font-size:32px}}
    .logo{{width:150px;height:150px;border-radius:25px;border:4px solid white;object-fit:cover;background:white}}
    .install{{background:#facc15;color:#111;padding:12px;border-radius:15px;margin:15px 12px;text-align:center;font-weight:bold}}
    .install button{{background:#111;color:white;border:none;padding:10px 20px;border-radius:20px;font-weight:bold;margin-top:8px;cursor:pointer}}
    .lang button{{background:white;border:none;padding:8px 14px;border-radius:20px;margin:3px;font-weight:bold;cursor:pointer}}
    .box{{background:#1e1e30;max-width:650px;margin:20px 12px;padding:22px 16px;border-radius:25px;border:1px solid #333}}
    .box label{{display:block;margin:16px 0 6px;font-weight:bold;font-size:16px;text-align:right}}
    .box select,.box input{{width:100%;padding:13px 12px;border-radius:12px;border:1px solid #444;background:#111;color:white;font-size:15px;text-align:right;direction:rtl}}
    .btn{{background:linear-gradient(90deg,#0088cc,#00c6ff);color:white;padding:15px 10px;border-radius:25px;display:block;margin-top:18px;font-weight:bold;border:none;width:100%;font-size:17px;cursor:pointer}}
    .priceBox{{background:#facc15;color:#111;padding:14px 10px;border-radius:15px;text-align:center;font-weight:bold;font-size:20px;margin:18px 0}}
    .grid{{display:grid;grid-template-columns:1fr;gap:14px;padding:15px 12px;max-width:1100px;margin:auto}}
    .card{{background:#1e1e30;border-radius:20px;padding:18px 12px;text-align:center;border:1px solid #333}}
    .pay{{background:#111827;margin:20px 12px;padding:22px 14px;border-radius:25px;text-align:center;border:2px dashed #facc15}}
    .addr{{background:#000;padding:12px 8px;border-radius:12px;word-break:break-all;font-weight:bold;color:#4ade80;font-size:14px}}
    .float{{position:fixed;bottom:90px;left:12px;background:#0088cc;color:white;width:55px;height:55px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:26px;text-decoration:none;z-index:999}}
    .hint{{background:#2a2a45;padding:10px;border-radius:10px;font-size:13px;margin-top:6px;color:#facc15;text-align:center}}
    </style></head>
    <body>
    <div class="header">
    <div class="lang"><button onclick="setLang('ar')">عربي</button><button onclick="setLang('en')">English</button><button onclick="setLang('fr')">Francais</button></div>
    <img src="{LOGO}" class="logo">
    <h1>ECU VAULT</h1><p>متجر ملفات سوفتوير ECU<br>السعر حسب نوع الكمبيوتر</p>
    </div>
    <div class="install" id="installBox">نزل تطبيق ECU VAULT في تلفونك<br><button id="installBtn">تثبيت التطبيق الان</button></div>
    <div class="box">
    <h2 style="text-align:center;margin:0;">اطلب ملفك</h2>
    <label>1. ماركة العربية</label>
    <select id="brand" onchange="updateECU()">
    <option value="hyundai">Hyundai - هيونداي</option><option value="kia">Kia - كيا</option><option value="toyota">Toyota - تويوتا</option><option value="nissan">Nissan - نيسان</option><option value="mitsubishi">Mitsubishi - ميتسوبيشي</option><option value="mercedes">Mercedes - مرسيدس</option><option value="bmw">BMW</option><option value="honda">Honda - هوندا</option><option value="isuzu">Isuzu - ايسوزو</option><option value="byd">BYD</option><option value="geely">Geely - جيلي</option><option value="vw">Volkswagen - فولكس</option><option value="truck">Truck - شاحنة</option>
    </select>
    <label>2. موديل العربية</label><input id="model" placeholder="مثال: النترا 2018">
    <label>3. سنة الصنع</label><select id="year"><option>2024</option><option>2023</option><option>2022</option><option>2021</option><option>2020</option><option>2019</option><option>2018</option><option>2017</option><option>2016</option><option>2015</option><option>2014</option><option>2013</option><option>2012</option><option>2011</option><option>2010</option><option>اقدم</option></select>
    <label>4. نوع الكمبيوتر ECU - بيتغير حسب الماركة</label><select id="ecuType" onchange="updatePrice()"></select>
    <div class="hint" id="ecuHint">هيونداي = كمبيوتر SIM2K</div>
    <label>5. نوع الملف العايزو</label><select id="file"><option>Immo Off - ايمو اوف</option><option>DPF Off</option><option>EGR Off</option><option>AdBlue Off</option><option>DTC Off</option><option>Lambda Off</option><option>Stage 1</option><option>Speed Limit Off</option><option>Original Software - اصلي</option></select>
    <label>6. رقم الكمبيوتر بالكامل</label><input id="ecu" placeholder="مثال: SIM2K-251 - 39110-2Bxxx">
    <label>7. مشكلة العربية؟</label><input id="problem" placeholder="العربية ما بتدور...">
    <div class="priceBox" id="priceBox">السعر: 40 USDT</div>
    <button class="btn" onclick="goTelegram()">ارسل الطلب للتلغرام</button>
    </div>
    <h2 style="text-align:center;padding:0 12px;">قائمة الاسعار حسب نوع الكمبيوتر</h2>
    <div class="grid">
    <div class="card" style="border:2px solid #facc15;"><h3>SIM2K - هيونداي / كيا</h3><p>241 / 242 / 251 / 260 / 270</p><p style="color:#facc15;font-weight:bold;font-size:24px;">40 USDT</p></div>
    <div class="card"><h3>Bosch EDC17 / MED17</h3><p>فولكس - مرسيدس - BMW</p><p style="color:#facc15;font-weight:bold;font-size:22px;">35 USDT</p></div>
    <div class="card"><h3>Delphi DCM</h3><p>DCM3.7 / DCM6.2</p><p style="color:#facc15;font-weight:bold;font-size:22px;">30 USDT</p></div>
    <div class="card"><h3>Denso</h3><p>تويوتا - نيسان - ميتسوبيشي</p><p style="color:#facc15;font-weight:bold;font-size:22px;">25 USDT</p></div>
    <div class="card"><h3>Continental SIMOS / SID</h3><p>فولكس - فورد</p><p style="color:#facc15;font-weight:bold;font-size:22px;">30 USDT</p></div>
    <div class="card"><h3>شاحنات Truck</h3><p>Bosch / Cummins / Denso</p><p style="color:#facc15;font-weight:bold;font-size:22px;">40 USDT</p></div>
    </div>
    <div class="pay"><h2>طريقة الدفع</h2><p>ادفع حسب سعر كمبيوتر عربيتك - USDT TRC20</p><p class="addr">TBuH4Sga3ssPMD5BFyUU6bfWLEQHFs48Yy</p><p>1. انسخ العنوان وادفع<br>2. رسل صورة الدفع في التلغرام<br>3. بنرسل ليك الملف</p></div>
    <a class="float" href="https://t.me/+249963395439">✈️</a>
    <script>
    var deferredPrompt;
    window.addEventListener('beforeinstallprompt', function(e){{ e.preventDefault(); deferredPrompt=e; }});
    document.getElementById('installBtn').addEventListener('click', function(){{ if(deferredPrompt){{ deferredPrompt.prompt(); }} else {{ alert('من قائمة المتصفح اختار: اضافة الى الشاشة الرئيسية'); }} }});
    if('serviceWorker' in navigator){{ navigator.serviceWorker.register('/sw.js'); }}
    var ecuData = {{
      hyundai: {{hint:'هيونداي = كمبيوتر SIM2K - السعر 40$', list:[['SIM2K-241 / 242 - 40$','40'],['SIM2K-251 / 252 - 40$','40'],['SIM2K-260 / 261 - 40$','40'],['SIM2K-270 / D160 - 40$','40'],['Delphi DCM - ديزل - 30$','30']]}},
      kia: {{hint:'كيا = كمبيوتر SIM2K - السعر 40$', list:[['SIM2K-241 / 242 - 40$','40'],['SIM2K-251 / 252 - 40$','40'],['SIM2K-260 / 261 - 40$','40'],['SIM2K-270 / D160 - 40$','40'],['Delphi DCM - ديزل - 30$','30']]}},
      toyota: {{hint:'تويوتا = كمبيوتر Denso - السعر 25$', list:[['Denso Petrol - بنزين - 25$','25'],['Denso Diesel - ديزل - 25$','25'],['Bosch EDC17 - 35$','35']]}},
      nissan: {{hint:'نيسان = Denso / Delphi', list:[['Denso - 25$','25'],['Delphi DCM6.2 - 30$','30'],['Bosch EDC17 - 35$','35']]}},
      mitsubishi: {{hint:'ميتسوبيشي = MELCO / Denso', list:[['MELCO - 25$','25'],['Denso - 25$','25']]}},
      mercedes: {{hint:'مرسيدس = Bosch / Delphi', list:[['Bosch EDC17 / MED17 - 35$','35'],['Bosch EDC16 - 30$','30'],['Delphi DCM - 30$','30']]}},
      bmw: {{hint:'BMW = Bosch MED17 / EDC17', list:[['Bosch MED17 - 35$','35'],['Bosch EDC17 - 35$','35']]}},
      honda: {{hint:'هوندا = Denso / Bosch', list:[['Denso - 25$','25'],['Bosch ME17.9 - 30$','30']]}},
      isuzu: {{hint:'ايسوزو = Denso / Bosch - ديزل', list:[['Denso Diesel - 25$','25'],['Bosch EDC17 - 35$','35']]}},
      byd: {{hint:'BYD = Bosch / Delphi', list:[['Bosch ME17.9 - 30$','30'],['Delphi - 30$','30']]}},
      geely: {{hint:'جيلي = Bosch / Delphi', list:[['Bosch ME17.9 - 30$','30'],['Delphi - 30$','30']]}},
      vw: {{hint:'فولكس = Bosch / Continental', list:[['Bosch EDC17 / MED17 - 35$','35'],['Continental SIMOS - 30$','30']]}},
      truck: {{hint:'شاحنات = Bosch / Cummins - 40$', list:[['Bosch Truck - 40$','40'],['Cummins - 40$','40'],['Denso Truck - 40$','40']]}}
    }};
    function updateECU(){{
      var brand=document.getElementById('brand').value;
      var data=ecuData[brand];
      var sel=document.getElementById('ecuType');
      sel.innerHTML='';
      data.list.forEach(function(item){{ var o=document.createElement('option'); o.text=item[0]; o.value=item[1]; sel.appendChild(o); }});
      document.getElementById('ecuHint').innerText=data.hint;
      updatePrice();
    }}
    function updatePrice(){{ var p=document.getElementById('ecuType').value; document.getElementById('priceBox').innerText='السعر: ' + p + ' USDT'; }}
    function setLang(l){{ if(l=='ar') document.body.dir='rtl'; if(l=='en'||l=='fr') document.body.dir='ltr'; }}
    function goTelegram(){{
      var brand=document.getElementById('brand').options[document.getElementById('brand').selectedIndex].text;
      var model=document.getElementById('model').value;
      var year=document.getElementById('year').value;
      var ecuType=document.getElementById('ecuType').options[document.getElementById('ecuType').selectedIndex].text;
      var price=document.getElementById('ecuType').value;
      var file=document.getElementById('file').value;
      var ecu=document.getElementById('ecu').value;
      var problem=document.getElementById('problem').value;
      if(!model){{alert('اكتب موديل العربية اول');return;}}
      var msg = 'طلب ملف جديد%0A%0A' + 'الماركة: ' + brand + '%0A' + 'الموديل: ' + model + '%0A' + 'السنة: ' + year + '%0A' + 'نوع الكمبيوتر: ' + ecuType + '%0A' + 'السعر: ' + price + ' USDT%0A' + 'نوع الملف: ' + file + '%0A' + 'رقم ECU: ' + ecu + '%0A' + 'المشكلة: ' + problem;
      window.open('https://t.me/+249963395439?text=' + msg, '_blank');
    }}
    updateECU();
    </script>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
