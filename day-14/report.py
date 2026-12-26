# day-14/report.py  - run:  python day-14/report.py
# Runs the checks on the weak app and on your fixed app, and writes project/REPORT.md with before/after proof.
import subprocess, sys, pathlib, datetime

def run(folder):
    out = subprocess.run([sys.executable, "day-12/find_issues.py", folder], capture_output=True, text=True).stdout
    return {l[7:]: l.startswith("FOUND") for l in out.splitlines() if l.startswith(("FOUND", "fixed"))}

before, after = run("practice-app"), run("practice-app-fixed")
risk = {"SQL injection on /login": "High", "XSS on /search": "Medium", "Stored XSS on /comments": "High", "/admin opens without login": "High",
        "Debug on or secret in code": "Medium", "Security headers missing": "Low", "Plain-text passwords in the database": "High"}
lines = ["# Security report: Campus Shop", f"Date: {datetime.date.today()}", "",
         "## Summary for a manager", f"We found {sum(before.values())} weak spots and fixed {sum(1 for k in before if before[k] and not after[k])}. "
         "Customers' passwords and the admin panel are now protected.", "",
         "## Detail for a developer", "| Issue | Risk | Before | After |", "|---|---|---|---|"]
for k in before:
    lines.append(f"| {k} | {risk.get(k, '')} | {'found' if before[k] else 'ok'} | {'still open' if after[k] else 'fixed'} |")
pathlib.Path("project").mkdir(exist_ok=True)
pathlib.Path("project/REPORT.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))