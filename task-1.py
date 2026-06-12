import hashlib
import os

FILE = "test.txt"
HASH_FILE = "hash.txt"

def get_hash(file):
    with open(file, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

current_hash = get_hash(FILE)

if not os.path.exists(HASH_FILE):
    with open(HASH_FILE, "w") as f:
        f.write(current_hash)
    print("Hash stored successfully.")
else:
    with open(HASH_FILE, "r") as f:
        saved_hash = f.read()

    if saved_hash == current_hash:
        print("✅ File Integrity Maintained")
    else:
        print("⚠️ File Modified!")