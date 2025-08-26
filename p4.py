import os

def backup_file(source_path):
    if not os.path.isfile(source_path):
        print(f"Error: Source file '{source_path}' does not exist.")
        return
    
    base, ext = os.path.splitext(source_path)
    backup_path = base + "_backup" + ext
    
    if os.path.exists(backup_path):
        print(f"Backup file '{backup_path}' already exists.")
        return
    
    try:
        with open(source_path, 'r') as src_file:
            content = src_file.read()
        with open(backup_path, 'w') as backup_file:
            backup_file.write(content)
        print(f"Backup created successfully: '{backup_path}'")
    except IOError as e:
        print(f"File error occurred: {e}")

# Example usage
if __name__ == "__main__":
    source = input("Enter the source file path to backup: ").strip()
    backup_file(source)
