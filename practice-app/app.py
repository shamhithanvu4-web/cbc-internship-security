# practice-app/app.py - a DELIBERATELY WEAK web app for the Security Internship. Run it only on your own laptop.
#   pip install flask        then:  python practice-app/app.py      (opens http://127.0.0.1:5000)
# It has 6 planted weak spots. Week 3: find them, fix each one in its own commit, write the report.
import sqlite3, os
from flask import Flask, request, session, redirect

app = Flask(__name__)
app.secret_key = "dev-secret-123"            # weak spot: secret written in the code
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shop.db")

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def setup():
    con = db()
    con.executescript("""
    DROP TABLE IF EXISTS users; DROP TABLE IF EXISTS comments;
    CREATE TABLE users(id INTEGER PRIMARY KEY, name TEXT, password TEXT, is_admin INTEGER);
    CREATE TABLE comments(id INTEGER PRIMARY KEY, body TEXT);
    INSERT INTO users(name, password, is_admin) VALUES ('admin', 'admin123', 1), ('asha', 'asha@2026', 0);
    """)                                      # weak spot: passwords stored as plain text
    con.commit(); con.close()

@app.route("/")
def home():
    who = session.get("user", "guest")
    return f"<h1>Campus Shop</h1><p>Hello {who}</p><a href='/login'>Login</a> | <a href='/comments'>Comments</a> | <a href='/search?q=pen'>Search</a>"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form.get("name", ""); pw = request.form.get("password", "")
        q = f"SELECT * FROM users WHERE name = '{name}' AND password = '{pw}'"     # weak spot: SQL injection
        row = db().execute(q).fetchone()
        if row:
            session["user"] = row["name"]; session["admin"] = row["is_admin"]
            return redirect("/")
        return "Wrong name or password", 401
    return "<form method=post><input name=name><input name=password type=password><button>Login</button></form>"

@app.route("/search")
def search():
    q = request.args.get("q", "")
    return f"<p>Results for: {q}</p>"                                              # weak spot: XSS (input printed as HTML)

@app.route("/comments", methods=["GET", "POST"])
def comments():
    con = db()
    if request.method == "POST":
        con.execute("INSERT INTO comments(body) VALUES (?)", (request.form.get("body", ""),)); con.commit()
    rows = con.execute("SELECT body FROM comments").fetchall()
    return "<h2>Comments</h2>" + "".join(f"<p>{r['body']}</p>" for r in rows)   # weak spot: stored XSS

@app.route("/admin")
def admin():
    return "<h2>Admin panel</h2><p>All orders and users</p>"                     # weak spot: no login check

setup()
if __name__ == "__main__":
    app.run(debug=True)                                                           # weak spot: debug mode on
