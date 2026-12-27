import subprocess
import socket
import psutil

def ping_host(hostname):
    result = subprocess.run(
        ["ping", "-n", "4", hostname],
        capture_output=True,
        text=True,
        timeout=15
    )

    return {
        "Hostname": hostname,
        "Ping Output": result.stdout,
        "Return Code": result.returncode
    }

def get_network_interfaces():
    interfaces = psutil.net_if_addrs()
    interface_stats = psutil.net_if_stats()

    network_info = {}

    for interface, addresses in interfaces.items():
        stats = interface_stats.get(interface)

        ipv4_addresses = []

        for address in addresses:
            if address.family == socket.AF_INET:
                ipv4_addresses.append(address.address)

        network_info[interface] = {
            "Is Up": stats.isup if stats else False, 
            "IPv4 Addresses": ipv4_addresses
        }
        
    return network_info