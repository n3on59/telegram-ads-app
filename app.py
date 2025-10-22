from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)  # اجازه دسترسی از Web App

# ساخت دیتابیس و جدول
def init_db():
    conn = sqlite3.connect("ads.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS ads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            desc TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# صفحه اصلی
@app.route("/")
def index():
    return render_template("index.html")

# ثبت آگهی جدید
@app.route("/add", methods=["POST"])
def add_ad():
    data = request.get_json()
    title = data.get("title")
    desc = data.get("desc", "")
    if not title:
        return jsonify({"error":"عنوان الزامی است"}), 400
    conn = sqlite3.connect("ads.db")
    c = conn.cursor()
    c.execute("INSERT INTO ads (title, desc) VALUES (?, ?)", (title, desc))
    conn.commit()
    conn.close()
    return jsonify({"message":"آگهی با موفقیت ثبت شد!"})

# دریافت همه آگهی‌ها
@app.route("/ads", methods=["GET"])
def get_ads():
    conn = sqlite3.connect("ads.db")
    c = conn.cursor()
    c.execute("SELECT id, title, desc FROM ads ORDER BY id DESC")
    ads = [{"id": row[0], "title": row[1], "desc": row[2]} for row in c.fetchall()]
    conn.close()
    return jsonify(ads)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
