# Day 6: OWASP Top 10 and your lab

**What I built:** Created a Python script using Flask's test client to map five practice application routes to OWASP Top 10 (2021) security risks.

**What it printed:** All five routes returned HTTP 200, along with their associated security risks. It also identified plain-text passwords and a hardcoded secret key.

**What I learned:** Learned how common web application security weaknesses relate to the OWASP Top 10, including SQL injection, cross-site scripting, broken access control and cryptographic failures. I also learned how Flask's test client can check application routes.

**Today also:** Ran the local Flask practice application and inspected its routes.

![output](output_day6.png)
