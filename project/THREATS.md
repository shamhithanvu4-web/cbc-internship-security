# Threat model

| Entry point | Methods | Main risk |
|---|---|---|
| / | GET | missing headers, debug mode |
| /admin | GET | anyone can open it (no login check) |
| /comments | GET,POST | stored XSS in comments |
| /login | GET,POST | SQL injection, guessing passwords |
| /search | GET | XSS in the search text |
