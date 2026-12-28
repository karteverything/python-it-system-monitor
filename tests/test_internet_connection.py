import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from network import check_internet_connection

status = check_internet_connection()

if status:
    print("Intenet connection: Available")
else:
    print("Internet connection: Unavailable")