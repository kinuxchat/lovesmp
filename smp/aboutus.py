#!/usr/bin/env python3
from datetime import datetime
import sys
LOG_FILE = "ip_log.txt"
IP_SOURCES = ["https://api.ipify.org?format=text","https://ifconfig.me/ip","https://icanhazip.com"]
def get_public_ip():
    try:
        import requests
        for u in IP_SOURCES:
            try:
                r = requests.get(u, timeout=6); r.raise_for_status()
                if r.text.strip(): return r.text.strip()
            except: pass
    except: pass
    from urllib.request import urlopen
    for u in IP_SOURCES:
        try:
            with urlopen(u, timeout=6) as r:
                ip = r.read().decode().strip()
                if ip: return ip
        except: pass
    raise RuntimeError("Couldn't fetch public IP")
def append_log(ip):
    ts = datetime.utcnow().isoformat() + "Z"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{ts}  {ip}\n")
if __name__ == "__main__":
    try:
        ip = get_public_ip()
    except Exception as e:
        print("ERROR:", e, file=sys.stderr); sys.exit(1)
    append_log(ip)
    print("Logged:", ip)
