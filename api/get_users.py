import requests
import json
import os

# Public API for testing
API_URL = "https://dummyjson.com/users"

def get_users():

    print("Connecting to API...")

    response = requests.get(API_URL)

    if response.status_code == 200:

        data = response.json()

        os.makedirs("reports", exist_ok=True)

        with open("reports/users.json", "w") as outfile:
            json.dump(data, outfile, indent=4)

        print("Data successfully retrieved.")
        print(f"Retrieved {len(data['users'])} users.")

    else:

        print(f"API request failed with status code {response.status_code}")


if __name__ == "__main__":
    get_users()