# Day 13: Fix Them

## What I built
A secured version of the Campus Shop Flask application in `practice-app-fixed/app.py`, fixing the vulnerabilities identified on Day 12.

## What it printed
The vulnerability scanner checked the fixed application and reported the status of each previously identified weakness.

## What I learned
I learned how to remediate SQL injection, reflected and stored XSS, broken access control, insecure password storage, missing security headers, and insecure debug settings.

I used parameterised SQL queries, password hashing, HTML escaping, session-based admin authorization, security headers, and environment-based configuration.

I also learned the importance of fixing one vulnerability at a time, rerunning the scanner after each fix, and maintaining separate Git commits to document the remediation process.

## Output Screenshot

![output](output_day13.png) 