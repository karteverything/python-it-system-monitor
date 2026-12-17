import platform

def get_system_info():
    """Collect basic information about the computer."""

    system_info = {
        "Computer Name": platform.node(),
        "Operating System": platform.system(),
        "OS Release": platform.release(),
        "OS Version": platform.version(),
        "Architecture": platform.machine(),
        "Processor": platform.processor(),
    }

    return system_info