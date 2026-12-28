import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from disk import get_disk_info

info = get_disk_info()

for key, value in info.items():
    print(f"{key}: {value}")