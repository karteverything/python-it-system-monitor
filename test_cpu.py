from cpu import get_cpu_info

info = get_cpu_info()

for key, value in info.items():
    print(f"{key}: {value}")