from flask import Flask, render_template, request, redirect
import sqlite3


app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World"

@app.route("/about")
def user():
    return "Jayden Tan"

@app.route("/expenses", methods=["GET", "POST"]) # GET = "give me this page"; POST = "here is somee data, please handle it"
def show_expenses():
    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, name TEXT, amount REAL, category TEXT)")
    if request.method == "POST":
        name = request.form["name"]
        amount = float(request.form["amount"])
        category = request.form["category"]
        cursor.execute("INSERT INTO expenses (name, amount, category) VALUES (?, ?, ?)", (name, amount, category)) # (name, amount, category) in the SQL text are column names
        conn.commit()
        conn.close()
        return redirect("/expenses")
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    conn.close()
    total = 0
    for i in rows:
        total += i[2]
    return render_template("expenses.html", rows=rows, total=total)

@app.route("/test")
def test_page():
    return render_template("expenses.html")

@app.route("/delete/<int:id>", methods=["POST"])
def delete_expense(id):
    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/expenses")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_expense(id):
    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()
    if request.method == "POST":
        name = request.form["name"]
        amount = float(request.form["amount"])
        category = request.form["category"]
        cursor.execute("UPDATE expenses SET name = ?, amount = ?, category = ? WHERE id = ?", (name, amount, category, id))
        conn.commit()
        conn.close()
        return redirect("/expenses")
    cursor.execute("SELECT * FROM expenses WHERE id = ?", (id,))
    row = cursor.fetchone()
    conn.close()
    if row is None:
        return redirect("/expenses")
    return render_template("edit.html", row=row)
app.run(debug=True)