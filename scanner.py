import nmap
import json

def load_known_devices():
    with open("known_devices.json", "r") as f:
        return json.load(f)

def save_known_devices(devices):
    with open("known_devices.json", "w") as f:
        json.dump(devices, f)

def scan_network(network_range):
    nm = nmap.PortScanner()
    nm.scan(hosts=network_range, arguments="-sn")
    found_ips = []
    for host in nm.all_hosts():
        if nm[host].state() == "up":
            found_ips.append(host)
    return found_ips

def find_unauthorized(network_range):
    known = load_known_devices()
    current = scan_network(network_range)
    unauthorized = [ip for ip in current if ip not in known]
    return unauthorized
