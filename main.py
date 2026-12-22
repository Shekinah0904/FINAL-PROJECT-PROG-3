from api_client import fetch_users
from services import normalize_users, filter_users
from storage import save_json


def main():
    print("\n================================")
    print("   CAMPUS INFORMATION EXPLORER")
    print("================================\n")

    # 1. Retrieve data from the API
    print("Retrieving user records...")

    raw_users = fetch_users()

    if raw_users is None:
        print("\nCould not retrieve records.")
        print("Check your connection and try again.")
        return

    if not raw_users:
        print("\nNo records are currently available.")
        return

    # 2. Normalize the records
    users = normalize_users(raw_users)

    # 3. Ask for search inputs
    name_search = input(
        "\nEnter name to search (or leave blank): "
    )

    city_search = input(
        "Enter city to search (or leave blank): "
    )

    # 4. Filter the records
    results = filter_users(
        users,
        search_text=name_search,
        city=city_search
    )

    # 5. Display matching records and count
    print("\nSEARCH RESULTS")
    print("------------------------------")

    if results:
        for user in results:
            print(f"{user['name']} | {user['city']}")
    else:
        print("No matching records found.")

    print(f"\n{len(results)} match(es) found.")

    # 6. Ask whether to save results only if matches exist
    if results:
        save_choice = input(
            "\nSave matches to JSON? (y/n): "
        ).strip().lower()

        if save_choice == "y":
            try:
                saved_path = save_json(results, "output/results.json")
                print(f"\nSaved {len(results)} match(es) to {saved_path}")

            except (OSError, ValueError):
                print("\nCould not save the results.")
                print("Please check the output folder and try again.")

        elif save_choice == "n":
            print("\nResults were not saved.")

        else:
            print("\nInvalid choice. Results were not saved.")

    else:
        print("\nNo results to save. JSON file was not updated.")

    print("\nThank you for using Campus Information Explorer!")


if __name__ == "__main__":
    main()