from flask import Flask, jsonify, Response, request
import os, time, json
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

# --- الطلبات ---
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

@app.route('/track')
def track():
    code = request.args.get('code', '').strip().upper()
    orders = load_orders()
    if not code:
        return """
        <div style="font-family:sans-serif;text-align:center;padding:30px;background:#0f0f1a;color:white;min-height:100vh;">
        <img src="https://i.ibb.co/PZ1ZPN9r/IMG-20261211-WA5208.jpg" style="width:100px;height:100px;border-radius:20px;">
        <h1>📦 تتبع الطلب</h1>
        <form><input name="code" placeholder="اكتب رقم الطلب ECU-1024" style="padding:13px;width:85%;max-width:320px;border-radius:12px;border:1px solid #444;background:#111;color:white;text-align:center;">
        <br><br><button style="padding:13px 30px;border-radius:20px;background:#6d28d9;color:white;border:none;font-weight:bold;">تتبع الطلب</button></form>
        <p style="color:#aaa;">مثال: ECU-1024</p>
        <a href="/" style="color:#facc15;">العودة للمتجر</a></div>
        """
    status = orders.get(code)
    if not status:
        return f"""
        <div style="font-family:sans-serif;text-align:center;padding:30px;background:#0f0f1a;color:white;">
        <h1>📦 طلب {code}</h1>
        <h2 style="color:#ef4444;">❌ رقم الطلب غير موجود</h2>
        <p>تأكد من الرقم أو تواصل معنا في التلغرام</p>
        <a href="/track" style="color:#facc15;">حاول تاني</a></div>
        """
    return f"""
    <div style="font-family:sans-serif;text-align:center;padding:30px;background:#0f0f1a;color:white;min-height:100vh;">
    <h1>📦 طلب {code}</h1>
    <div style="background:#1e1e30;padding:25px;border-radius:20px;max-width:400px;margin:20px auto;">
    <h2 style="color:#facc15;font-size:24px;">{status}</h2>
    <p>🟡 قيد المراجعة = وصلنا طلبك<br>🟢 تم الدفع = وصلت القروش<br>📦 جاري التجهيز = بنجهز ملفك<br>✅ تم الإرسال = راجع تلغرامك</p>
    </div>
    <a href="https://t.me/+249963395439" style="background:#0088cc;color:white;padding:12px 25px;border-radius:20px;text-decoration:none;">تواصل في التلغرام</a>
    <br><br><a href="/" style="color:#aaa;">العودة للمتجر</a></div>
    """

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
    orders = load_orders()
    return f"""
    <div style="font-family:sans-serif;text-align:center;padding:30px;background:#0f0f1a;color:white;min-height:100vh;">
    <img src="{LOGO
