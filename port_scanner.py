import socket
import concurrent.futures

def check_port(target_ip, port):
    """
    Checks a single port to see if it's open.
    Returns the port number if open, otherwise None.
    This function is designed to be run in a thread.
    """
    try:
        # Create a socket object
        # AF_INET = IPv4, SOCK_STREAM = TCP
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Set a short timeout for the thread (speed up scanning)
        s.settimeout(1)
        
        # connect_ex returns 0 if connection is successful
        result = s.connect_ex((target_ip, port))
        
        s.close()
        
        if result == 0:
            return port
            
    except socket.error:
        pass
        
    return None

def scan_ports(target_ip):
    """
    Scans TCP ports from 1 to 1024 for a given target IP using multithreading.
    Returns a sorted list of open ports.
    """
    open_ports = []
    print(f"[*] Starting Multi-threaded TCP port scan on {target_ip} (Ports 1-1024)...")
    
    # Use ThreadPoolExecutor for parallel execution
    # max_workers=100 allows scanning 100 ports simultaneously
    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        # Prepare a list of future objects
        futures = {executor.submit(check_port, target_ip, port): port for port in range(1, 1025)}
        
        for future in concurrent.futures.as_completed(futures):
            port = futures[future]
            try:
                result = future.result()
                if result:
                    print(f"[+] Port {result} is OPEN")
                    open_ports.append(result)
            except Exception as exc:
                print(f"[-] Port {port} generated an exception: {exc}")

    open_ports.sort()
    print(f"[*] Port scan complete. Found {len(open_ports)} open ports.\n")
    return open_ports

if __name__ == "__main__":
    # Test the scanner standalone
    target = input("Enter target IP for port scan: ")
    scan_ports(target)