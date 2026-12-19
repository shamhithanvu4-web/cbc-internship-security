# Day 10 – Secrets on GitHub

## Objective
Built a Python-based secret scanner to identify potentially exposed sensitive information, such as API keys, passwords, and tokens, in files.

## What I Built
- Created `secret_scan.py` to scan files for patterns that may indicate exposed secrets.
- Used pattern matching to identify potential credentials.
- Explored Gitleaks to detect secrets in Git repositories.
- Updated `.gitignore` to exclude `.env` files from version control.

## Output
The script scanned the repository and displayed potential secret matches based on the configured detection patterns.

![output](output_day10.png)

## What I Learned
- Why hardcoding credentials in source code is dangerous.
- How secret scanning helps prevent accidental exposure of sensitive information.
- Why `.env` files should be excluded from Git repositories.
- How to rotate and replace a leaked API key or credential.

## Security Best Practices
1. Never commit API keys, passwords, or access tokens.
2. Add `.env` to `.gitignore`.
3. Use environment variables to manage sensitive credentials.
4. If a key is exposed, revoke it, generate a replacement, and update affected applications.
5. Use tools such as Gitleaks to identify accidentally committed secrets.

## Tools Used
- Python
- Git and GitHub
- Gitleaks
- VS Code

**Day 10 completed – Secrets on GitHub.**