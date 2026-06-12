from cryptography.fernet import Fernet

# Generate key
key = Fernet.generate_key()

with open("key.key", "wb") as f:
    f.write(key)

cipher = Fernet(key)

message = input("Enter Text: ")

encrypted = cipher.encrypt(message.encode())

print("Encrypted:", encrypted.decode())

decrypted = cipher.decrypt(encrypted)

print("Decrypted:", decrypted.decode())