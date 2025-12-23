# Basic Network Scanner with AI Vulnerability Summary

## Project Description
This is a lightweight, CLI-based network scanning tool written in Python. It is designed for cybersecurity beginners and professionals to perform quick reconnaissance on a target IP address. The tool combines TCP port scanning and ICMP-based OS detection to provide an immediate snapshot of a target's posture. Furthermore, it features a simulated "AI Summary" module that maps open ports to common security risks, providing actionable insights in a human-readable format.

## Features
- **TCP Port Scanner**: Scans ports 1–1024 using Python's native `socket` library.
- **OS Detection**: Uses `scapy` to analyze ICMP TTL values to fingerprint the operating system (Linux/Unix, Windows, etc.).
- **AI Vulnerability Summary**: Automatically maps discovered ports (e.g., 21, 22, 80) to real-world security risks and best practices.
- **Reporting**: Automatically saves detailed scan results into a `reports/` directory with timestamps.
- **Modular Design**: Cleanly separated modules for scanning, detection, and analysis.

## Tech Stack
- **Language**: Python 3
- **Libraries**:
  - `socket` (Standard library)
  - `scapy` (For packet manipulation and OS detection)
  - `sys`, `os`, `datetime` (Standard libraries)

## Installation & Requirements

1. **Install Python 3**: Ensure Python 3.x is installed on your system.
2. **Install Scapy**:
   ```bash
   pip install scapy
   ```

## How to Run

Since the OS detection module uses raw sockets (ICMP), you usually need **root** or **administrator** privileges.

### Linux / macOS
```bash
sudo python3 network_scanner.py
```

### Windows
Run your Command Prompt or PowerShell as **Administrator**, then:
```bash
python network_scanner.py
```

## Example Output

```text
==========================================
   BASIC NETWORK SCANNER WITH AI SUMMARY  
==========================================
Enter Target IP Address: 192.168.1.10

--- Phase 1: Port Scanning ---
[*] Starting TCP port scan on 192.168.1.10 (Ports 1-1024)...
[+] Port 22 is OPEN
[+] Port 80 is OPEN
[*] Port scan complete. Found 2 open ports.

--- Phase 2: OS Detection ---
[*] Detecting OS for 192.168.1.10 using ICMP TTL...
[*] Response received. TTL: 64
[+] Detected OS: Linux/Unix

--- Phase 3: AI Analysis ---
[*] Generating AI Vulnerability Summary...
Target OS: Linux/Unix
Security Analysis based on Open Ports:
  - Port 22: SSH (Secure Shell) - Generally secure, but susceptible to brute-force if weak passwords are used. Ensure key-based auth.
  - Port 80: HTTP (Web Server) - Unencrypted web traffic. Vulnerable to sniffing and MITM attacks. Check for web application vulnerabilities.

AI Conclusion:
  - For Linux targets, ensure SSH (22) is hardened and unused services are disabled.
  - Recommend running a comprehensive vulnerability scanner like OpenVAS or Nessus for deep analysis.

[+] Report saved successfully: reports/scan_192.168.1.10_2023-10-27_14-30-00.txt
```

## Ethical Usage Disclaimer
**This tool is intended for educational purposes and authorized security testing only.**
- Do not scan networks or devices you do not own or do not have explicit permission to audit.
- Unauthorized scanning can be illegal and may violate the Terms of Service of your ISP or hosting provider.
- The authors are not responsible for any misuse of this tool.
