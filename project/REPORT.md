# Security report: Campus Shop
Date: 2026-12-26

## Summary for a manager
We found 7 weak spots and fixed 7. Customers' passwords and the admin panel are now protected.

## Detail for a developer
| Issue | Risk | Before | After |
|---|---|---|---|
| SQL injection on /login | High | found | fixed |
| XSS on /search | Medium | found | fixed |
| Stored XSS on /comments | High | found | fixed |
| /admin opens without login | High | found | fixed |
| Debug on or secret in code | Medium | found | fixed |
| Security headers missing | Low | found | fixed |
| Plain-text passwords in the database | High | found | fixed |
