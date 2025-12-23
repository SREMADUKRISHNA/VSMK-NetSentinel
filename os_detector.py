from scapy.all import IP, ICMP, sr1
import sys
import logging

# Suppress Scapy warning messages
logging.getLogger("scapy.runtime").setLevel(logging.ERROR)

def detect_os(target_ip):
    """
    Sends an ICMP packet to the target IP and inspects the TTL (Time To Live)
    value in the response to guess the Operating System.
    """
    print(f"[*] Detecting OS for {target_ip} using ICMP TTL...")

    try:
        # Create an IP packet with ICMP layer
        # sr1 sends a packet and waits for a single response
        packet = IP(dst=target_ip)/ICMP()
        response = sr1(packet, timeout=2, verbose=0)

        if not response:
            print("[-] No response received. OS detection failed.")
            return "Unknown (No Response)"

        # Extract TTL from the IP layer of the response
        if response.haslayer(IP):
            ttl = response.getlayer(IP).ttl
            print(f"[*] Response received. TTL: {ttl}")

            # Basic TTL estimation logic
            if ttl <= 64:
                os_guess = "Linux/Unix"
            elif ttl <= 128:
                os_guess = "Windows"
            else:
                os_guess = "Network Device / BSD"
            
            print(f"[+] Detected OS: {os_guess}\n")
            return os_guess
        else:
            print("[-] Could not extract TTL from response.")
            return "Unknown"

    except PermissionError:
        print("[!] Error: Root/Administrator privileges required for OS detection (scapy).")
        return "Unknown (Permission Error)"
    except Exception as e:
        print(f"[!] OS detection error: {e}")
        return "Unknown"

if __name__ == "__main__":
    # Test the detector standalone
    target = input("Enter target IP for OS detection: ")
    detect_os(target)
