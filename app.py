from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World"

@app.route("/about")
def user():
    return "Jayden Tan"

app.run(debug=True)