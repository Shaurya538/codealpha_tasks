# Task 3: Secure Coding Review

## Project Overview
This project was completed as part of the CodeAlpha Cyber Security Internship.

The objective is to identify common security vulnerabilities in a Python Flask application, demonstrate their impact, and implement secure coding practices to fix them.

## Technologies Used
- Python
- Flask
- SQLite
- Bandit
- Werkzeug Security

## Project Structure

```text
Task-3-Secure-Coding-Review/
├── vulnerable_app/
│   ├── app.py
│   ├── init_db.py
│   └── users.db
├── secure_app/
│   ├── app.py
│   ├── init_secure_db.py
│   └── users.db
├── reports/
│   ├── bandit_vulnerable_report.txt
│   └── bandit_secure_report.txt
├── screenshots/
└── README.md
```

## Vulnerabilities Identified

### 1. Hardcoded Secret Key
- A secret key was directly stored in the source code.
- Fix: Use an environment variable.

### 2. SQL Injection
- SQL queries were constructed using string formatting.
- Fix: Use parameterized SQL queries.

### 3. Flask Debug Mode
- Debug mode was enabled in the vulnerable application.
- Fix: Disable debug mode.

### 4. Plaintext Password Storage
- The vulnerable database stored passwords as plain text.
- Fix: Use password hashing with Werkzeug.

## Security Improvements

- Parameterized SQL queries.
- Password hashing.
- Environment-based secret key.
- Disabled Flask debug mode.
- Automatic HTML escaping to prevent XSS.

## Security Testing

The following tests were performed:

| Test | Vulnerable Application | Secure Application |
|---|---|---|
| SQL Injection | Successful login bypass | Blocked |
| XSS | Tested | No JavaScript alert |
| Bandit Scan | 3 findings | 0 findings |

## Bandit Scan Results

**Vulnerable Application:**
- B105: Hardcoded password string.
- B608: Possible SQL injection.
- B201: Flask debug mode enabled.

**Secure Application:**
- No issues identified by Bandit.

## Conclusion

This project demonstrated how common security vulnerabilities can affect a Flask application and how secure coding practices can help prevent them.

The secure application successfully blocked the tested SQL injection attempt and safely handled the XSS payload. Bandit also reported no issues in the secure application.