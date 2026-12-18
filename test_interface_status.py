import psutil

interfaces = psutil.net_if_stats()

for interface, stats in interfaces.items():
    print(f"\nInterface: {interface}")
    print(f"Is Up: {stats.isup}")
    print(f"Speed: {stats.speed} Mbps")
    print(f"MTU: {stats.mtu}")