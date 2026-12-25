# practice-app-fixed/app.py (Day 13 answer) - the practice app with all weak spots fixed, one fix per commit.
import sqlite3, os, html
from flask import Flask, request, session, redirect, abort
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("APP_SECRET") or os.urandom(32)          # fix: secret from the environment
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shop.db")

def db():
    con = sqlite3.connect(DB); con.row_factory = sqlite3.Row; return con

def setup():
    con = db()
    con.executescript("DROP TABLE IF EXISTS users; DROP TABLE IF EXISTS comments;"
                      "CREATE TABLE users(id INTEGER PRIMARY KEY, name TEXT, password TEXT, is_admin INTEGER);"
                      "CREATE TABLE comments(id INTEGER PRIMARY KEY, body TEXT);")
    for name, pw, adm in (("admin", "admin123", 1), ("asha", "asha@2026", 0)):
        con.execute("INSERT INTO users(name, password, is_admin) VALUES (?, ?, ?)", (name, generate_password_hash(pw), adm))   # fix: hashed passwords
    con.commit(); con.close()

@app.after_request
def headers(r):                                                            # fix: security headers
    r.headers["Content-Security-Policy"] = "default-src 'self'"
    r.headers["X-Frame-Options"] = "DENY"
    r.headers["X-Content-Type-Options"] = "nosniff"
    r.headers["Referrer-Policy"] = "same-origin"
    return r

@app.route("/")
def home():
    return f"<h1>Campus Shop</h1><p>Hello {html.escape(session.get('user', 'guest'))}</p>"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form.get("name", ""); pw = request.form.get("password", "")
        row = db().execute("SELECT * FROM users WHERE name = ?", (name,)).fetchone()     # fix: parameterised query
        if row and check_password_hash(row["password"], pw):
            session["user"] = row["name"]; session["admin"] = row["is_admin"]
            return redirect("/")
        return "Wrong name or password", 401
    return "<form method=post><input name=name><input name=password type=password><button>Login</button></form>"

@app.route("/search")
def search():
    return f"<p>Results for: {html.escape(request.args.get('q', ''))}</p>"           # fix: escape output

@app.route("/comments", methods=["GET", "POST"])
def comments():
    con = db()
    if request.method == "POST":
        con.execute("INSERT INTO comments(body) VALUES (?)", (request.form.get("body", ""),)); con.commit()
    return "<h2>Comments</h2>" + "".join(f"<p>{html.escape(r['body'])}</p>" for r in con.execute("SELECT body FROM comments"))   # fix: escape

@app.route("/admin")
def admin():
    if not session.get("admin"):                                           # fix: access check
        abort(403)
    return "<h2>Admin panel</h2>"

setup()
if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")                    # fix: debug off by default