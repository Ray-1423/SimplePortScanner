import socket
import psutil
import ipaddress

def find_link_local_interface():
    interfaces = psutil.net_if_addrs()
    for iface, addrs in interfaces.items():
        for addr in addrs:
            if addr.family == socket.AF_INET6:
                ip = ipaddress.ip_address(addr.address.split('%')[0])
                if ip.is_link_local:
                    try:
                        scopeid = socket.if_nametoindex(iface)
                        return iface, scopeid
                    except OSError:
                        continue
    return None, 0  # No valid link-local interface found