# Day 11 – Threat Modeling

## Overview
Created a Python-based threat modeling script to identify application entry points and document potential security weaknesses in a practice web application.

## What I Built
A Python script (`threat_model.py`) that identifies five application endpoints and their associated security concerns.

## What It Identified

| Endpoint | Method | Potential Security Threat |
|---|---|---|
| `/` | GET | Missing security headers and debug mode |
| `/admin` | GET | Missing authentication checks |
| `/comments` | GET, POST | Stored Cross-Site Scripting (XSS) |
| `/login` | GET, POST | SQL Injection and password guessing |
| `/search` | GET | Reflected Cross-Site Scripting (XSS) |

## What It Printed
Identified five application entry points and generated a threat documentation file at `project/THREATS.md`.

## What I Learned
- Understanding an application's attack surface.
- Identifying potential threats across application endpoints.
- Recognizing common web security vulnerabilities.
- Understanding the importance of authentication and input validation.
- Documenting security risks for further investigation.

## Tools & Technologies
- Python
- Git & GitHub
- Git Bash
- Visual Studio Code

## Output

![output](output_day11.png)

