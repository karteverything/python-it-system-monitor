import subprocess

def ping_host(hostname):
    result = subprocess.run(
        ["ping", "-n", "4", hostname],
        capture_output=True,
        text=True,
        timeout=15
    )

    return {
        "Hostname": hostname,
        "Ping Output": result.stdout,
        "Return Code": result.returncode
    }