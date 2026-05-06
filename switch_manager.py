import paramiko
import time
from config import SWITCH_IP, SWITCH_USER, SWITCH_PASS

def parse_interface(output):
    for line in output.splitlines():
        if "Gi" in line or "Fa" in line or "Et" in line:
            parts = line.split()
            for part in parts:
                if part.startswith(("Gi", "Fa", "Et")):
                    return part
    return None

def get_port_for_ip(ssh_client, ip):
    stdin, stdout, stderr = ssh_client.exec_command(f"show ip arp {ip}")
    output = stdout.read().decode()
    return parse_interface(output)

def shutdown_port(ip):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(SWITCH_IP, username=SWITCH_USER, password=SWITCH_PASS)
        print(f"[+] Connected to switch")
        interface = get_port_for_ip(client, ip)
        if not interface:
            print(f"[!] Could not find port for IP: {ip}")
            return
        shell = client.invoke_shell()
        commands = [
            "enable",
            "configure terminal",
            f"interface {interface}",
            "shutdown",
            "end"
        ]
        for cmd in commands:
            shell.send(cmd + "\n")
            time.sleep(0.5)
        print(f"[!] Port {interface} shut down for IP: {ip}")
    except Exception as e:
        print(f"[ERROR] Could not connect to switch: {e}")
    finally:
        client.close()
