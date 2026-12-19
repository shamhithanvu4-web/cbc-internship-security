# day-10/secret_scan.py  - run:  python day-10/secret_scan.py
# A mini secret scanner. Real projects use gitleaks:  docker run -v "$PWD:/repo" zricethezav/gitleaks detect -s /repo
import re, pathlib

RULES = {
    "AWS access key": r"AKIA[0-9A-Z]{16}",
    "Private key": r"-----BEGIN (?:RSA |EC )?PRIVATE KEY-----",
    "Password in code": r"(?i)(password|passwd|secret_key|api_key)\s*=\s*['\"][^'\"]{6,}['\"]",
    "GitHub token": r"ghp_[A-Za-z0-9]{36}",
}
demo = pathlib.Path("day-10/demo"); demo.mkdir(parents=True, exist_ok=True)
fake_aws = "AKIA" + "ABCDEFGHIJKLMNOP"   # built at run time so repo scanners do not flag the lesson itself
(demo / "settings.py").write_text('DEBUG = True\nAPI_KEY = "sk_test_51Hxxxxxxxx"\nAWS = "' + fake_aws + '"\n')   # fake keys for practice
(demo / "clean.py").write_text('import os\nAPI_KEY = os.environ.get("API_KEY")\n')

hits = 0
for f in sorted(pathlib.Path(".").rglob("*.py")):
    if "venv" in f.parts or f.name == "secret_scan.py": continue
    for no, line in enumerate(f.read_text(errors="ignore").splitlines(), 1):
        for name, rx in RULES.items():
            if re.search(rx, line):
                hits += 1; print(f"{name:17} {f}:{no}")
print("Findings:", hits, "| fix: move secrets to a .env file, add .env to .gitignore, rotate the key")