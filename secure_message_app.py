import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import os

# Get user input
message = input("Enter your message: ")

# Hash the input using SHA-256
message_bytes = message.encode('utf-8')
hash_obj = hashlib.sha256(message_bytes)
message_hash = hash_obj.hexdigest()
print(f"SHA-256 Hash: {message_hash}")

# Generate AES key and IV
key = os.urandom(32)  # 256-bit key
iv = os.urandom(16)   # 128-bit IV

# Pad the message for AES block size
padder = padding.PKCS7(128).padder()
padded_data = padder.update(message_bytes) + padder.finalize()

# Encrypt the message
cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
encryptor = cipher.encryptor()
ciphertext = encryptor.update(padded_data) + encryptor.finalize()
print(f"Encrypted message (hex): {ciphertext.hex()}")

# Decrypt the message
cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
decryptor = cipher.decryptor()
decrypted_padded = decryptor.update(ciphertext) + decryptor.finalize()

# Unpad the decrypted message
unpadder = padding.PKCS7(128).unpadder()
decrypted_message_bytes = unpadder.update(decrypted_padded) + unpadder.finalize()
decrypted_message = decrypted_message_bytes.decode('utf-8')
print(f"Decrypted message: {decrypted_message}")

# Hash the decrypted message and compare
decrypted_hash = hashlib.sha256(decrypted_message_bytes).hexdigest()
print(f"Decrypted message SHA-256 Hash: {decrypted_hash}")

if decrypted_hash == message_hash:
    print("Integrity verified: Hashes match.")
else:
    print("Integrity check failed: Hashes do not match.")
