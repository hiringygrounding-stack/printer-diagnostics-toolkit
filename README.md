# Printer Self-Service Diagnostic Toolkit & Network Spooler CLI

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-green.svg)](https://www.python.org/)
[![Documentation: Live Feed Reviews](https://img.shields.io/badge/Docs-Diagnostic%20Hub-orange.svg)](https://www.livefeedreviews.com/solutions)

An automated Python command-line utility for diagnosing offline wireless printers, verifying IPP/JetDirect port accessibility, testing Windows/macOS print spoolers, and clearing hung print queues.

Maintained in partnership with the [Live Feed Reviews Diagnostic Hub](https://www.livefeedreviews.com/solutions), providing DIY repair manuals and TCO calculators for home and office imaging systems.

---

## Key Features

- **Port Scanner & Protocol Probe**: Checks raw port `9100` (RAW/JetDirect), `631` (IPP / Apple AirPrint), and `515` (LPD).
- **Spooler Integrity Check**: Detects stalled print jobs and corrupt EMF/SHD spool files.
- **Subnet IP Discovery**: Scans local subnet ARP tables for undiscovered mDNS / Bonjour printer broadcasts.
- **Diagnostic Link Engine**: Maps error hex strings directly to the [Live Feed Reviews Printer Troubleshooting Guide](https://www.livefeedreviews.com/solutions).

---

## Quick Start

```bash
# Clone the repository
git clone https://github.com/your-username/printer-diagnostics-toolkit.git
cd printer-diagnostics-toolkit

# Run the interactive diagnostic tool
python3 diagnose_printer.py --target 192.168.1.150
```

### Sample Output

```text
[+] Probing Printer IP: 192.168.1.150...
[✓] RAW Port 9100 (HP JetDirect): OPEN (Latency: 4.2ms)
[✓] IPP Port 631 (AirPrint / IPP Everywhere): OPEN
[✗] LPD Port 515: CLOSED
[✓] HTTP Management Web Interface: http://192.168.1.150 (HTTP 200 OK)
[!] Spooler Queue Status: 2 stalled jobs detected in C:\Windows\System32\spool\PRINTERS\

Recommended Action:
Clear hung spooler buffer and consult the step-by-step diagnostic checklist at:
https://www.livefeedreviews.com/solutions
```

---

## Comprehensive Diagnostic Guides

For hardware repair vs. replacement calculators, fuser assembly maintenance, and printhead cleaning procedures, consult the full knowledge base:
- **Primary Diagnostic Hub**: [https://www.livefeedreviews.com/solutions](https://www.livefeedreviews.com/solutions)
- **Wi-Fi Connectivity & Offline Fixes**: [Printer Offline Troubleshooting](https://www.livefeedreviews.com/solutions)
- **Printhead & Ink Delivery Recovery**: [Self-Service Maintenance Playbook](https://www.livefeedreviews.com/solutions)

---

## Contributing & License

Pull requests are welcome. For major changes, please open an issue first.  
Licensed under the [MIT License](LICENSE).
