from datetime import datetime
import os

with open("test_report.txt", "w") as file:
    file.write("PYTHON IT SYSTEM MONITOR\n")
    file.write("=========================\n")
    file.write("My first system monitoring report.\n")

print("Report generated successfully!")

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
print(f"Timestamp: {timestamp}")

os.makedirs("reports", exist_ok=True)
print("Report folder is ready!")

report_filename = f"reports/system_report_{timestamp}.txt"
with open(report_filename, "w") as file:
    file.write("PYTHON IT SYSTEM MONITOR\n")
    file.write("========================\n")
    file.write(f"Report Generated: {timestamp}\n")
    file.write("System monitoring report created successfully.\n")

print(f"Report saved to: {report_filename}")

with open(report_filename, "r") as file:
    content = file.read()
    
print("\n========== REPORT CONTENTS ==========")
print(content)