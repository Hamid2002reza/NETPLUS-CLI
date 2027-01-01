#!/usr/bin/env python3
"""
NetPulse CLI - A lightweight network diagnostics and infrastructure monitoring tool.
"""

import argparse
import socket
import subprocess
import sys
from datetime import datetime

def check_ping(host, count=4):
    print(f"[*] Pinging {host} ({count} packets)...")
    try:
        param = "-c"
        if sys.platform == "win32":
            param = "-n"
        result = subprocess.run(
            ["ping", param, str(count), host],
            capture_output=True, text=True, timeout=15
        )
        if result.returncode == 0:
            print(f"[+] Host {host} is reachable.")
            for line in result.stdout.splitlines():
                if "avg" in line or "Average" in line:
                    print(f"    {line.strip()}")
            return True
        else:
            print(f"[-] Host {host} is unreachable.")
            return False
    except Exception as e:
        print(f"[!] Ping error: {e}")
        return False

def scan_port(host, port, timeout=1):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except (socket.timeout, ConnectionRefusedError, OSError):
        return False

def scan_ports(host, ports):
    print(f"[*] Scanning ports on {host}...")
    open_ports = []
    for port in ports:
        if scan_port(host, port):
            print(f"[+] Port {port} is OPEN")
            open_ports.append(port)
        else:
            print(f"[-] Port {port} is closed/filtered")
    return open_ports

def resolve_dns(host):
    print(f"[*] Resolving DNS for {host}...")
    try:
        ip = socket.gethostbyname(host)
        print(f"[+] {host} resolves to {ip}")
        return ip
    except socket.gaierror:
        print(f"[-] Could not resolve {host}")
        return None

def main():
    parser = argparse.ArgumentParser(
        description="NetPulse CLI - Network diagnostics and infrastructure monitoring."
    )
    parser.add_argument("host", help="Target hostname or IP address")
    parser.add_argument("--ping", action="store_true", help="Perform a ping test")
    parser.add_argument("--dns", action="store_true", help="Resolve DNS")
    parser.add_argument("--ports", nargs="+", type=int, help="Ports to scan (e.g., 80 443 22)")
    args = parser.parse_args()

    print(f"\n=== NetPulse CLI @ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ===")
    print(f"Target: {args.host}\n")

    if args.dns:
        resolve_dns(args.host)
    if args.ping:
        check_ping(args.host)
    if args.ports:
        scan_ports(args.host, args.ports)

    if not (args.dns or args.ping or args.ports):
        print("[*] No action specified. Use --ping, --dns, or --ports.")
        print("[*] Example: python netpulse.py example.com --ping --dns --ports 80 443")

if __name__ == "__main__":
    main()
