from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("grocery.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS purchases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            store TEXT,
            amount REAL,
            date TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = sqlite3.connect("grocery.db")
    purchases = conn.execute("SELECT store, amount, date FROM purchases ORDER BY date DESC").fetchall()
    conn.close()
    return render_template("index.html", purchases=purchases)

@app.route("/add", methods=["POST"])
def add():
    store = request.form["store"]
    amount = request.form["amount"]
    date = request.form["date"]

    conn = sqlite3.connect("grocery.db")
    conn.execute("INSERT INTO purchases (store, amount, date) VALUES (?, ?, ?)",
                 (store, amount, date))
    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)