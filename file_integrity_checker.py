import hashlib

def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    
    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    
    except FileNotFoundError:
        return None


def main():
    print("🔐 File Integrity Checker")

    file_path = input("Enter file path: ")
    hash_value = calculate_hash(file_path)

    if hash_value is None:
        print("❌ File not found!")
        return

    print(f"\n✅ File Hash (SHA-256):\n{hash_value}")

    choice = input("\nDo you want to verify a hash? (y/n): ")

    if choice.lower() == 'y':
        old_hash = input("Enter original hash: ")
        
        if old_hash == hash_value:
            print("✅ File is NOT modified (Integrity Verified)")
        else:
            print("⚠️ File has been MODIFIED!")

if __name__ == "__main__":
    main()