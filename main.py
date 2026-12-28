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

system = get_system_info()
cpu = get_cpu_info()
memory = get_memory_info()
disk = get_disk_info()

internet = check_internet_connection()
ping = ping_host("google.com")
interfaces = get_network_interfaces()

website = check_website("http://www.google.com")