import time
import schedule
from config import NETWORK_RANGE, SCAN_INTERVAL
from scanner import find_unauthorized
from sniffer import sniff_traffic
from analyzer import is_suspicious
from switch_manager import shutdown_port

def security_check():
    print("\n[*] Running scheduled security scan...")
    unauthorized_ips = find_unauthorized(NETWORK_RANGE)
    if not unauthorized_ips:
        print("[✓] No new unauthorized devices found.")
        return
    for ip in unauthorized_ips:
        print(f"[!] Unauthorized device found: {ip}")
        print(f"[*] Sniffing traffic from {ip}...")
        packets = sniff_traffic(ip, duration=10)
        if is_suspicious(packets):
            print(f"[!!!] THREAT DETECTED from {ip}. Blocking...")
            shutdown_port(ip)
        else:
            print(f"[~] {ip} is new but traffic looks clean. Flagging for review.")

schedule.every(SCAN_INTERVAL).seconds.do(security_check)

if __name__ == "__main__":
    print("[*] Network Security Guard started.")
    security_check()
    while True:
        schedule.run_pending()
        time.sleep(1)
