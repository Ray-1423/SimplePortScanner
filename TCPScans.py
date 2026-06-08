import socket

# function to do a simple tcp scan on an ipv4 port (will be looped in main to scan each port)
def checkIfipv4PortIsOpen(TARGETIP, PORT):
    try:
        with socket.create_connection((TARGETIP, PORT), timeout=1) as s:
            return True
    except (socket.timeout, socket.error):
        return False
    
# function to do a simple tcp scan on ipv6 port (will be looped in main)
def checkIfipv6PortIsOpen(TARGETIP, PORT, scopeid):
    try:
        with socket.create_connection((TARGETIP, PORT, 0, scopeid), timeout=1) as s:
            return True
    except (socket.timeout, socket.error):
        return False
