from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>ECU VAULT</h1><p>الموقع شغال - 10 USDT</p><p>Toyota Corolla 2018</p><p>Hyundai Elantra 2020</p><p>Kia Cerato 2019</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
