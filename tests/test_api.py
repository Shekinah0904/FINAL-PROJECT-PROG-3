
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from api_client import fetch_users

print("TESTING API CONNECTION...")

users = fetch_users()

if users is not None:
    print("\nAPI CONNECTION SUCCESSFUL!")
    print("Data type:", type(users))
    print("Total users:", len(users))

    print("\nFIRST USER:")
    print(users[0] if users else "No users found")
else:
    print("\nAPI CONNECTION FAILED.")
