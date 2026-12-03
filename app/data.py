import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT / "knowledge" / name).read_text(encoding="utf-8"))
