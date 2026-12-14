
# Day 6: OWASP Top 10 and your lab
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRACTICE_APP_DIR = os.path.join(BASE_DIR, "practice-app")

sys.path.insert(0, PRACTICE_APP_DIR)

from app import app

# Create a Flask test client
client = app.test_client()

# Map application pages to OWASP Top 10 risks
pages = [
    ("GET", "/login", "A03 Injection (SQL) and A07 Identification and authentication failures"),
    ("GET", "/search?q=pen", "A03 Injection (XSS: input shown as HTML)"),
    ("GET", "/comments", "A03 Injection (stored XSS)"),
    ("GET", "/admin", "A01 Broken access control"),
    ("GET", "/", "A05 Security misconfiguration (headers, debug)"),
]

# Visit each page and display its response
for method, path, risk in pages:
    response = client.open(path, method=method)
    print(f"{response.status_code}  {path:15} -> {risk}")

# Display additional security risks
print("\nAlso in the code:")
print("A02 Cryptographic failures (plain passwords)")
print("Secret key written directly in app.py")
