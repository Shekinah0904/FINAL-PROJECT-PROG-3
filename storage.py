
import json
from pathlib import Path


def save_json(records, path):
    output_path = Path(path)

    # Create the output folder if it does not exist
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Save records as JSON
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)

    return output_path
