import psutil

def get_cpu_info():

    cpu_info = {
        "CPU Usage": psutil.cpu_percent(interval=1),
        "Logical CPU Cores": psutil.cpu_count(logical=True),
        "Physical CPU Cores": psutil.cpu_count(logical=False),
        "CPU Frequency": psutil.cpu_freq().current
    }

    return cpu_info