
# day-06/owasp_map.py
# Maps practice-app pages to OWASP Top 10 (2021) risks.

import sys

sys.path.insert(0, "practice-app")
from app import app

c = app.test_client()

pages = [
    ("GET", "/login", "A03 Injection (SQL) and A07 Identification and authentication failures"),
    ("GET", "/search?q=pen", "A03 Injection (XSS: input shown as HTML)"),
    ("GET", "/comments", "A03 Injection (stored XSS)"),
    ("GET", "/admin", "A01 Broken access control"),
    ("GET", "/", "A05 Security misconfiguration (headers, debug)"),
]

for method, path, risk in pages:
    r = c.open(path, method=method)
    print(f"{r.status_code}  {path:15} -> {risk}")

print("\nAlso in the code: A02 Cryptographic failures (plain passwords) and a secret key written in app.py.")
