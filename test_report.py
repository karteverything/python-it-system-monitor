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