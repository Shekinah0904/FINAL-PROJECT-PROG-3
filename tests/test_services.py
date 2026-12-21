
from services import normalize_users, filter_users


# Fictional test data
sample_users = [
    {
        "id": 1,
        "name": "Example Student",
        "email": "sample@example.com",
        "address": {
            "city": "Sample City"
        },
        "company": {
            "name": "Example Organization"
        }
    },
    {
        "id": 2,
        "name": "Example Teacher",
        "email": "teacher@example.com",
        "address": {
            "city": "Test City"
        },
        "company": {
            "name": "Sample University"
        }
    }
]


# Test 1: Case-insensitive name search
def test_case_insensitive_search():
    users = normalize_users(sample_users)

    results = filter_users(
        users,
        search_text="EXAMPLE STUDENT"
    )

    assert len(results) == 1
    assert results[0]["name"] == "Example Student"


# Test 2: Unknown city returns no users
def test_unknown_city_returns_no_users():
    users = normalize_users(sample_users)

    results = filter_users(
        users,
        city="Unknown City"
    )

    assert results == []


# Test 3: Missing address or city is handled safely
def test_missing_address_is_handled_safely():
    incomplete_users = [
        {
            "id": 3,
            "name": "Sample User",
            "email": "user@example.com",
            "company": {
                "name": "Sample Company"
            }
        }
    ]

    users = normalize_users(incomplete_users)

    assert len(users) == 1
    assert users[0]["name"] == "Sample User"
    assert users[0]["city"] == "Unknown"

    def test_email_search():
        users = normalize_users(sample_users)

        results = filter_users(
            users,
            search_text="sample@example.com"
        )

        assert len(results) == 1
        assert results[0]["name"] == "Example Student"
