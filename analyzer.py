from config import SUSPICIOUS_PORTS

def is_suspicious(packets):
    if not packets:
        return False
    syn_count = 0
    for pkt in packets:
        if pkt["dest_port"] in SUSPICIOUS_PORTS:
            print(f"[!] Suspicious port detected: {pkt['dest_port']}")
            return True
        if pkt["flags"] & 0x02:
            syn_count += 1
    if syn_count > 20:
        print(f"[!] Port scan detected: {syn_count} SYN packets")
        return True
    return False
