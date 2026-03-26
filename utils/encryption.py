from cryptography.fernet import Fernet

# Generate key (IMPORTANT: run once and keep safe)
key = Fernet.generate_key()

cipher = Fernet(key)

def encrypt_message(message):
    encrypted = cipher.encrypt(message.encode())
    return encrypted

def decrypt_message(encrypted_message):
    decrypted = cipher.decrypt(encrypted_message).decode()
    return decrypted

