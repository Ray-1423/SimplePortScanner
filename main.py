import basicUDPscans
import basicTCPscans
import ipaddress
from utils import find_link_local_interface
from concurrent.futures import ThreadPoolExecutor, as_completed

# taking input and if its ipv6 finding scope id
targetIP = input("Enter targetIP: ")
isIPV6 = False
ip = ipaddress.ip_address(targetIP)
if ip.version == 6 and ip.is_link_local:
    isIPV6 = True
    iface, scopeid = find_link_local_interface()
else:
    scopeid = 0

# taking port range and processing into how many repititions will be needed
portRange = input("Enter port range (ex: 1-1024): ")
portLimits = portRange.split("-")
start_port = int(portLimits[0])
end_port = int(portLimits[1])
repititions = end_port - start_port + 1

output = ""
scanType = input("TCP or UDP? ").strip().upper()

if scanType == "TCP":
    def scan_port(port):
        if not isIPV6:
            isOpen = basicTCPscans.checkIfipv4PortIsOpen(targetIP, port)
        else:
            isOpen = basicTCPscans.checkIfipv6PortIsOpen(targetIP, port, scopeid=scopeid)
        status = "open" if isOpen else "closed or filtered"
        return (port, status)

    with ThreadPoolExecutor(max_workers=100) as executor:
        futures = {executor.submit(scan_port, port): port for port in range(start_port, end_port + 1)}

        for future in as_completed(futures):
            port, status = future.result()
            output += f"Port {port} is {status}\n"
elif scanType == "UDP":
    def scan_port(port):
        if not isIPV6:
            isOpen = basicUDPscans.checkIfipv4PortIsOpen(targetIP, port)
        else:
            isOpen = basicUDPscans.checkIfipv6PortIsOpen(targetIP, port, scopeid=scopeid)
        if isOpen == 1:
            status = "open"
        elif isOpen == 2:
            status = "likely open | filtered"
        else:
            status = "closed"
        return (port, status)

    with ThreadPoolExecutor(max_workers=100) as executor:
        futures = {executor.submit(scan_port, port): port for port in range(start_port, end_port + 1)}

        for future in as_completed(futures):
            port, status = future.result()
            output += f"Port {port} is {status}\n"
print(f"Results of Scan:\n{output}")