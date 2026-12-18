from network import ping_host

info = ping_host("google.com")

for key, value in info.items():
    print(f"{key}: {value}")