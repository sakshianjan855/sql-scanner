import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
import threading
import time

# =========================
# SETTINGS
# =========================

RATE_LIMIT = 1  # seconds
MAX_THREADS = 5

# Common SQL error patterns
SQL_ERRORS = {
    "you have an error in your sql syntax",
    "warning: mysql",
    "unclosed quotation mark",
    "quoted string not properly terminated",
    "sqlstate",
    "mysql_fetch",
    "syntax error",
    "ora-01756",
}

# Thread-safe logging
lock = threading.Lock()

# =========================
# LOAD PAYLOADS
# =========================

def load_payloads():
    with open("payloads.txt", "r") as f:
        return [line.strip() for line in f.readlines()]

payloads = load_payloads()

# =========================
# CHECK SQL ERRORS
# =========================

def is_vulnerable(response_text):
    response_text = response_text.lower()

    for error in SQL_ERRORS:
        if error in response_text:
            return True

    return False

# =========================
# LOG RESULTS
# =========================

def log_result(url, payload):
    with lock:
        with open("results.txt", "a") as f:
            f.write(f"[VULNERABLE] {url} | Payload: {payload}\n")

# =========================
# TEST GET PARAMETERS
# =========================

def test_get(url):

    for payload in payloads:

        test_url = f"{url}{payload}"

        try:
            response = requests.get(test_url, timeout=5)

            if is_vulnerable(response.text):
                print(f"[+] Vulnerable: {test_url}")
                log_result(test_url, payload)

            else:
                print(f"[-] Safe: {test_url}")

        except Exception as e:
            print(f"[ERROR] {test_url} -> {e}")

        time.sleep(RATE_LIMIT)

# =========================
# TEST FORMS
# =========================

def test_forms(url):

    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        forms = soup.find_all("form")

        print(f"[+] Found {len(forms)} forms on {url}")

        for form in forms:

            action = form.get("action")
            method = form.get("method", "get").lower()

            form_url = urljoin(url, action)

            inputs = form.find_all("input")

            for payload in payloads:

                data = {}

                for input_tag in inputs:
                    name = input_tag.get("name")

                    if name:
                        data[name] = payload

                try:

                    if method == "post":
                        res = requests.post(form_url, data=data)

                    else:
                        res = requests.get(form_url, params=data)

                    if is_vulnerable(res.text):
                        print(f"[+] SQL Injection Found: {form_url}")
                        log_result(form_url, payload)

                except Exception as e:
                    print(f"[ERROR] Form test failed: {e}")

                time.sleep(RATE_LIMIT)

    except Exception as e:
        print(f"[ERROR] Could not scan forms: {e}")

# =========================
# MAIN SCANNER
# =========================

def scan_target(url):

    print(f"\nScanning: {url}")

    test_get(url)
    test_forms(url)

# =========================
# START
# =========================

if __name__ == "__main__":

    print("===================================")
    print(" SQL Injection Scanner")
    print(" Educational Use Only")
    print("===================================")

    targets = []

    while True:
        target = input("Enter target URL (or 'done'): ")

        if target.lower() == "done":
            break

        targets.append(target)

    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        executor.map(scan_target, targets)

    print("\nScan Completed!")