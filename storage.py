import json
from pathlib import Path


def save_json(records, path):
    if not isinstance(records, list):
        raise ValueError("Records to save must be a list.")

    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)

    return str(output_path)