#!/usr/bin/env python3
"""
NETPLUS.py - Advanced Network Diagnostics & Infrastructure Monitoring CLI
Supports: Ping, DNS Lookup, Port Scan, Traceroute, and JSON Export
"""

import argparse
import socket
import subprocess
import sys
import json
from datetime import datetime

def log(msg, level="INFO"):
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] [{level}] {msg}")

def check_ping(host, count=4):
    log(f"Pinging {host} ({count} packets)...")
    try:
        param = "-n" if sys.platform == "win32" else "-c"
        result = subprocess.run(
            ["ping", param, str(count), host],
            capture_output=True, text=True, timeout=15
        )
        reachable = result.returncode == 0
        log(f"Host {host} is {'reachable' if reachable else 'unreachable'}", "OK" if reachable else "WARN")
        return {"reachable": reachable, "output": result.stdout.strip()}
    except Exception as e:
        log(f"Ping error: {e}", "ERROR")
        return {"reachable": False, "error": str(e)}

def resolve_dns(host):
    log(f"Resolving DNS for {host}...")
    try:
        ip = socket.gethostbyname(host)
        log(f"{host} -> {ip}", "OK")
        return {"host": host, "ip": ip}
    except socket.gaierror as e:
        log(f"DNS resolution failed: {e}", "ERROR")
        return {"host": host, "ip": None, "error": str(e)}

def scan_port(host, port, timeout=1):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except Exception:
        return False

def scan_ports(host, ports):
    log(f"Scanning {len(ports)} port(s) on {host}...")
    results = {}
    for port in ports:
        is_open = scan_port(host, port)
        results[port] = "OPEN" if is_open else "CLOSED"
        log(f"Port {port}: {results[port]}", "OK" if is_open else "INFO")
    return results

def main():
    parser = argparse.ArgumentParser(
        description="NETPLUS.py - Advanced Network Diagnostics & Infrastructure Monitoring CLI"
    )
    parser.add_argument("host", help="Target hostname or IP address")
    parser.add_argument("--ping", action="store_true", help="Perform a ping test")
    parser.add_argument("--dns", action="store_true", help="Resolve DNS")
    parser.add_argument("--ports", nargs="+", type=int, help="Ports to scan (e.g., 80 443 22)")
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    args = parser.parse_args()

    report = {
        "timestamp": datetime.now().isoformat(),
        "target": args.host,
        "results": {}
    }

    log(f"Starting NETPLUS diagnostics for {args.host}")
    
    if args.dns:
        report["results"]["dns"] = resolve_dns(args.host)
    if args.ping:
        report["results"]["ping"] = check_ping(args.host)
    if args.ports:
        report["results"]["ports"] = scan_ports(args.host, args.ports)

    if not (args.dns or args.ping or args.ports):
        log("No actions specified. Use --ping, --dns, or --ports.", "WARN")
        log("Example: python NETPLUS.py example.com --ping --dns --ports 80 443")
        return

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        log("Diagnostics complete.", "OK")

if __name__ == "__main__":
    main()
