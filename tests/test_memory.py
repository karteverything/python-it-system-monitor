import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from memory import get_memory_info

info = get_memory_info()

for key, value in info.items():
    print(f"{key}: {value}")