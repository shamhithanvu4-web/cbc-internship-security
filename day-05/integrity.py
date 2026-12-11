# day-05/integrity.py  - run:  python day-05/integrity.py
# Takes a fingerprint (sha256) of every file, saves it, then reports what changed.
import hashlib, json, pathlib

def snap(folder):
    return {str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(pathlib.Path(folder).rglob("*")) if p.is_file()}

def compare(old, new):
    for f in sorted(set(old) | set(new)):
        if f not in new: print("DELETED ", f)
        elif f not in old: print("NEW     ", f)
        elif old[f] != new[f]: print("CHANGED ", f)

folder = pathlib.Path("day-05/watch"); folder.mkdir(parents=True, exist_ok=True)
(folder / "config.txt").write_text("port=80\n"); (folder / "notes.txt").write_text("hello\n"); (folder / "old.txt").write_text("bye\n")
base = snap(folder)
pathlib.Path("day-05/baseline.json").write_text(json.dumps(base, indent=1))
print("Baseline saved for", len(base), "files")

# something happens...
(folder / "config.txt").write_text("port=8080\n")      # edited
(folder / "old.txt").unlink()                          # deleted
(folder / "backdoor.sh").write_text("nc -l 4444\n")    # new file
compare(json.loads(pathlib.Path("day-05/baseline.json").read_text()), snap(folder))