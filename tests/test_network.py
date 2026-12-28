import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from network import (
    ping_host,
    get_network_interfaces,
    check_internet_connection
)

print("=== INTERNET CONNECTIVITY ===")

if check_internet_connection():
    print("Internet connection: Available")
else:
    print("Internet connection: Unavailable")

print("\n=== PING TEST ===")

ping_result = ping_host("google.com")

print(f"Hostname: {ping_result['Hostname']}")
print(ping_result["Ping Output"])
print(f"Return Code: {ping_result['Return Code']}")

print("\n=== NETWORK INTERFACES ===")

interfaces = get_network_interfaces()

for name, details in interfaces.items():
    print(f"\nInterface: {name}")
    print(f"Is Up: {details['Is Up']}")
    print(f"IPv4 Addresses: {details['IPv4 Addresses']}")