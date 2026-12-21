
def normalize_users(raw_records):
    normalized = []

    for record in raw_records:
        address = record.get("address")
        company = record.get("company")

        # Check if address and company are dictionaries
        if not isinstance(address, dict):
            address = {}

        if not isinstance(company, dict):
            company = {}

        # Create a smaller and consistent record
        user = {
            "id": record.get("id"),
            "name": record.get("name") or "Unknown",
            "email": record.get("email") or "Unknown",
            "city": address.get("city") or "Unknown",
            "company": company.get("name") or "Unknown"
        }

        normalized.append(user)

    return normalized


def filter_users(users, search_text="", city=""):
    filtered = []

    search_text = search_text.strip().casefold()
    city = city.strip().casefold()

    for user in users:
        name = str(user.get("name") or "").casefold()
        user_city = str(user.get("city") or "").casefold()
        email = str(user.get("email") or "").casefold()

        # Check name and city search
        matches_search = (
            not search_text
            or search_text in name
            or search_text in user_city
            or search_text in email
        )

        matches_city = (
            not city
            or city == user_city
        )

        if matches_search and matches_city:
            filtered.append(user)

    return filtered
