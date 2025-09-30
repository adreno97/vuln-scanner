import requests
import sys
from urllib.parse import urljoin

def test_sql_injection(url):
    payloads = ["'", "\""]
    for payload in payloads:
        test_url = f"{url}?q={payload}"
        try:
            r = requests.get(test_url, timeout=5)
            if "SQL syntax" in r.text or "mysql_fetch" in r.text:
                return True
        except:
            pass
    return False

def test_xss(url):
    payloads = ["<script>alert(1)</script>", "<img src=x onerror=alert(1)>"]
    for payload in payloads:
        test_url = f"{url}?q={payload}"
        try:
            r = requests.get(test_url, timeout=5)
            if payload in r.text:
                return True
        except:
            pass
    return False

def test_lfi(url):
    payloads = ["../../../../etc/passwd", "..\\..\\..\\..\\windows\\win.ini"]
    for payload in payloads:
        test_url = f"{url}?file={payload}"
        try:
            r = requests.get(test_url, timeout=5)
            if "root:" in r.text or "[extensions]" in r.text:
                return True
        except:
            pass
    return False

def main():
    if len(sys.argv) != 2:
        print("Usage: python scanner.py <target_url>")
        sys.exit(1)

    target = sys.argv[1]
    print(f"[+] Scanning {target}...")

    if test_sql_injection(target):
        print("[!] Possible SQL Injection vulnerability detected!")
    if test_xss(target):
        print("[!] Possible XSS vulnerability detected!")
    if test_lfi(target):
        print("[!] Possible LFI vulnerability detected!")

    print("[+] Scan completed.")

if __name__ == "__main__":
    main()
