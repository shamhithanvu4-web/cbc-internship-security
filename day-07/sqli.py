# day-07/sqli.py  - run:  python day-07/sqli.py
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("CREATE TABLE users(name TEXT, password TEXT); INSERT INTO users VALUES ('admin','S3cure!'), ('asha','asha@2026');")

def login_bad(name, pw):
    q = f"SELECT name FROM users WHERE name = '{name}' AND password = '{pw}'"   # input becomes code
    return db.execute(q).fetchone()

def login_good(name, pw):
    return db.execute("SELECT name FROM users WHERE name = ? AND password = ?", (name, pw)).fetchone()   # input stays data

attack = ("admin' --", "anything")
print("Normal login, bad code :", login_bad("asha", "asha@2026"))
print("Attack, bad code       :", login_bad(*attack), " <- logged in as admin without the password!")
print("Attack, fixed code     :", login_good(*attack))
print("Normal login, fixed    :", login_good("asha", "asha@2026"))