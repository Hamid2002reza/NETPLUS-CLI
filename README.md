# NETPLUS-CLI

A lightweight, zero-dependency Python CLI tool for network diagnostics and infrastructure health monitoring.

## Features
- **Ping Test**: Check host reachability and latency.
- **DNS Resolution**: Resolve hostnames to IP addresses.
- **Port Scanner**: Check if specific TCP ports are open.
- **JSON Export**: Export diagnostic reports in JSON format.
- **Zero Dependencies**: Uses only Python standard library.

## Usage
```bash
python NETPLUS.py example.com --ping --dns --ports 80 443 22 --json
