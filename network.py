import subprocess
import socket
import psutil

def ping_host(hostname):
    try:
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
    
    except subprocess.TimeoutExpired:
        return {
            "Hostname": hostname,
            "Error": "Ping request time out."
        }

    except OSError as error:
        return {
            "Hostname": hostname,
            "Error": str(error)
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

def check_internet_connection():
    host = "1.1.1.1"
    port = 443

    try:
        connection = socket.create_connection(
            (host, port),
            timeout=5
        )

        connection.close()

        return True

    except OSError:
        return False