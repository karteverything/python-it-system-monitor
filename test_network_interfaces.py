from network import get_network_interfaces

info = get_network_interfaces()

for interface, details in info.items():
    print(f"\nInterface: {interface}")
    print(f"Is Up: {details['Is Up']}")
    print(f"IPv4 Addresses: {details['IPv4 Addresses']}")
                            