from flask import Flask, render_template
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
    return render_template("expenses.html", rows=rows)

@app.route("/test")
def test_page():
    return render_template("expenses.html")

app.run(debug=True)