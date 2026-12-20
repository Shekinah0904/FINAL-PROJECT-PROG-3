
import sys
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from storage import save_json

# Sample filtered records
records = [
    {
        "id": 1,
        "name": "Example Student",
        "city": "Sample City"
    }
]

# Save the records
saved_path = save_json(records, "output/results.json")

print("FILE SAVED:", saved_path)

# Reopen and validate the JSON file
with open(saved_path, "r", encoding="utf-8") as file:
    loaded_records = json.load(file)

print("JSON VALIDATION SUCCESSFUL!")
print("Saved records:", loaded_records)
