# Day 11 – Threat Modeling

## Overview
Today's task focused on understanding and identifying potential security risks in a web application through **Threat Modeling**.

Threat modeling is a structured approach used to identify an application's attack surface, recognize potential threats, and understand security weaknesses before they can be exploited.

## Objectives
- Identify application entry points.
- Understand potential security vulnerabilities.
- Recognize risks associated with different HTTP methods and endpoints.
- Document identified threats for further security analysis.

## Implementation

Created a Python script named `threat_model.py` to identify potential security weaknesses across five application entry points.

### Identified Threats

| Endpoint | Method | Identified Security Concern |
|---|---|---|
| `/` | GET | Missing security headers and debug mode |
| `/admin` | GET | Missing authentication checks |
| `/comments` | GET, POST | Potential stored Cross-Site Scripting (XSS) |
| `/login` | GET, POST | SQL Injection and password-guessing risks |
| `/search` | GET | Potential reflected Cross-Site Scripting (XSS) |

## Output

The script identifies five application entry points and generates a threat documentation file:

`project/THREATS.md`

This file contains the identified security concerns for further review.

## Key Learnings

- Understood the importance of threat modeling in application security.
- Learned how to identify an application's attack surface.
- Explored common web application security risks.
- Understood the importance of authentication and input validation.
- Learned to document potential threats systematically.

## Tools & Technologies
- Python
- Git & GitHub
- Git Bash
- Visual Studio Code

## Repository Structure

```text
day-11/
├── threat_model.py
└── README.md

project/
└── THREATS.md
```

## Conclusion

Day 11 introduced the fundamentals of threat modeling and security risk identification. It helped develop a better understanding of how application entry points can expose potential vulnerabilities and why documenting security risks is an important part of secure software development.

**Internship:** CareerByteCode – Security Internship  
**Day:** 11