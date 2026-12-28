import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cpu import get_cpu_info

info = get_cpu_info()

for key, value in info.items():
    print(f"{key}: {value}")