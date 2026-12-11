# Day 4: Passwords and Hashing

**What I built:** A Python password-hashing and verification program using PBKDF2-HMAC-SHA256.

**What it printed:** A 97-character stored value, different values for the same password, successful verification of the correct password, and rejection of the wrong password.

**What I learned:** Random salts ensure that the same password produces different stored values. The salt is stored alongside the hash so it can be used during verification. Passwords should not be stored as plain text or as fast, unsalted SHA-256 hashes.

## Output

![output](output_day4.png)