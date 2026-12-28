import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from system_info import get_system_info

info = get_system_info()

for key, value in info.items():
    print(f"{key}: {value}")