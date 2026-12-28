from system_info import get_system_info
from cpu import get_cpu_info
from memory import get_memory_info
from disk import get_disk_info

from network import (
    ping_host,
    get_network_interfaces,
    check_internet_connection
)

from websites import check_website
from report import generate_report

def safely_run(function, *args):
    try:
        return function(*args)

    except Exception as error:
        print(f"Error running {function.__name__}: {error}")
        return {
            "Error": str(error)
        }

system = safely_run(get_system_info)
cpu = safely_run(get_cpu_info)
memory = safely_run(get_memory_info)
disk = safely_run(get_disk_info)
internet = safely_run(check_internet_connection)
ping = safely_run(ping_host, "google.com")
interfaces = safely_run(get_network_interfaces)
website = safely_run(check_website, "https://www.google.com")

print("\n========== SYSTEM INFORMATION ==========")
for key, value in system.items():
    print(f"{key}: {value}")

print("\n========== CPU INFORMATION ==========")
for key, value in cpu.items():
    print(f"{key}: {value}")

print("\n========== MEMORY INFORMATION ==========")
for key, value in memory.items():
    print(f"{key}: {value}")

print("\n========== DISK INFORMATION ==========")
for key, value in disk.items():
    print(f"{key}: {value}")

print("\n========== NETWORK CONNECTIVITY ==========")
if isinstance(internet, bool):
    if internet:
        print("Internet Connection: Available")
    else: 
        print("Internet Connection: Unavailable")
else: 
    print(f"Internet Connection Error: {internet['Error']}")

print("\n========== PING TEST ==========")
print(f"Hostname: {ping['Hostname']}")
if "Error" in ping:
    print(f"Ping Error: {ping['Error']}")
else:
    print(ping["Ping Output"])
    print(f"Return Code: {ping['Return Code']}")

print("\n========== NETWORK INTERFACES ==========")
for name, details in interfaces.items():
    print(f"\nInterface: {name}")
    print(f"Is Up: {details['Is Up']}")
    print(f"IPv4 Addresses: {details['IPv4 Addresses']}")

print("\n========== WEBSITE MONITORING ==========")
for key, value in website.items():
    print(f"{key}: {value}")

generate_report(
    system,
    cpu,
    memory,
    disk,
    internet,
    ping,
    interfaces,
    website
)