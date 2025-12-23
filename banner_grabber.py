import socket

def grab_banner(target_ip, port):
    """
    Attempts to grab a service banner from a specific port on the target IP.
    
    Args:
        target_ip (str): The IP address of the target.
        port (int): The port number to connect to.
        
    Returns:
        str: The banner received, or None if no banner could be grabbed.
    """
    try:
        # Create a socket object
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Set a short timeout to avoid hanging on ports that don't send data immediately
        s.settimeout(2)
        
        # Connect to the target
        s.connect((target_ip, port))
        
        # Send a probe if it's HTTP (Port 80)
        # Many HTTP servers won't send a banner until you send a request.
        if port == 80:
            s.send(b'HEAD / HTTP/1.1\r\nHost: ' + target_ip.encode() + b'\r\n\r\n')
        
        # Attempt to receive data (buffer size 1024 bytes)
        banner = s.recv(1024).decode().strip()
        
        s.close()
        
        if banner:
            return banner
        else:
            return None

    except socket.timeout:
        return None # Connection timed out (common if service waits for input)
    except socket.error:
        return None # Connection failed
    except Exception as e:
        return None # Catch-all for other errors

def grab_banners(target_ip, open_ports):
    """
    Iterates through a list of open ports and attempts to grab banners 
    for common services (21, 22, 80).
    
    Args:
        target_ip (str): The target IP address.
        open_ports (list): List of open ports (integers).
        
    Returns:
        dict: A dictionary mapping port numbers to retrieved banners.
    """
    banners = {}
    target_ports = [21, 22, 80]
    
    print(f"[*] Attempting banner grabbing on ports: {target_ports} if open...")
    
    for port in open_ports:
        if port in target_ports:
            print(f"    -> Grabbing banner for Port {port}...")
            banner = grab_banner(target_ip, port)
            if banner:
                # Clean up the banner for display (remove newlines/excess whitespace)
                clean_banner = banner.replace('\n', ' ').replace('\r', '')[:100] # Limit length
                banners[port] = clean_banner
                print(f"       [+] Banner: {clean_banner}")
            else:
                print(f"       [-] No banner received.")
                
    return banners

if __name__ == "__main__":
    # Test Block
    target = input("Enter target IP for banner grabber test: ")
    # Mocking open ports for test
    test_ports = [21, 22, 80]
    results = grab_banners(target, test_ports)
    print("\nTest Results:")
    print(results)
