
import psutil


def get_disk_info():

    disk = psutil.disk_usage("C:\\")

    disk_info = {
        "Total Disk Space (GB)": round(disk.total / (1024 ** 3), 2),
        "Used Disk Space (GB)": round(disk.used / (1024 ** 3), 2),
        "Free Disk Space (GB)": round(disk.free / (1024 ** 3), 2),
        "Disk Usage": disk.percent
    }

    return disk_info
