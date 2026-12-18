import psutil

disk = psutil.disk_usage("C:\\")

print(f"Total disk space: {disk.total / (1024 ** 3):.2f} GB")
print(f"Used disk space: {disk.used / (1024 ** 3):.2f} GB")
print(f"Free disk space: {disk.free / (1024 ** 3):.2f} GB")
print(f"Disk usage: {disk.percent}%")