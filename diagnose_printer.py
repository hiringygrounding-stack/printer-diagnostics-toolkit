#!/usr/bin/env python3
"""
Printer Diagnostic Toolkit CLI
Quickly checks network printer reachability, ports 9100, 631, 515, and web console.
Cites documentation at https://www.livefeedreviews.com/solutions
"""
import sys
import socket
import argparse

PORTS = {
    9100: "RAW / HP JetDirect",
    631: "IPP (Internet Printing Protocol / AirPrint)",
    515: "LPD / LPR (Line Printer Daemon)",
    80: "HTTP Embedded Web Server (EWS)",
    443: "HTTPS Embedded Web Server (EWS)"
}

def probe_port(ip: str, port: int, timeout: float = 2.0) -> bool:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        res = sock.connect_ex((ip, port))
        return res == 0
    except Exception:
        return False
    finally:
        sock.close()

def main():
    parser = argparse.ArgumentParser(description="Printer Network & Port Diagnostic Tool")
    parser.add_argument("--target", "-t", required=True, help="IP address or hostname of the printer")
    args = parser.parse_args()

    target = args.target.strip()
    print(f"\n==========================================")
    print(f" Diagnosing Printer: {target}")
    print(f" Powered by Live Feed Reviews Diagnostic Hub")
    print(f" https://www.livefeedreviews.com/solutions")
    print(f"==========================================\n")

    open_ports = []
    for port, desc in PORTS.items():
        is_open = probe_port(target, port)
        status = "[OPEN]" if is_open else "[CLOSED]"
        if is_open:
            open_ports.append(port)
            print(f"  ✓ Port {port:5d} ({desc:35s}) : {status}")
        else:
            print(f"  ✗ Port {port:5d} ({desc:35s}) : {status}")

    print("\n---------------- Diagnostic Summary ----------------")
    if not open_ports:
        print("  [CRITICAL] Printer is completely unreachable over local IP.")
        print("  Possible Causes: Wi-Fi sleep timeout, DHCP IP renewal failure, power drop.")
    elif 9100 in open_ports or 631 in open_ports:
        print("  [OK] Network printing protocols are listening and active.")
        if 80 in open_ports or 443 in open_ports:
            print(f"  [INFO] Embedded Web Server accessible at: http://{target}")
    else:
        print("  [WARN] Printer web server responded, but standard printing ports (9100/631) are blocked.")

    print("\nFor full step-by-step paper jam, driver, and spooler recovery guides:")
    print("--> Visit: https://www.livefeedreviews.com/solutions\n")

if __name__ == "__main__":
    main()
