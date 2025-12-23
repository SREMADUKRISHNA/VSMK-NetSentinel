import os
import sys
import datetime
import port_scanner
import os_detector
import ai_summary
import banner_grabber
import branding

def create_report_dir():
    """Ensure the reports directory exists."""
    if not os.path.exists("reports"):
        os.makedirs("reports")

def save_report(target_ip, os_type, open_ports, banners, ai_report):
    """Saves the scan results to a timestamped file."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"reports/scan_{target_ip}_{timestamp}.txt"
    
    content = []
    content.append("=" * 60)
    content.append(f"NETWORK SCAN REPORT")
    content.append(f"Target: {target_ip}")
    content.append(f"Time: {timestamp}")
    content.append("=" * 60)
    content.append(f"\n[+] Detected OS: {os_type}")
    content.append(f"[+] Open Ports (1-1024): {open_ports if open_ports else 'None found'}")
    
    if banners:
        content.append("\n[+] Service Banners Detected:")
        for port, banner in banners.items():
            content.append(f"    Port {port}: {banner}")
    else:
        content.append("\n[+] Service Banners: No banners retrieved.")

    content.append("\n" + "=" * 60)
    content.append("AI VULNERABILITY SUMMARY (SOC REPORT)")
    content.append("=" * 60)
    content.append(ai_report)
    
    with open(filename, "w") as f:
        f.write("\n".join(content))
    
    print(f"\n[+] Report saved successfully: {filename}")

def main():
    branding.print_banner()
    
    target_ip = input("Enter Target IP Address: ").strip()
    
    if not target_ip:
        print("[-] Error: No IP address provided.")
        sys.exit(1)

    print("\n--- Phase 1: Port Scanning (Multi-threaded) ---")
    open_ports = port_scanner.scan_ports(target_ip)
    
    print("\n--- Phase 2: Banner Grabbing ---")
    if open_ports:
        banners = banner_grabber.grab_banners(target_ip, open_ports)
    else:
        print("[-] No open ports to grab banners from.")
        banners = {}

    print("\n--- Phase 3: OS Detection ---")
    # Note: Scapy requires root/sudo privileges for ICMP
    os_type = os_detector.detect_os(target_ip)
    
    print("\n--- Phase 4: AI Analysis ---")
    ai_report = ai_summary.generate_vulnerability_summary(os_type, open_ports, banners)
    print(ai_report)
    
    create_report_dir()
    save_report(target_ip, os_type, open_ports, banners, ai_report)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Exiting...")
        sys.exit(0)