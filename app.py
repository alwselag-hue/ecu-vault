from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>ECU VAULT</h1><p>الموقع شغال - 10 USDT</p><p>Toyota Corolla 2018</p><p>Hyundai Elantra 2020</p><p>Kia Cerato 2019</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ECU VAULT</title>
<style>
* { margin:0; padding:0; box-sizing:border-box; font-family: sans-serif; }
body { background:#0a0a0f; color:white; }
header { background: linear-gradient(135deg,#7c3aed,#db2777); padding:25px 20px; text-align:center; }
header h1 { font-size:32px; letter-spacing:3px; }
header p { opacity:.9; margin-top:8px; }
.search { padding:20px; max-width:800px; margin:0 auto; }
.search input { width:100%; padding:15px; border-radius:12px; border:none; background:#1e1e28; color:white; font-size:16px; outline:none; }
.grid { display:grid; grid-template-columns:1fr 1fr; gap:15px; padding:0 20px 30px; max-width:800px; margin:0 auto; }
.card { background:#1a1a24; border-radius:16px; padding:20px; text-align:center; border:1px solid #2a2a3a; }
.card .icon { font-size:40px; margin-bottom:10px; }
.card h3 { font-size:18px; margin-bottom:5px; }
.card p { color:#888; font-size:13px; }
.card button { margin-top:12px; background:#7c3aed; color:white; border:none; padding:10px 20px; border-radius:10px; width:100%; font-weight:bold; }
.banner { background:#1a1a24; margin:0 20px 20px; padding:20px; border-radius:16px; text-align:center; border:1px solid #7c3aed; max-width:760px; margin-left:auto; margin-right:auto; }
.banner h2 { color:#a78bfa; }
footer { text-align:center; padding:20px; color:#666; font-size:13px; }
</style>
</head>
<body>
<header>
<h1>ECU VAULT 🔐</h1>
<p>متجرك الأول لقطع غيار السيارات</p>
</header>
<div class="search"><input placeholder="🔍 ابحث عن قطعة غيار..."></div>
<div class="banner"><h2>🔥 عروض اليوم - خصم 20%</h2><p style="margin-top:8px;color:#aaa">على جميع كمبيوترات السيارات</p></div>
<div class="grid">
<div class="card"><div class="icon">🧠</div><h3>كمبيوتر محرك</h3><p>ECU Engine</p><button>عرض المنتجات</button></div>
<div class="card"><div class="icon">⚙️</div><h3>كمبيوتر قير</h3><p>TCU Gearbox</p><button>عرض المنتجات</button></div>
<div class="card"><div class="icon">🔑</div><h3>مفاتيح وريموت</h3><p>Keys & Remote</p><button>عرض المنتجات</button></div>
<div class="card"><div class="icon">💡</div><h3>حساسات</h3><p>Sensors</p><button>عرض المنتجات</button></div>
<div class="card"><div class="icon">🔋</div><h3>بطاريات</h3><p>Batteries</p><button>عرض المنتجات</button></div>
<div class="card"><div class="icon">🛠️</div><h3>صيانة وبرمجة</h3><p>Programming</p><button>احجز الآن</button></div>
</div>
<footer>ECU VAULT © 2026 - جميع الحقوق محفوظة<br>واتساب: للطلب والاستفسار</footer>
</body>
</html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
'''

**4.** اعمل **Commit changes**

**5.** ارجع Render واعمل **Manual Deploy** -> استنى دقيقة

**6.** افتح الموقع تاني، حيكون شكلو كده: بنفسجي، مرتب، فيهو كروت وبحث.

اعملها ووريني الشكل الجديد!
