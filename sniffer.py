import socket
import struct
import time

def sniff_traffic(target_ip, duration=10):
    packets = []
    sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
    sock.settimeout(1)
    end_time = time.time() + duration
    while time.time() < end_time:
        try:
            raw_data, addr = sock.recvfrom(65535)
            if addr[0] == target_ip:
                packets.append(parse_packet(raw_data))
        except socket.timeout:
            continue
    sock.close()
    return packets

def parse_packet(raw_data):
    ip_header = struct.unpack("!BBHHHBBH4s4s", raw_data[:20])
    src_ip = socket.inet_ntoa(ip_header[8])
    dest_ip = socket.inet_ntoa(ip_header[9])
    protocol = ip_header[6]
    tcp_header = struct.unpack("!HHLLBBHHH", raw_data[20:40])
    src_port = tcp_header[0]
    dest_port = tcp_header[1]
    flags = tcp_header[5]
    return {
        "src_ip": src_ip,
        "dest_ip": dest_ip,
        "src_port": src_port,
        "dest_port": dest_port,
        "flags": flags,
        "protocol": protocol
    }
