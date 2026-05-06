# Autonomous Network Security Guard

Automatically scans the network, detects unauthorized devices,
sniffs their traffic, and shuts down their switch port if suspicious.

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install python-nmap paramiko schedule
cp config.example.py config.py
```

Fill in your values in config.py then run:
```bash
sudo venv/bin/python3 main.py
```

## Requirements
- Python 3.8+
- Must run as root/administrator
- Linux only
- Cisco IOS compatible managed switch
