import psutil
import socket

interfaces = psutil.net_if_addrs()

for interface, addresses in interfaces.items():
    print(f"\nInterface: {interface}")

    for address in addresses:
        if address.family == socket.AF_INET:
            print(f"IPv4 Address: {address.address}")
            print(f"Subnet Mask: {address.netmask}")