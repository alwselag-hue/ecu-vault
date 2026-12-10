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
    .btn{background:linear-gradient(90deg,#0088cc,#00c6ff);color:white;padding:14px 22px;border-radius:25px;display:inline-block;margin-top:15px;font-weight:bold;border:none;width:100%;font-size:18px;cursor:pointer;text-align:center;text-decoration:none}
    .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;padding:20px;max-width:1100px;margin:auto}
    .card{background:linear-gradient(145deg,#1e1e30,#2a2a45);border-radius:20px;padding:20px;text-align:center;border:1px solid #333}
    .price{color:#facc15;font-weight:bold;font-size:19px}
    .pay{background:#111827;max-width:650px;margin:20px auto;padding:25px;border-radius:25px;text-align:center;border:2px dashed #facc15}
    .addr{background:#000;padding:14px;border-radius:12px;word-break:break-all;font-weight:bold;color:#4ade80}
    .float{position:fixed;bottom:20px;left:20px;background:#0088cc;color:white;width:65px;height:65px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px;text-decoration:none;z-index:999}
    </style></head>
    <body>
    <div class="header">
    <div class="lang"><button onclick="setLang('ar')">🇸🇩 عربي</button><button onclick="setLang('en')">🇺🇸 English</button><button onclick="setLang('fr')">🇫🇷 Francais</button></div>
    <div style="font-size:55px;">💻🔧⚡</div><h1>ECU VAULT</h1><p data-ar="متجر ملفات سوفتوير ECU فقط" data-en="ECU Software Files Store Only" data-fr="Boutique de fichiers logiciels ECU uniquement">متجر ملفات سوفتوير ECU فقط</p>
    </div>
    <div class="box">
    <h2 style="text-align:center;margin:0;" data-ar="📋 اطلب ملفك - املأ بيانات عربيتك" data-en="📋 Order Your File - Fill Car Data" data-fr="📋 Commandez votre fichier - Remplissez les donnees">📋 اطلب ملفك - املأ بيانات عربيتك</h2>
    <label data-ar="1. ماركة العربية" data-en="1. Car Brand" data-fr="1. Marque de voiture">1. ماركة العربية</label>
    <select id="brand"><option>Toyota - تويوتا</option><option>Hyundai - هيونداي</option><option>Kia - كيا</option><option>Nissan - نيسان</option><option>Mitsubishi - ميتسوبيشي</option><option>Mercedes - مرسيدس</option><option>BMW</option><option>Honda - هوندا</option><option>Isuzu - ايسوزو</option><option>BYD</option><option>Geely - جيلي</option><option>Volkswagen</option><option>Truck - شاحنة</option></select>
    <label data-ar="2. موديل العربية؟" data-en="2. Car Model?" data-fr="2. Modele de voiture?">2. موديل العربية؟</label>
    <input id="model" placeholder="Corolla 2018 - كورولا 2018">
    <label data-ar="3. سنة الصنع؟" data-en="3. Year?" data-fr="3. Annee?">3. سنة الصنع؟</label>
    <select id="year"><option>2024</option><option>2023</option><option>2022</option><option>2021</option><option>2020</option><option>2019</option><option>2018</option><option>2017</option><option>2016</option><option>2015</option><option>2014</option><option>2013</option><option>2012</option><option>2011</option><option>2010</option><option>Before 2010 - اقدم</option></select>
    <label data-ar="4. نوع الوقود؟" data-en="4. Fuel Type?" data-fr="4. Type de carburant?">4. نوع الوقود؟</label>
    <select id="fuel"><option>Petrol - بنزين</option><option>Diesel - ديزل</option><option>Hybrid - هايبرد</option></select>
    <label data-ar="5. نوع الملف العايزو؟" data-en="5. File Type You Need?" data-fr="5. Type de fichier?">5. نوع الملف العايزو؟</label>
    <select id="file"><option>Immo Off - ايمو اوف</option><option>DPF Off</option><option>EGR Off</option><option>AdBlue Off</option><option>DTC Off</option><option>Lambda Off</option><option>Stage 1</option><option>Speed Limit Off</option><option>Original Software - سوفتوير اصلي</option></select>
    <label data-ar="6. رقم الكمبيوتر ECU؟" data-en="6. ECU Number?" data-fr="6. Numero ECU?">6. رقم الكمبيوتر ECU؟</label>
    <input id="ecu" placeholder="028101xxxx">
    <label data-ar="7. مشكلة العربية شنو؟" data-en="7. What is the car problem?" data-fr="7. Quel est le probleme?">7. مشكلة العربية شنو؟</label>
    <input id="problem" placeholder="Car not starting - العربية ما بتدور">
    <button class="btn" onclick="goTelegram()" id="sendBtn">ارسل الطلب للتلغرام ✈️</button>
    </div>
    <h2 style="text-align:center;" data-ar="🔧 كل تعديلات الملفات - 20 دولار لاي ملف" data-en="🔧 All File Modifications - 20 USD per file" data-fr="🔧 Toutes les modifications - 20 USD par fichier">🔧 كل تعديلات الملفات - 20 دولار لاي ملف</h2>
    <div class="grid">
    <div class="card"><div style="font-size:45px;">🔓</div><h3>Immo Off</h3><p>20 دولار - 20 USD - 20 USDT</p><p class="price">20 USDT</p></div>
    <div class="card"><div style="font-size:45px;">💨</div><h3>DPF Off</h3><p>20 دولار - 20 USD</p><p class="price">20 USDT</p></div>
    <div class="card"><div style="font-size:45px;">♻️</div><h3>EGR Off</h3><p>20 دولار - 20 USD</p><p class="price">20 USDT</p></div>
    <div class="card"><div style="font-size:45px;">🧪</div><h3>AdBlue Off</h3><p>20 دولار - 20 USD</p><p class="price">20 USDT</p></div>
    <div class="card"><div style="font-size:45px;">🛠️</div><h3>DTC Off</h3><p>20 دولار - 20 USD</p><p class="price">20 USDT</p></div>
    <div class="card"><div style="font-size:45px;">📈</div><h3>Stage 1</h3><p>20 دولار - 20 USD</p><p class="price">20 USDT</p></div>
    </div>
    <div class="pay"><h2 data-ar="💳 طريقة الدفع" data-en="💳 Payment Method" data-fr="💳 Methode de paiement">💳 طريقة الدفع</h2><p><b>20 دولار - 20 USD - 20 USDT</b></p><p>USDT - TRC20</p><p class="addr">TBuH4Sga3ssPMD5BFyUU6bfWLEQHFs48Yy</p><p data-ar="1. انسخ العنوان وادفع 20 USDT - 2. رسل صورة الدفع في التلغرام - 3. بنرسل ليك الملف" data-en="1. Copy address and pay 20 USDT - 2. Send payment screenshot on Telegram - 3. We send file" data-fr="1. Copiez l'adresse et payez 20 USDT - 2. Envoyez la capture sur Telegram - 3. Nous envoyons le fichier">1. انسخ العنوان وادفع 20 USDT - 2. رسل صورة الدفع في التلغرام - 3. بنرسل ليك الملف</p></div>
    <a class="float" href="https://t.me/+249963395439">✈️</a>
    <script>
    function setLang(l){
      document.querySelectorAll('[data-ar]').forEach(function(el){
        if(l=='ar') el.innerText=el.getAttribute('data-ar');
        if(l=='en') el.innerText=el.getAttribute('data-en');
        if(l=='fr') el.innerText=el.getAttribute('data-fr');
      });
      if(l=='ar'){document.body.dir='rtl';document.getElementById('sendBtn').innerText='ارسل الطلب للتلغرام ✈️';}
      if(l=='en'){document.body.dir='ltr';document.getElementById('sendBtn').innerText='Send Order to Telegram ✈️';}
      if(l=='fr'){document.body.dir='ltr';document.getElementById('sendBtn').innerText='Envoyer sur Telegram ✈️';}
    }
    function goTelegram(){
      var brand=document.getElementById('brand').value;
      var model=document.getElementById('model').value;
      var year=document.getElementById('year').value;
      var fuel=document.getElementById('fuel').value;
      var file=document.getElementById('file').value;
      var ecu=document.getElementById('ecu').value;
      var problem=document.getElementById('problem').value;
      if(!model){alert('اكتب موديل العربية / Write car model / Ecrivez le modele');return;}
      var msg = 'New File Order%0A%0A' + 'Brand: ' + brand + '%0A' + 'Model: ' + model + '%0A' + 'Year: ' + year + '%0A' + 'Fuel: ' + fuel + '%0A' + 'File: ' + file + '%0A' + 'ECU: ' + ecu + '%0A' + 'Problem: ' + problem;
      window.open('https://t.me/+249963395439?text=' + msg, '_blank');
    }
    </script>
    </body></html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
