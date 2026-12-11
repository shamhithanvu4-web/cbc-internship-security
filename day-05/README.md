# Day 5: File Integrity Checker

**What I built:** A Python file integrity checker using SHA-256 hashing to monitor files and detect modifications.

**What it printed:** Detected new, changed and deleted files. My manual modification of notes.txt was also successfully detected.

**What I learned:** SHA-256 creates a unique fingerprint based on file contents. Comparing fingerprints helps identify unauthorized or unexpected file changes.

## Experiment

I modified notes.txt manually and compared its hash against the saved baseline. The checker reported CHANGED notes.txt.

## Output

![output](output_day5.png)