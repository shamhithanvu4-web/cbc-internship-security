# day-15/release_check.py  - run:  python day-15/release_check.py   (then the git lines it prints)
import pathlib
need = ["README.md", "project/THREATS.md", "project/REPORT.md", "practice-app-fixed/app.py"]
ok = True
for f in need:
    there = pathlib.Path(f).exists(); ok &= there
    print(("OK      " if there else "MISSING ") + f)
readme = pathlib.Path("README.md").read_text() if pathlib.Path("README.md").exists() else ""
pledge = "only test systems i own" in readme.lower()
print(("OK      " if pledge else "MISSING ") + "Ethics pledge in README")
print("\nReady to release!" if ok and pledge else "\nFix the missing parts first.")
print('Next run:\n  git add .\n  git commit -m "Security project v1.0"\n  git tag v1.0\n  git push origin main --tags')