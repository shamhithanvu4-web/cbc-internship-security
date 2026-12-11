\# Day 3 – How the Web Talks: HTTP



\*\*What I built:\*\* A Python script using Flask's test client to inspect HTTP response headers.



\*\*What it printed:\*\* HTTP status `200 OK` and five missing security headers.



\*\*What I learned:\*\* HTTP response headers provide security protections for websites and browsers.



\## Missing Security Headers



1\. \*\*Content-Security-Policy:\*\* Restricts the sources from which content can load and helps prevent XSS.

2\. \*\*X-Frame-Options:\*\* Helps protect against clickjacking.

3\. \*\*X-Content-Type-Options:\*\* Prevents browsers from guessing content types.

4\. \*\*Strict-Transport-Security:\*\* Encourages browsers to use HTTPS.

5\. \*\*Referrer-Policy:\*\* Controls how much referrer information is shared with other websites.



\## Output



The local Flask application returned `200 OK`, but all five checked security headers were missing.

