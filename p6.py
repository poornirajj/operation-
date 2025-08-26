import os
from datetime import datetime

def get_filename(date_str=None):
    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")
    return f"{date_str}.txt"

def write_entry():
    filename = get_filename()
    print(f"Writing entry for {filename}")
    try:
        with open(filename, "a") as f:
            print("Type your note (end with an empty line):")
            while True:
                line = input()
                if line == "":
                    break
                f.write(line + "\n")
        print("Entry saved.")
    except IOError as e:
        print(f"Error writing to file: {e}")

def view_entry():
    date_str = input("Enter date to view (YYYY-MM-DD) or leave empty for today: ").strip()
    filename = get_filename(date_str if date_str else None)
    if not os.path.isfile(filename):
        print(f"No entry found for {filename}")
        return
    try:
        with open(filename, "r") as f:
            print(f"\n--- Diary Entry for {filename} ---")
            print(f.read())
            print("--- End of Entry ---\n")
    except IOError as e:
        print(f"Error reading file: {e}")

def edit_entry():
    date_str = input("Enter date to edit (YYYY-MM-DD): ").strip()
    filename = get_filename(date_str)
    if not os.path.isfile(filename):
        print(f"No entry found for {filename}")
        return
    try:
        with open(filename, "r") as f:
            content = f.read()
        print(f"Current entry:\n{content}")
        print("Enter new content (this will overwrite the existing entry). End with an empty line:")
        new_content = []
        while True:
            line = input()
            if line == "":
                break
            new_content.append(line)
        with open(filename, "w") as f:
            f.write("\n".join(new_content) + "\n")
        print("Entry updated.")
    except IOError as e:
        print(f"Error editing file: {e}")

def main():
    while True:
        print("\nDiary Options: write / view / edit / exit")
        choice = input("Choose an option: ").strip().lower()
        if choice == "write":
            write_entry()
        elif choice == "view":
            view_entry()
        elif choice == "edit":
            edit_entry()
        elif choice == "exit":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
