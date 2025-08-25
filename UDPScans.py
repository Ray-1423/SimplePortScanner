import socket

# function to do a simple tcp scan on an ipv4 port (will be looped in main to scan each port)
def checkIfipv4PortIsOpen(TARGETIP, PORT):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.settimeout(1)
            s.sendto(b"", (TARGETIP, PORT))
            s.recvfrom(1024)
            return 1  # Got a response: likely open
    except socket.timeout:
        return 2  # No response: likely open|filtered
    except socket.error:
        return 3  # Likely closed
    
# function to do a simple tcp scan on ipv6 port (will be looped in main)
def checkIfipv6PortIsOpen(TARGETIP, PORT, scopeid):
    try:
        with socket.socket(socket.AF_INET6, socket.SOCK_DGRAM) as s:
            s.settimeout(1)
            s.sendto(b"", (TARGETIP, PORT, 0, scopeid))
            s.recvfrom(1024)
            return 1
    except socket.timeout:
        return 2  # Likely open or filtered
    except socket.error:
        return 3  # Likely closed