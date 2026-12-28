import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from network import get_network_interfaces

info = get_network_interfaces()

for interface, details in info.items():
    print(f"\nInterface: {interface}")
    print(f"Is Up: {details['Is Up']}")
    print(f"IPv4 Addresses: {details['IPv4 Addresses']}")
                            