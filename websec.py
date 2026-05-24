Welcome to Termux!

Docs:       https://termux.dev/docs
Donate:     https://termux.dev/donate
Community:  https://termux.dev/community

Working with packages:

 - Search:  pkg search <query>
 - Install: pkg install <package>
 - Upgrade: pkg upgrade

Subscribing to additional repositories:

 - Root:    pkg install root-repo
 - X11:     pkg install x11-repo

For fixing any repository issues,
try 'termux-change-repo' command.

Report issues at https://termux.dev/issues
~ $ cat ~/WebSecScan/websec.py
#!/usr/bin/env python3
import requests
import sys
import time
import socket
from urllib.parse import urlparse

# রঙিন আউটপুটের জন্য
G = "\033[92m"  # সবুজ
R = "\033[91m"  # লাল
Y = "\033[93m"  # হলুদ
W = "\033[0m"   # সাদা/ডিফল্ট

def banner():
    print(f"""{G}
    ╔══════════════════════════════════════╗
    ║     WebSecScan - Web Scanner v1.0    ║
    ║      শিক্ষামূলক উদ্দেশ্যে তৈরি      ║
    ╚══════════════════════════════════════╝
    {W}""")

def check_robots(url):
    robots_url = url.rstrip('/') + "/robots.txt"
    try:
        r = requests.get(robots_url, timeout=5)
        if r.status_code == 200:
            print(f"{Y}[+] robots.txt found:{W} {robot
s_url}")
            for line in r.text.splitlines()[:5]:
                print(f"    {line}")
        else:
            print(f"{R}[-] robots.txt not found{W}")
    except:
        print(f"{R}[-] Could not fetch robots.txt{W}")

def check_dirs(url, dir_list):
    print(f"\n{Y}[*] Scanning common directories...{W}
")
    for d in dir_list:
        test_url = url.rstrip('/') + "/" + d
        try:
            r = requests.get(test_url, timeout=3)
            if r.status_code == 200:
                print(f"{G}[+] Found:{W} {test_url}")
            elif r.status_code == 403:
                print(f"{Y}[!] Forbidden:{W} {test_url
}")
        except:
            pass

def check_ports(domain):
    common_ports = [80, 443, 21, 22, 8080, 3306, 5432]
    print(f"\n{Y}[*] Checking open ports...{W}")
    for port in common_ports:
        sock = socket.socket(socket.AF_INET, socket.SO
CK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((domain, port))
        if result == 0:
            service = {80:"HTTP", 443:"HTTPS", 21:"FTP
", 22:"SSH", 8080:"HTTP-Alt", 3306:"MySQL", 5432:"Post
greSQL"}
            print(f"{G}[+] Port {port} open ({service.
get(port, 'Unknown')}){W}")
        sock.close()

def check_headers(url):
    try:
        r = requests.get(url, timeout=5)
        print(f"\n{Y}[*] HTTP Headers:{W}")
        for header, value in r.headers.items():
            if header.lower() == "server":
                print(f"{G}    Server: {value}{W}")
            elif header.lower() == "x-powered-by":
                print(f"{Y}    X-Powered-By: {value}{W
}")
            else:
                print(f"    {header}: {value}")
    except:
        print(f"{R}[-] Could not fetch headers{W}")

def main():
    banner()
    if len(sys.argv) != 2:
        print(f"{R}Usage: python websec.py <URL>{W}")
        print(f"Example: python websec.py https://exam
ple.com")
        sys.exit(1)

    target = sys.argv[1]
    if not target.startswith(("http://", "https://")):
        target = "http://" + target

    parsed = urlparse(target)
    domain = parsed.netloc

    print(f"{Y}[+] Target: {target}{W}")
    time.sleep(1)

    # 1. robots.txt চেক
    check_robots(target)

    # 2. সাধারণ ডিরেক্টরি চেক
    common_dirs = ["admin", "backup", "backup.zip", "b
ackup.sql", ".git", "phpmyadmin", "logs", "config", "o
ld", "test"]
    check_dirs(target, common_dirs)

    # 3. ওপেন পোর্ট চেক
    check_ports(domain)

    # 4. HTTP হেডার চেক
    check_headers(target)

    print(f"\n{G}[✓] Scan completed.{W}")

if __name__ == "__main__":
    main()
~ $
