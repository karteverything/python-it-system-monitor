import psutil

def get_cpu_info():
    frequency = psutil.cpu_freq()

    cpu_info = {
        "CPU Usage": psutil.cpu_percent(interval=1),
        "Logical CPU Cores": psutil.cpu_count(logical=True),
        "Physical CPU Cores": psutil.cpu_count(logical=False),
        "CPU Frequency": frequency.current if frequency else None,
    }

    return cpu_info