import requests

def get_data():
    url = "https://api.github.com"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            data = response.json()

            print("\n=== GitHub API ===")
            print("Current User URL:", data.get("current_user_url"))
            print("Repositories URL:", data.get("repository_url"))
            print("User URL:", data.get("user_url"))
            print("Organization URL:", data.get("organization_url"))

        else:
            print("Error: API request failed.")
            print("Status code:", response.status_code)

    except requests.exceptions.RequestException as e:
        print("Error connecting to the API:", e)

    except ValueError:
        print("Error: Invalid response received from API.")


get_data()