import json
from pathlib import Path

UM_PERS = Path('data/unmatched_pers.json')

def load_data() -> list[dict]:
    if not UM_PERS.exists():
        return []
    with open(UM_PERS, "r", encoding="utf-8") as file:
        return json.load(file)
    
def save_data(data: list[dict]):
    UM_PERS.parent.mkdir(exist_ok=True)
    with open(UM_PERS, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    
  