from memory import get_memory_info

info = get_memory_info()

for key, value in info.items():
    print(f"{key}: {value}")