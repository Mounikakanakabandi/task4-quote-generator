from flask import Flask, render_template
import sqlite3
import random

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("quotes.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS quotes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quote TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():

    quotes = [
        "Success is not final, failure is not fatal.",
        "Believe you can and you're halfway there.",
        "Dream big and dare to fail.",
        "The best way to get started is to quit talking and begin doing.",
        "Don't watch the clock; do what it does. Keep going.",
        "Stay hungry, stay foolish.",
        "Opportunities don't happen. You create them."
    ]

    quote = random.choice(quotes)

    conn = sqlite3.connect("quotes.db")
    c = conn.cursor()

    c.execute("INSERT INTO quotes (quote) VALUES (?)", (quote,))
    conn.commit()

    c.execute("SELECT quote FROM quotes ORDER BY id DESC LIMIT 10")
    history = c.fetchall()

    conn.close()

    return render_template("index.html", quote=quote, history=history)

if __name__ == "__main__":
    app.run(debug=True)