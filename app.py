from flask import Flask, jsonify, Response, request
import os, time, json
app = Flask(__name__)

LOGO = "https://i.ibb.co/PZ1ZPN9r/IMG-20261211-WA5208.jpg"
ADMIN_PASSWORD = "Yazn2026"

COUNTER_FILE = "counter.txt"
if not os.path.exists(COUNTER_FILE):
    open(COUNTER_FILE, "w").write("0")

def get_visitors():
    try:
        c = int(open(COUNTER_FILE).read().strip() or "0")
    except:
        c = 0
    c += 1
    open(COUNTER_FILE, "w").write(str(c))
    return c

online_users = {}
def get_online():
    now = time.time()
    for ip in list(online_users.keys()):
        if now - online_users[ip] > 120:
            del online_users[ip]
    return len(online_users)

ORDERS_FILE = "orders.json"
if not os.path.exists(ORDERS_FILE):
    open(ORDERS_FILE, "w").write("{}")
def load_orders():
    try:
        return json.load(open(ORDERS_FILE))
    except:
        return {}
def save_orders(d):
    json.dump(d, open(ORDERS_FILE, "w"), ensure_ascii=False)

@app.route('/manifest.json')
def manifest():
    return jsonify({"name":"ECU VAULT","short_name":"ECU VAULT","start_url":"/","display":"standalone","background_color":"#0f0f1a","theme_color":"#6d28d9","icons":[{"src":LOGO,"sizes":"512x512","type":"image/jpeg"}]})

@app.route('/sw.js')
def sw():
    return Response("self.addEventListener('install', e=>{self.skipWaiting()});", mimetype='application/javascript')

@app.route('/track')
def track():
    code = request.args.get('code','').strip().upper()
    orders = load_orders()
    if not code:
        return "<div style='font-family:sans-serif;text-align:center;padding:30px;background:#0f0f1a;color:white;min-height:100vh;'><h1>📦 تتبع الطلب</h1><form><input name='code' placeholder='ECU-1001' style='padding:12px;border-radius:12px;'><br><br><button style='padding:12px 25px;border-radius:20px;background:#6d28d9;color:white;border:none;'>تتبع</button></form></div>"
    s = orders.get(code)
    if not s:
        return "<div style='font-family:sans-serif;text-align:center;padding:30px;'><h1>❌ غير موجود</h1><a href='/track'>حاول تاني</a></div>"
    return "<div style='font-family:sans-serif;text-align:center;padding:30px;background:#0f0f1a;color:white;'><h1>طلب "+code+"</h1><h2 style='color:#facc15;'>"+s+"</h2><a href='/track' style='color:#aaa;'>رجوع</a></div>"

@app.route('/admin')
def admin():
    if request.args.get('pass') != ADMIN_PASSWORD:
        return "<h1 style='text-align:center;padding:50px;'>⛔ ممنوع</h1>"
    now = get_online()
    try:
        total = open(COUNTER_FILE).read()
    except:
        total = "0"
    orders = load_orders()
    return "<div style='font-family:sans-serif;text-align:center;padding:30px;background:#0f0f1a;color:white;'><h1>ECU VAULT - لوحة المدير</h1><h2 style='color:#22c55e;'>🟢 متواجدين الآن: "+str(now)+"</h2><h2>👁️ إجمالي الزوار: "+total+"</h2><h2>📦 طلبات: "+str(len(orders))+"</h2><a href='/admin-orders?pass=Yazn2026' style='background:#facc15;color:#111;padding:12px 25px;border-radius:20px;text-decoration:none;font-weight:bold;'>📦 إدارة الطلبات</a><meta http-equiv='refresh' content='5'></div>"

@app.route('/admin-orders')
def admin_orders():
    if request.args.get('pass') != ADMIN_PASSWORD:
        return "ممنوع"
    code = request.args.get('code','').strip().upper()
    st = request.args.get('status')
    orders = load_orders()
    if code and st:
        orders[code] = st
        save_orders(orders)
    h = "<div style='font-family:sans-serif;text-align:center;padding:20px;background:#0f0f1a;color:white;'><h1>📦 إدارة الطلبات</h1><form><input type='hidden' name='pass' value='Yazn2026'><input name='code' placeholder='ECU-1001' style='padding:12px;border-radius:12px;'><select name='status' style='padding:12px;border-radius:12px;'><option>🟡 قيد المراجعة</option><option>🟢 تم الدفع</option><option>📦 جاري التجهيز</option><option>✅ تم الإرسال</option></select><button style='padding:12px 20px;border-radius:20px;background:#facc15;border:none;'>حفظ</button></form>"
    for k,v in orders.items():
        h += "<p>"+k+" - "+v+"</p>"
    h += "<a href='/admin?pass=Yazn2026' style='color:#facc15;'>رجوع</a></div>"
    return h

@app.route('/')
def home():
    online_users[request.remote_addr] = time.time()
    get_visitors()
    html = open_html()
    return html.replace("LOGO_URL", LOGO)

def open_html():
    return """
    <html dir="rtl" lang="ar"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>ECU VAULT</title><link rel="manifest" href="/manifest.json"><meta name="theme-color" content="#6d28d9"><style>
    body{font-family:sans-serif;background:#0f0f1a;margin:0;color:white}
    .header{background:linear-gradient(135deg,#6d28d9,#db2777,#f97316);padding:40px 15px 30px;text-align:center;border-bottom-left-radius:30px;border-bottom-right-radius:30px}
    .logo{width:150px;height:150px;border-radius:25px;border:4px solid white;object-fit:cover}
    .install{background:#facc15;color:#111;padding:12px;border-radius:15px;margin:15px 12px;text-align:center;font-weight:bold}
    .install button{background:#111;color:white;border:none;padding:10px 20px;border-radius:20px;font-weight:bold;margin-top:8px}
    .box{background:#1e1e30;max-width:650px;margin:20px 12px;padding:22px 16px;border-radius:25px;border:1px solid #333}
    .box label{display:block;margin:16px 0 6px;font-weight:bold;text-align:right}
    .box select,.box input{width:100%;padding:13px 12px;border-radius:12px;border:1px solid #444;background:#111;color:white;text-align:right}
    .btn{background:linear-gradient(90deg,#0088cc,#00c6ff);color:white;padding:15px;border-radius:25px;display:block;margin-top:18px;font-weight:bold;border:none;width:100%;font-size:17px}
    .priceBox{background:#facc15;color:#111;padding:14px;border-radius:15px;text-align:center;font-weight:bold;font-size:20px;margin:18px 0}
    .grid{display:grid;grid-template-columns:1fr;gap:14px;padding:15px 12px}
    .card{background:#1e1e30;border-radius:20px;padding:18px 12px;text-align:center;border:1px solid #333}
    .pay{background:#111827;margin:20px 12px;padding:22px 14px;border-radius:25px;text-align:center;border:2px dashed #facc15}
    .addr{background:#000;padding:12px;border-radius:12px;color:#4ade80;font-weight:bold;word-break:break-all}
    .float{position:fixed;bottom:90px;left:12px;background:#0088cc;color:white;width:55px;height:55px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:26px;text-decoration:none}
    .hint{background:#2a2a45;padding:10px;border-radius:10px;font-size:13px;color:#facc15;text-align:center}
    </style></head><body>
    <div class="header"><img src="LOGO_URL" class="logo"><h1>ECU VAULT</h1><p>متجر ملفات سوفتوير ECU</p><a href="/track" style="background:white;color:#111;padding:8px 18px;border-radius:20px;text-decoration:none;font-weight:bold;">📦 تتبع طلبك</a></div>
    <div class="install">نزل تطبيق ECU VAULT<br><button id="installBtn">تثبيت التطبيق الان</button></div>
    <div class="box"><h2 style="text-align:center;">اطلب ملفك</h2>
    <label>1. ماركة العربية</label><select id="brand" onchange="updateECU()"><option value="hyundai">Hyundai - هيونداي</option><option value="kia">Kia - كيا</option><option value="toyota">Toyota - تويوتا</option><option value="nissan">Nissan - نيسان</option><option value="mitsubishi">Mitsubishi - ميتسوبيشي</option><option value="mercedes">Mercedes - مرسيدس</option><option value="bmw">BMW</option><option value="honda">Honda - هوندا</option><option value="isuzu">Isuzu - ايسوزو</option><option value="byd">BYD</option><option value="geely">Geely - جيلي</option><option value="vw">Volkswagen - فولكس</option><option value="truck">Truck - شاحنة</option></select>
    <label>2. موديل العربية</label><input id="model" placeholder="مثال: النترا 2018">
    <label>3. سنة الصنع</label><select id="year"><option>2024</option><option>2023</option><option>2022</option><option>2021</option><option>2020</option><option>2019</option><option>2018</option><option>2017</option><option>2016</option><option>2015</option><option>2014</option><option>2013</option><option>2012</option><option>2011</option><option>2010</option><option>اقدم</option></select>
    <label>4. نوع الكمبيوتر ECU</label><select id="ecuType" onchange="updatePrice()"></select>
    <div class="hint" id="ecuHint">هيونداي = SIM2K</div>
    <label>5. نوع الملف</label><select id="file"><option>Immo Off</option><option>DPF Off</option><option>EGR Off</option><option>AdBlue Off</option><option>DTC Off</option><option>Lambda Off</option><option>Stage 1</option><option>Speed Limit Off</option><option>Original Software</option></select>
    <label>6. رقم الكمبيوتر</label><input id="ecu" placeholder="SIM2K-251">
    <label>7. مشكلة العربية؟</label><input id="problem" placeholder="العربية ما بتدور...">
    <div class="priceBox" id="priceBox">السعر: 40 USDT</div>
    <button class="btn" onclick="goTelegram()">ارسل الطلب للتلغرام</button></div>
    <h2 style="text-align:center;">قائمة الاسعار</h2>
    <div class="grid"><div class="card" style="border:2px solid #facc15;"><h3>SIM2K - هيونداي / كيا</h3><p>40 USDT</p></div><div class="card"><h3>Bosch EDC17 / MED17</h3><p>35 USDT</p></div><div class="card"><h3>Delphi DCM</h3><p>30 USDT</p></div><div class="card"><h3>Denso</h3><p>25 USDT</p></div><div class="card"><h3>Continental</h3><p>30 USDT</p></div><div class="card"><h3>شاحنات</h3><p>40 USDT</p></div></div>
    <div class="pay"><h2>طريقة الدفع</h2><p>USDT TRC20</p><p class="addr">TBuH4Sga3ssPMD5BFyUU6bfWLEQHFs48Yy</p></div>
    <a class="float" href="https://t.me/+249963395439">✈️</a>
    <script>
    var deferredPrompt;
    window.addEventListener('beforeinstallprompt', function(e){e.preventDefault();deferredPrompt=e;});
    document.getElementById('installBtn').addEventListener('click', function(){if(deferredPrompt){deferredPrompt.prompt();}else{alert('اضافة الى الشاشة الرئيسية');}});
    if('serviceWorker' in navigator){navigator.serviceWorker.register('/sw.js');}
    var ecuData={hyundai:{hint:'هيونداي = SIM2K - 40$',list:[['SIM2K-241 / 242 - 40$','40'],['SIM2K-251 - 40$','40'],['SIM2K-260 - 40$','40'],['SIM2K-270 - 40$','40']]},kia:{hint:'كيا = SIM2K - 40$',list:[['SIM2K-241 - 40$','40'],['SIM2K-251 - 40$','40'],['SIM2K-260 - 40$','40']]},toyota:{hint:'تويوتا = Denso - 25$',list:[['Denso Petrol - 25$','25'],['Denso Diesel - 25$','25'],['Bosch EDC17 - 35$','35']]},nissan:{hint:'نيسان = Denso',list:[['Denso - 25$','25'],['Delphi - 30$','30']]},mitsubishi:{hint:'ميتسوبيشي = Denso',list:[['Denso - 25$','25']]},mercedes:{hint:'مرسيدس = Bosch',list:[['Bosch EDC17 - 35$','35'],['Bosch EDC16 - 30$','30']]},bmw:{hint:'BMW = Bosch',list:[['Bosch MED17 - 35$','35']]},honda:{hint:'هوندا = Denso',list:[['Denso - 25$','25']]},isuzu:{hint:'ايسوزو = Denso',list:[['Denso Diesel - 25$','25']]},byd:{hint:'BYD = Bosch',list:[['Bosch ME17.9 - 30$','30']]},geely:{hint:'جيلي = Bosch',list:[['Bosch ME17.9 - 30$','30']]},vw:{hint:'فولكس = Bosch',list:[['Bosch EDC17 - 35$','35']]},truck:{hint:'شاحنات = 40$',list:[['Bosch Truck - 40$','40'],['Cummins - 40$','40']]}};
    function updateECU(){var b=document.getElementById('brand').value;var d=ecuData[b];var s=document.getElementById('ecuType');s.innerHTML='';d.list.forEach(function(i){var o=document.createElement('option');o.text=i[0];o.value=i[1];s.appendChild(o);});document.getElementById('ecuHint').innerText=d.hint;updatePrice();}
    function updatePrice(){document.getElementById('priceBox').innerText='السعر: '+document.getElementById('ecuType').value+' USDT';}
    function goTelegram(){var brand=document.getElementById('brand').options[document.getElementById('brand').selectedIndex].text;var model=document.getElementById('model').value;var year=document.getElementById('year').value;var ecuType=document.getElementById('ecuType').options[document.getElementById('ecuType').selectedIndex].text;var price=document.getElementById('ecuType').value;var file=document.getElementById('file').value;var ecu=document.getElementById('ecu').value;var problem=document.getElementById('problem').value;if(!model){alert('اكتب موديل العربية');return;}var msg='طلب ملف جديد%0A'+'الماركة: '+brand+'%0A'+'الموديل: '+model+'%0A'+'السنة: '+year+'%0A'+'الكمبيوتر: '+ecuType+'%0A'+'السعر: '+price+' USDT%0A'+'الملف: '+file+'%0A'+'رقم ECU: '+ecu+'%0A'+'المشكلة: '+problem;window.open('https://t.me/+249963395439?text='+msg,'_blank');}
    updateECU();
    </script></body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
