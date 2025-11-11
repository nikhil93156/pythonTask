import requests
import sys
from typing import Optional, List, Dict, Any

API_URL = "https://jsonplaceholder.typicode.com/users"

def fetch_users_data() -> Optional[List[Dict[str, Any]]]:
   
    print(f"--- Attempting to fetch data from: {API_URL} ---")
    
    try:
        response = requests.get(API_URL, timeout=10)
        
        response.raise_for_status() 

        users_data = response.json()
        
        if not users_data:
            print("\n[INFO] The API returned an empty list of users.")
            return None

        return users_data
    
    except requests.exceptions.RequestException as e:
        print(f"\n[ERROR] Failed to retrieve data from the API.")
        print(f"Details: {e}")
        sys.exit(1)
        
    except requests.exceptions.JSONDecodeError:
        print("\n[ERROR] Failed to decode JSON response from the API.")
        sys.exit(1)


def display_user_details(user_data: Dict[str, Any], user_index: int, prefix: str = "User"):
    
    name = user_data.get('name', 'N/A')
    username = user_data.get('username', 'N/A')
    email = user_data.get('email', 'N/A')
    city = user_data.get('address', {}).get('city', 'N/A')

    print(f"\n{prefix} {user_index}:")
    print(f"Name: {name}")
    print(f"Username: {username}")
    print(f"Email: {email}")
    print(f"City: {city}")
    return city # Return city for filtering logic


def run_task():
    users_data = fetch_users_data()

    if users_data is None:
        return
    print("\n" + "="*60)
    print("         PART 1: Displaying ALL Users (Full List)")
    print("="*60)
    
    for i, user in enumerate(users_data, 1):
        display_user_details(user, i, prefix="User")
    print("\n\n" + "="*60)
    print("   PART 2 (Bonus): Displaying FILTERED Users (City starts with 'S')")
    print("="*60)

    filtered_count = 0
    for user in users_data:
        city = user.get('address', {}).get('city', 'N/A')
        if city != 'N/A' and city.lower().startswith('s'):
            filtered_count += 1
            display_user_details(user, filtered_count, prefix="Filtered User")
    if filtered_count == 0:
        print("\n[INFO] No users were found whose city starts with the letter 'S'.")

if __name__ == "__main__":
    run_task()