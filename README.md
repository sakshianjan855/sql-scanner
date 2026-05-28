# SQL Injection Scanner

A Python-based SQL Injection Scanner built for educational and authorized web security testing.

This project automatically tests web application inputs using common SQL Injection payloads and analyzes server responses for SQL-related error patterns.

---

# Features

- Detects basic SQL Injection vulnerabilities
- Tests GET parameters
- Scans HTML forms
- Supports GET and POST requests
- Uses common SQL Injection payloads
- SQL error-based vulnerability detection
- Multithreading support
- Rate limiting to avoid flooding
- Logs vulnerable URLs into a file
- Beginner-friendly cybersecurity project

---

# Technologies Used

- Python 3
- Requests Library
- BeautifulSoup4
- ThreadPoolExecutor
- Web Security Concepts

---

# Project Structure

```bash
sql-injection-scanner/
│
├── Scanner.py
├── payloads.txt
├── requirements.txt
├── results.txt
└── README.md
