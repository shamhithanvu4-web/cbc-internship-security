# Day 07 - SQL Injection

- Built a Python script demonstrating SQL injection and its prevention.
- The output showed that vulnerable code allowed an unintended admin login, while the fixed code rejected it.
- Learned how parameterized queries prevent SQL injection.

## Why does `admin' --` work on the bad code?

The single quote closes the username string, and `--` comments out the remaining part of the SQL query. This changes the intended query logic and can bypass the password check in the vulnerable demonstration.

## Fix

Use parameterized SQL queries so user input is treated as data rather than executable SQL.
## Output

![SQL Injection Demo Output](output_day7.png)
