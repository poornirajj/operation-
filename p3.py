import json
import os

FILENAME = "profiles.json"

def load_profiles():
    if not os.path.exists(FILENAME):
        return {}
    try:
        with open(FILENAME, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Error: JSON file is corrupted.")
        return {}

def save_profiles(profiles):
    with open(FILENAME, "w") as f:
        json.dump(profiles, f, indent=4)

def add_profile(name, email, age, phone):
    profiles = load_profiles()
    profiles[name] = {
        "email": email,
        "age": age,
        "phone": phone
    }
    save_profiles(profiles)
    print(f"Profile added for {name}.")

def view_profiles():
    profiles = load_profiles()
    if not profiles:
        print("No profiles found.")
        return
    for name, details in profiles.items():
        print(f"Name: {name}")
        print(f"  Email: {details['email']}")
        print(f"  Age: {details['age']}")
        print(f"  Phone: {details['phone']}")
        print("-" * 20)

def update_profile(name, key, value):
    profiles = load_profiles()
    try:
        profiles[name][key] = value
        save_profiles(profiles)
        print(f"{key} updated for {name}.")
    except KeyError:
        print(f"Error: Profile for '{name}' or field '{key}' does not exist.")

def delete_profile(name):
    profiles = load_profiles()
    try:
        del profiles[name]
        save_profiles(profiles)
        print(f"Profile for {name} deleted.")
    except KeyError:
        print(f"Error: Profile for '{name}' does not exist.")

# Example usage
if __name__ == "__main__":
    add_profile("Alice", "alice@example.com", 30, "123-456-7890")
    add_profile("Bob", "bob@example.com", 25, "987-654-3210")
    
    print("\nAll profiles:")
    view_profiles()

    print("\nUpdating Alice's phone number...")
    update_profile("Alice", "phone", "555-555-5555")

    print("\nAll profiles after update:")
    view_profiles()

    print("\nDeleting Bob's profile...")
    delete_profile("Bob")

    print("\nAll profiles after deletion:")
    view_profiles()
