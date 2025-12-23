def generate_vulnerability_summary(os_detected, open_ports, banners=None):
    """
    Generates a simulated SOC-style vulnerability report based on
    the detected OS, open ports, and optional service banners.
    
    Args:
        os_detected (str): The detected operating system.
        open_ports (list): List of open ports.
        banners (dict, optional): Dictionary of grabbed banners {port: banner_string}.
    """
    if banners is None:
        banners = {}

    print("[*] Generating SOC Vulnerability Analysis...")
    
    report = []
    report.append("SECURITY OPERATIONS CENTER (SOC) VULNERABILITY REPORT")
    report.append("-" * 50)
    report.append(f"TARGET ASSET OS: {os_detected}")
    report.append("-" * 50)
    
    # Database of port risks and mitigations
    vuln_db = {
        21: {
            "service": "FTP",
            "risk": "HIGH",
            "details": "File Transfer Protocol transmits credentials in cleartext.",
            "mitigation": "Disable if not required. Migrate to SFTP or FTPS immediately."
        },
        22: {
            "service": "SSH",
            "risk": "MEDIUM",
            "details": "Secure Shell is standard for administration but exposed to brute-force.",
            "mitigation": "Disable root login. Enforce key-based authentication. Use Fail2Ban."
        },
        23: {
            "service": "Telnet",
            "risk": "CRITICAL",
            "details": "Legacy protocol with no encryption. All data (passwords) sent in plaintext.",
            "mitigation": "IMMEDIATE ACTION: Stop service. Replace with SSH."
        },
        80: {
            "service": "HTTP",
            "risk": "MEDIUM",
            "details": "Unencrypted web traffic. Susceptible to interception (MITM).",
            "mitigation": "Redirect to HTTPS. Implement HSTS. Scan web app for OWASP Top 10."
        },
        443: {
            "service": "HTTPS",
            "risk": "LOW",
            "details": "Encrypted web traffic. Standard for secure web services.",
            "mitigation": "Ensure valid TLS certificates. Disable weak cipher suites (SSLv3, TLS 1.0/1.1)."
        },
        445: {
            "service": "SMB",
            "risk": "HIGH",
            "details": "Windows File Sharing. Historically target of major exploits (EternalBlue).",
            "mitigation": "Block at firewall level if internet-facing. Patch OS. Disable SMBv1."
        },
        3306: {
            "service": "MySQL",
            "risk": "HIGH",
            "details": "Database service exposed. Potential for unauthorized data access.",
            "mitigation": "Bind to localhost (127.0.0.1) only. Use strict firewall rules. Enforce strong auth."
        },
        3389: {
            "service": "RDP",
            "risk": "HIGH",
            "details": "Remote Desktop Protocol. Frequent target for ransomware and brute-force.",
            "mitigation": "Require VPN to access. Enable NLA (Network Level Authentication). Account lockout policies."
        }
    }

    if not open_ports:
        report.append("FINDING: No open ports detected in the standard range.")
        report.append("RISK: LOW")
        report.append("NOTE: Host appears stealthy or is heavily firewalled.")
    else:
        for port in open_ports:
            info = vuln_db.get(port)
            banner = banners.get(port, "N/A")
            
            report.append(f"\n[+] PORT {port} DETECTED")
            
            if info:
                report.append(f"    SERVICE: {info['service']}")
                report.append(f"    RISK LEVEL: {info['risk']}")
                report.append(f"    DETAILS: {info['details']}")
                if banner != "N/A":
                    report.append(f"    BANNER LEAK: {banner}")
                report.append(f"    RECOMMENDATION: {info['mitigation']}")
            else:
                report.append(f"    SERVICE: Unknown/Uncommon")
                report.append(f"    RISK LEVEL: UNKNOWN")
                if banner != "N/A":
                    report.append(f"    BANNER LEAK: {banner}")
                report.append(f"    RECOMMENDATION: Perform service enumeration (nmap -sV). Check if service is legitimate.")

    report.append("\n" + "-" * 50)
    report.append("EXECUTIVE SUMMARY & NEXT STEPS")
    
    # OS Context
    if "Windows" in os_detected:
        report.append("  > Target identified as Windows. Prioritize patching SMB (445) and securing RDP (3389).")
    elif "Linux" in os_detected:
        report.append("  > Target identified as Linux. Verify SSH (22) configuration and check for running daemons.")
    
    report.append("  > Conduct authenticated vulnerability scan (e.g., OpenVAS) for deeper insight.")
    
    return "\n".join(report)

if __name__ == "__main__":
    # Test stub
    print(generate_vulnerability_summary("Windows 10", [80, 445, 3389], {80: "Apache/2.4.41"}))