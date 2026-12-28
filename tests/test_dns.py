import socket

hostname = "www.google.com"

try:
    ip_address = socket.gethostbyname(hostname)
    print(f"Hostname: {hostname}")
    print(f"IP Address: {ip_address}")

except socket.gaierror as error:
    print(f"DNS lookup failed: {error}")