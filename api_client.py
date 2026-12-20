
import requests


def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url, timeout=10)

        # Check if the HTTP request was successful
        response.raise_for_status()

        # Convert JSON response into Python data
        records = response.json()

        # Confirm that the returned data is a list
        if not isinstance(records, list):
            raise ValueError("The API response is not a list.")

        return records

    except requests.RequestException:
        print("Service unavailable. Please check your internet connection.")
        return None

    except ValueError:
        print("Invalid JSON response received from the API.")
        return None
