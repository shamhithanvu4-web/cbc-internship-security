# day-12/find_issues.py  - run:  python day-12/find_issues.py
# Tests the practice app for its 7 weak spots. Each line is PROOF you can paste in your report.
import sys, importlib, pathlib
APP_DIR = sys.argv[1] if len(sys.argv) > 1 else "practice-app"
sys.path.insert(0, APP_DIR)
mod = importlib.import_module("app")
app = mod.app; app.testing = True
c = app.test_client()

checks = []
r = c.post("/login", data={"name": "admin' --", "password": "x"})
checks.append(("SQL injection on /login", r.status_code == 302))
r = c.get("/search?q=<script>alert(1)</script>")
checks.append(("XSS on /search", b"<script>alert(1)</script>" in r.data))
c.post("/comments", data={"body": "<script>alert(2)</script>"})
checks.append(("Stored XSS on /comments", b"<script>alert(2)</script>" in c.get("/comments").data))
c2 = app.test_client()
checks.append(("/admin opens without login", c2.get("/admin").status_code == 200))
src = pathlib.Path(APP_DIR, "app.py").read_text()
checks.append(("Debug on or secret in code", "debug=True" in src or 'secret_key = "' in src))
h = c2.get("/").headers
checks.append(("Security headers missing", "Content-Security-Policy" not in h or "X-Frame-Options" not in h))
pw = mod.db().execute("SELECT password FROM users WHERE name='admin'").fetchone()[0]
plain = not str(pw).startswith(("pbkdf2", "scrypt"))
checks.append(("Plain-text passwords in the database", plain))
found = 0
for name, bad in checks:
    found += bad; print(("FOUND  " if bad else "fixed  ") + name)
print(f"\n{found} of {len(checks)} weak spots found in {APP_DIR}/app.py")