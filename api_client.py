import requests


def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException:
        print("Service unavailable. Please check your internet connection.")
        return None

    try:
        records = response.json()
    except ValueError:
        print("Invalid JSON response received from the API.")
        return None

    if not isinstance(records, list):
        print("Unexpected data format received from the API.")
        return None

    return records