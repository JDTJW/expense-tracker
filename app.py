from flask import Flask
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World"

@app.route("/about")
def user():
    return "Jayden Tan"

@app.route("/expenses")
def show_expenses():
    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, name TEXT, amount REAL, category TEXT)")
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    conn.close()
    result = ""
    for i in rows:
        result += f"{i[1]}: {i[2]} ({i[3]})<br>"
    return result
app.run(debug=True)