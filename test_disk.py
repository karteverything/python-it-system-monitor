from disk import get_disk_info

info = get_disk_info()

for key, value in info.items():
    print(f"{key}: {value}")