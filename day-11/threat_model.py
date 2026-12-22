# day-11/threat_model.py  - run:  python day-11/threat_model.py
# Lists every entry point of the practice app and writes a threat model table to project/THREATS.md
import sys, pathlib
sys.path.insert(0, "practice-app")
from app import app

risk = {"/login": "SQL injection, guessing passwords", "/search": "XSS in the search text", "/comments": "stored XSS in comments",
        "/admin": "anyone can open it (no login check)", "/": "missing headers, debug mode"}
rows = []
for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
    if rule.endpoint == "static": continue
    methods = ",".join(sorted(m for m in rule.methods if m in ("GET", "POST")))
    rows.append(f"| {rule.rule} | {methods} | {risk.get(rule.rule, '')} |")
pathlib.Path("project").mkdir(exist_ok=True)
pathlib.Path("project/THREATS.md").write_text("# Threat model\n\n| Entry point | Methods | Main risk |\n|---|---|---|\n" + "\n".join(rows) + "\n")
print("\n".join(rows)); print("\nEntry points:", len(rows), "| saved project/THREATS.md")
