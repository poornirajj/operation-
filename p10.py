import os

def xor_cipher(data, key=123):
    return bytes(b ^ key for b in data)

def encrypt_file(source_path):
    if not os.path.isfile(source_path):
        print(f"Error: File '{source_path}' does not exist.")
        return
    
    try:
        with open(source_path, 'rb') as f:
            data = f.read()
        encrypted = xor_cipher(data)
        out_path = source_path + ".bin"
        with open(out_path, 'wb') as f:
            f.write(encrypted)
        print(f"File encrypted and saved as '{out_path}'")
    except IOError as e:
        print(f"File error: {e}")

def decrypt_file(encrypted_path):
    if not os.path.isfile(encrypted_path):
        print(f"Error: File '{encrypted_path}' does not exist.")
        return
    
    try:
        with open(encrypted_path, 'rb') as f:
            data = f.read()
        decrypted = xor_cipher(data)
        # Remove .bin suffix or add .dec if none
        if encrypted_path.endswith('.bin'):
            out_path = encrypted_path[:-4] + "_decrypted"
        else:
            out_path = encrypted_path + "_decrypted"
        with open(out_path, 'wb') as f:
            f.write(decrypted)
        print(f"File decrypted and saved as '{out_path}'")
    except IOError as e:
        print(f"File error: {e}")

# Example usage
if __name__ == "__main__":
    choice = input("Choose: encrypt (e) / decrypt (d): ").strip().lower()
    path = input("Enter file path: ").strip()
    
    if choice == 'e':
        encrypt_file(path)
    elif choice == 'd':
        decrypt_file(path)
    else:
        print("Invalid choice.")
