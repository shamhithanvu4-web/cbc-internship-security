# day-03/headers.py  - run:  python day-03/headers.py
# Reads the HTTP headers of the practice app (no browser, no internet) and lists missing protections.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from app import app

GOOD = ["Content-Security-Policy", "X-Frame-Options", "X-Content-Type-Options", "Strict-Transport-Security", "Referrer-Policy"]
r = app.test_client().get("/")
print("Status:", r.status)
for k, v in r.headers.items():
    print(f"  {k}: {v}")
missing = [h for h in GOOD if h not in r.headers]
print("\nMissing security headers:", len(missing))
for h in missing:
    print("  -", h)
# Same check on a real site you own:  curl -I https://your-site