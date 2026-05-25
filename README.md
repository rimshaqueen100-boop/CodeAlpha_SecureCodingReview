# CodeAlpha: Secure Coding Review (Python Audit)

## Description
This repository contains a manual source code review and secure remediation report conducted for Task 3 of the CodeAlpha Cybersecurity Internship. The audit focuses on identifying critical input validation vulnerabilities (SQL Injection and Command Injection) and implementing safe defensive alternatives.

## Vulnerability 1: SQL Injection (SQLi)
* **Location:** `vulnerable_app.py` -> `get_user_profile()`
* **Impact:** High / Critical
* **Flaw:** The script uses raw Python f-strings to concatenate direct user inputs into an SQL syntax database call. This allows malicious actors to manipulate data access bounds.
* **Remediation:** Migrated the logic in `secure_app.py` to use **parameterized placeholders** (`?`), ensuring inputs are treated strictly as literals.

## Vulnerability 2: OS Command Injection
* **Location:** `vulnerable_app.py` -> `ping_host()`
* **Impact:** Critical (Remote Code Execution)
* **Flaw:** The function uses `os.system()` to pass an unchecked string directly to the host operating system shell. Attackers can inject symbols like `&&` or `;` to run unauthorized shell commands on the backend server.
* **Remediation:** Replaced `os.system` with Python's safer `subprocess.run()` array arguments with `shell=False` disabled to prevent interpreter processing hooks.
*