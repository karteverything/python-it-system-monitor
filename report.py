import os
from datetime import datetime

def write_section(file, title, data):
    file.write(f"\n========== {title} ==========\n")

    if isinstance(data, dict) and "Error" in data:
        file.write(f"Error: {data['Error']}\n")

    elif isinstance(data, dict):
        for key, value in data.items():
            file.write(f"{key}: {value}\n")

    else:
        file.write(f"{data}\n")

def generate_report(
        system,
        cpu, 
        memory, 
        disk,
        internet,
        ping,
        interfaces,
        website
    ):
    print("\nGenerating system report...")

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    os.makedirs("reports", exist_ok=True)
    report_filename = f"reports/system_report_{timestamp}.txt"

    with open(report_filename, "w", encoding="utf-8") as file:
        file.write("PYTHON IT SYSTEM MONITOR\n")
        file.write("========================\n")
        file.write(f"Report Generated: {timestamp}\n\n")

        file.write("========== SYSTEM INFORMATION ==========\n")
        if "Error" in system:
            file.write(f"System Information Error: {system['Error']}\n")
        else:
            for key, value in system.items():
                file.write(f"{key}: {value}\n")

        file.write("\n========== CPU INFORMATION ==========\n")
        for key, value in cpu.items():
            file.write(f"{key}: {value}\n")

        file.write("\n========== MEMORY INFORMATION ==========\n")
        for key, value in memory.items():
            file.write(f"{key}: {value}\n")

        file.write("\n========== DISK INFORMATION ==========\n")
        for key, value in disk.items():
            file.write(f"{key}: {value}\n")

        file.write("\n========== NETWORK CONNECTIVITY ==========\n")
        if internet:
            file.write("Internet Connection: Available\n")
        else:
            file.write("Internet Connection: Unavailable\n")

        file.write("\n========== PING TEST ==========\n")
        file.write(f"Hostname: {ping['Hostname']}\n")
        if "Error" in ping:
            file.write(f"Ping Error: {ping['Error']}\n")
        else:
            file.write(ping["Ping Output"])
            file.write(f"\nReturn Code: {ping['Return Code']}\n")

        file.write("\n========== NETWORK INTERFACES ==========\n")
        for name, details in interfaces.items():
            file.write(f"\nInterface: {name}\n")
            file.write(f"Is Up: {details['Is Up']}\n")
            file.write(f"IPv4 Addresses: {details['IPv4 Addresses']}\n")

        file.write("\n========== WEBSITE MONITORING ==========\n")
        for key, value in website.items():
            file.write(f"{key}: {value}\n")

    print(f"Report saved to: {report_filename}")